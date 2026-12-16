"""Jalankan model dasar dan fine-tuned pada kandidat prompt demo, simpan SEMUA hasil apa adanya.

Kandidat diambil dari `data/eval/prompts_uji.jsonl`: tema unik pertama (termasuk tema di luar data)
dan sampiran pertama dari test set. Prompt, parameter generasi, dan pengecekan sama dengan UI demo
(`pantun.app.gradio_app`), jadi skenario presentasi bisa dipilih dari hasil yang benar-benar terjadi.

Jalankan:
  python -m pantun.deploy.skenario_demo --tema 8 --sampiran 5
  # batch berikutnya tanpa menimpa hasil sebelumnya:
  python -m pantun.deploy.skenario_demo --lewati-tema 8 --tema 5 --lewati-sampiran 5 --sampiran 10 --nama skenario_demo_2
Output: reports/eval/<nama>.jsonl dan reports/eval/<nama>.md (default nama: skenario_demo)

Semua prompt dijalankan per model (base dulu, lalu ft) agar model tidak dimuat ulang
setiap prompt; angka detik karenanya adalah waktu model yang sudah termuat, kecuali
panggilan pertama tiap model.
"""

from __future__ import annotations

import argparse
import time

from pantun.app.gradio_app import opsi_generasi, periksa
from pantun.eval.ollama_client import chat
from pantun.paths import EVAL_OUT, load_config, read_jsonl, write_jsonl
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages


def kandidat(prompts: list[dict], n_tema: int, n_sampiran: int,
             lewati_tema: int = 0, lewati_sampiran: int = 0) -> list[dict]:
    tema, dilihat = [], set()
    for p in prompts:
        if p["mode"] == MODE_TEMA and p["tema"] not in dilihat:
            dilihat.add(p["tema"])
            tema.append(p)
    smp = [p for p in prompts if p["mode"] == MODE_SAMPIRAN]
    return tema[lewati_tema:lewati_tema + n_tema] + smp[lewati_sampiran:lewati_sampiran + n_sampiran]


def ringkasan_md(baris: list[dict], models: dict) -> str:
    out = ["# Skenario demo: hasil mentah kedua model", "",
           "Dibuat oleh `python -m pantun.deploy.skenario_demo`. Parameter generasi sama dengan UI "
           "(`configs/eval.yaml`, seed tetap). Ini sampel kecil untuk memilih contoh demo, "
           "bukan evaluasi; metrik resmi ada di keluaran `pantun.eval.score` (Anggota 4).", "",
           "| id | prompt | tag | valid | rima | suku kata | format bersih | detik |",
           "|---|---|---|---|---|---|---|---:|"]
    for r in baris:
        c = r["cek"]
        out.append(f"| {r['id']} | {r['prompt_singkat']} | {r['tag']} | {'ya' if c['valid'] else 'tidak'} | "
                   f"{'-'.join(c['rima']) or '-'} | {c['suku_kata'] or '-'} | "
                   f"{'ya' if r['format_patuh'] else 'tidak'} | {r['latensi_detik']} |")
    out += ["", "## Output lengkap", ""]
    for r in baris:
        out += [f"### {r['id']} · {r['tag']} (`{models[r['tag']]}`)", "", "```", r["output"].strip(), "```", ""]
    return "\n".join(out)


def main() -> None:
    cfg = load_config("eval")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tema", type=int, default=8)
    ap.add_argument("--sampiran", type=int, default=5)
    ap.add_argument("--lewati-tema", type=int, default=0, help="lewati N tema unik pertama")
    ap.add_argument("--lewati-sampiran", type=int, default=0, help="lewati N sampiran pertama")
    ap.add_argument("--nama", default="skenario_demo", help="nama file output di reports/eval/")
    args = ap.parse_args()

    calon = kandidat(read_jsonl(cfg["file_prompt"]), args.tema, args.sampiran,
                     args.lewati_tema, args.lewati_sampiran)
    hasil = []
    for tag, model in cfg["models"].items():
        for p in calon:
            sampiran = p.get("sampiran")
            msgs = build_messages(p["mode"], tema=p.get("tema"), sampiran=sampiran)
            mulai = time.perf_counter()
            out = chat(model, msgs, **opsi_generasi())
            detik = round(time.perf_counter() - mulai, 2)
            _, cek, patuh = periksa(out, p["mode"], sampiran)
            singkat = p.get("tema") or " / ".join(sampiran)
            hasil.append({"id": p["id"], "mode": p["mode"], "prompt_singkat": singkat, "tag": tag, "model": model,
                          "output": out, "format_patuh": patuh, "cek": cek.to_dict(), "latensi_detik": detik})
            print(f"{p['id']} {tag}: valid={cek.valid} ({detik}s)")

    urutan = {p["id"]: i for i, p in enumerate(calon)}
    hasil.sort(key=lambda r: (urutan[r["id"]], list(cfg["models"]).index(r["tag"])))
    write_jsonl(EVAL_OUT / f"{args.nama}.jsonl", hasil)
    (EVAL_OUT / f"{args.nama}.md").write_text(ringkasan_md(hasil, cfg["models"]), encoding="utf-8")
    for tag in cfg["models"]:
        rows = [r for r in hasil if r["tag"] == tag]
        print(f"[ok] {tag}: {sum(r['cek']['valid'] for r in rows)}/{len(rows)} valid")


if __name__ == "__main__":
    main()
