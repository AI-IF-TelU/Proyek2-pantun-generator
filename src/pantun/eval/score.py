"""Hitung metrik dari output generate.py dan buat tabel perbandingan sebelum vs sesudah.

Metrik (semua dalam persen dari jumlah prompt):
- format_patuh : output HANYA berisi baris pantun dengan jumlah baris tepat
- empat_baris  : setelah teks tambahan dibuang, ada 4 baris pantun
- rima_abab    : rima baris 1=3 dan 2=4
- suku_kata_ok : semua baris 8-12 suku kata
- valid        : empat_baris + rima_abab + suku_kata_ok
- orisinal     : pantun yang valid dan TIDAK sama persis dengan data train (anti-hafalan)
Untuk mode sampiran, 2 baris sampiran dari prompt digabung dengan 2 baris jawaban model.

Output:
  reports/metrics/eval_<tag>.json
  reports/metrics/perbandingan.md        (tabel siap tempel ke laporan)
  reports/eval/penilaian_manual.csv      (diisi manusia: kesesuaian tema & makna)

Jalankan: python -m pantun.eval.score
"""

from __future__ import annotations

import csv
import re

from pantun.paths import load_config, read_jsonl, resolve, write_json
from pantun.prompts import MODE_SAMPIRAN, parse_output
from pantun.rules import cek_pantun

METRIK = ["format_patuh", "empat_baris", "rima_abab", "suku_kata_ok", "valid", "orisinal"]


def _norm(baris: list[str]) -> str:
    return " ".join(re.sub(r"[^a-z ]", "", b.lower()).strip() for b in baris)


def set_pantun_train(path) -> set[str]:
    hasil = set()
    for row in read_jsonl(path):
        if row["meta"]["mode"] == "tema":
            hasil.add(_norm(row["messages"][-1]["content"].splitlines()))
    return hasil


def nilai_output(row: dict, train_set: set[str]) -> dict:
    baris, patuh = parse_output(row["output"], row["mode"])
    if row["mode"] == MODE_SAMPIRAN:
        baris = list(row["sampiran"]) + baris
    cek = cek_pantun(baris)
    return {
        "id": row["id"], "mode": row["mode"], "pantun": baris,
        "format_patuh": patuh, "empat_baris": cek.empat_baris, "rima_abab": cek.rima_abab,
        "suku_kata_ok": cek.suku_kata_ok, "valid": cek.valid,
        "orisinal": cek.valid and _norm(baris) not in train_set,
        "latensi_detik": row.get("latensi_detik"),
    }


def ringkas(nilai: list[dict]) -> dict:
    out = {}
    for mode in ("semua", "tema", "sampiran"):
        subset = [n for n in nilai if mode == "semua" or n["mode"] == mode]
        if not subset:
            continue
        out[mode] = {m: round(100 * sum(n[m] for n in subset) / len(subset), 1) for m in METRIK}
        lat = [n["latensi_detik"] for n in subset if n["latensi_detik"] is not None]
        out[mode]["latensi_rata_detik"] = round(sum(lat) / len(lat), 2) if lat else None
        out[mode]["n"] = len(subset)
    return out


def validasi_output(
    rows: list[dict], prompts: list[dict], tag: str, model_diharapkan: str | None = None
) -> None:
    """Tolak keluaran parsial/tidak selaras sebelum metrik dihitung."""
    ids_prompt = [p.get("id") for p in prompts]
    ids_hasil = [r.get("id") for r in rows]
    if len(ids_hasil) != len(set(ids_hasil)):
        raise ValueError(f"Output {tag}: ID duplikat.")
    if ids_hasil != ids_prompt:
        raise ValueError(
            f"Output {tag}: ID/jumlah/urutan tidak cocok dengan prompt uji "
            f"({len(ids_hasil)} keluaran, {len(ids_prompt)} prompt)."
        )
    for i, (row, prompt) in enumerate(zip(rows, prompts), 1):
        if any(row.get(k) != prompt.get(k) for k in ("mode", "tema", "sampiran")):
            raise ValueError(f"Output {tag}: prompt baris {i} tidak cocok dengan sumber.")
        if row.get("tag") != tag or not isinstance(row.get("model"), str) or not row["model"]:
            raise ValueError(f"Output {tag}: tag/model baris {i} tidak valid.")
        if model_diharapkan is not None and row["model"] != model_diharapkan:
            raise ValueError(f"Output {tag}: model baris {i} tidak cocok dengan configs/eval.yaml.")
        if not isinstance(row.get("output"), str) or not row["output"].strip():
            raise ValueError(f"Output {tag}: keluaran kosong/tidak valid pada {row.get('id')}.")
        if not isinstance(row.get("latensi_detik"), (int, float)) or row["latensi_detik"] < 0:
            raise ValueError(f"Output {tag}: latensi tidak valid pada {row.get('id')}.")


def buat_penilaian_manual(
    rows_base: list[dict], nilai_base: list[dict], nilai_ft: list[dict]
) -> list[list[str]]:
    """Siapkan empat slot penilai kosong untuk tiap pasangan output dengan ID sama."""
    ft_by_id = {n["id"]: n for n in nilai_ft}
    hasil = []
    for rb, nb in zip(rows_base, nilai_base):
        nf = ft_by_id[rb["id"]]
        prompt = rb.get("tema") or " / ".join(rb.get("sampiran", []))
        pasangan = [rb["id"], rb["mode"], prompt, "\n".join(nb["pantun"]),
                    "\n".join(nf["pantun"])]
        hasil.extend([pasangan + ["", "", "", "", "", ""] for _ in range(4)])
    return hasil


def main() -> None:
    cfg = load_config("eval")
    folder = resolve(cfg["folder_output"])
    prompts = read_jsonl(cfg["file_prompt"])
    train_set = set_pantun_train(cfg["file_train"])

    ringkasan, per_tag = {}, {}
    for tag in cfg["models"]:
        path = folder / f"output_{tag}.jsonl"
        if not path.exists():
            print(f"[lewati] {path} belum ada (jalankan generate --tag {tag})")
            continue
        rows = read_jsonl(path)
        validasi_output(rows, prompts, tag, cfg["models"][tag])
        nilai = [nilai_output(r, train_set) for r in rows]
        per_tag[tag] = {"rows": rows, "nilai": nilai}
        ringkasan[tag] = ringkas(nilai)
        write_json(f"reports/metrics/eval_{tag}.json", {"ringkasan": ringkasan[tag], "detail": nilai})

    if not ringkasan:
        raise SystemExit("Belum ada output untuk dinilai.")

    tags = list(ringkasan)
    baris_md = ["| Metrik (%) | " + " | ".join(tags) + " |", "|---|" + "---|" * len(tags)]
    for m in METRIK + ["latensi_rata_detik"]:
        baris_md.append(f"| {m} | " + " | ".join(str(ringkasan[t]["semua"][m]) for t in tags) + " |")
    md = "## Perbandingan model (semua prompt)\n\n" + "\n".join(baris_md) + "\n"
    resolve("reports/metrics/perbandingan.md").write_text(md, encoding="utf-8")
    print(md)

    if {"base", "ft"} <= set(per_tag):
        path_csv = folder / "penilaian_manual.csv"
        with open(path_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["id", "mode", "prompt", "pantun_base", "pantun_ft",
                        "skor_tema_base(1-5)", "skor_tema_ft(1-5)",
                        "skor_makna_base(1-5)", "skor_makna_ft(1-5)", "penilai", "catatan"])
            for row in buat_penilaian_manual(
                per_tag["base"]["rows"], per_tag["base"]["nilai"], per_tag["ft"]["nilai"]
            ):
                w.writerow(row)
        print(f"[ok] lembar penilaian manual -> {path_csv}")


if __name__ == "__main__":
    main()
