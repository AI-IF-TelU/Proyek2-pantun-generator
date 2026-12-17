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
import hashlib
import json
import math
import re

from pantun.paths import load_config, read_jsonl, resolve, write_json
from pantun.prompts import MODE_SAMPIRAN, parse_output
from pantun.rules import cek_pantun
from pantun.eval.validation import validasi_prompt_sumber

METRIK = ["format_patuh", "empat_baris", "rima_abab", "suku_kata_ok", "valid", "orisinal"]
PENILAI = ["Taura", "Fajri", "Haikal", "Alif"]
KOLOM_MANUAL = ["id", "mode", "prompt", "pantun_base", "pantun_ft",
                "skor_tema_base(1-5)", "skor_tema_ft(1-5)",
                "skor_makna_base(1-5)", "skor_makna_ft(1-5)", "penilai", "catatan"]


def _norm(baris: list[str]) -> str:
    return " ".join(re.sub(r"[^a-z ]", "", b.lower()).strip() for b in baris)


def set_pantun_train(path) -> set[str]:
    hasil = set()
    for row in read_jsonl(path):
        if row["meta"]["mode"] == "tema":
            hasil.add(_norm(row["messages"][-1]["content"].splitlines()))
    return hasil


def nilai_output(row: dict, train_set: set[str]) -> dict:
    baris, patuh = parse_output(row["output"], row["mode"], sampiran=row.get("sampiran"))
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
    rows: list[dict], prompts: list[dict], tag: str, model_diharapkan: str | None = None,
    generasi_diharapkan: dict | None = None,
) -> None:
    """Tolak keluaran parsial/tidak selaras sebelum metrik dihitung."""
    ids_prompt = [p.get("id") for p in prompts]
    ids_hasil = [r.get("id") for r in rows]
    if None in ids_prompt or len(ids_prompt) != len(set(ids_prompt)):
        raise ValueError("Prompt sumber memiliki ID kosong atau duplikat.")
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
        if generasi_diharapkan is not None and row.get("generasi") != generasi_diharapkan:
            raise ValueError(f"Output {tag}: konfigurasi generasi baris {i} tidak cocok dengan configs/eval.yaml.")
        if not isinstance(row.get("output"), str) or not row["output"].strip():
            raise ValueError(f"Output {tag}: keluaran kosong/tidak valid pada {row.get('id')}.")
        latensi = row.get("latensi_detik")
        if (isinstance(latensi, bool) or not isinstance(latensi, (int, float))
                or not math.isfinite(latensi) or latensi < 0):
            raise ValueError(f"Output {tag}: latensi tidak valid pada {row.get('id')}.")
        if row.get("mode") not in ("tema", "sampiran"):
            raise ValueError(f"Output {tag}: mode tidak valid pada {row.get('id')}.")


def validasi_manifest(path, output_path, prompt_path, rows, tag, model, generasi) -> None:
    """Pastikan keluaran mempunyai manifest runtime dan checksum yang cocok."""
    if not path.exists():
        raise ValueError(f"Manifest evaluasi tidak ada: {path}; jangan skor output tanpa provenance.")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    expected = {
        "tag": tag, "model": model, "generasi": generasi,
        "jumlah_prompt": len(rows), "file_output": output_path.name,
        "sha256_output": sha(output_path), "sha256_prompt": sha(prompt_path),
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            raise ValueError(f"Manifest {tag}: {key} tidak cocok dengan output/config saat ini.")
    for key in ("dibuat_utc", "ollama", "python", "platform"):
        if not manifest.get(key):
            raise ValueError(f"Manifest {tag}: metadata runtime {key} kosong.")


def buat_penilaian_manual(
    prompts: list[dict], nilai_base: list[dict], nilai_ft: list[dict]
) -> list[list[str]]:
    """Pasangkan hasil berdasar ID dan sediakan slot bernama untuk empat penilai."""
    base_by_id = {n["id"]: n for n in nilai_base}
    ft_by_id = {n["id"]: n for n in nilai_ft}
    hasil = []
    for prompt in prompts:
        ident = prompt["id"]
        prompt_teks = prompt.get("tema") or " / ".join(prompt.get("sampiran", []))
        dasar, halus = base_by_id[ident], ft_by_id[ident]
        pasangan = [ident, prompt["mode"], prompt_teks,
                    "\n".join(dasar["pantun"]), "\n".join(halus["pantun"])]
        hasil.extend([pasangan + ["", "", "", "", penilai, ""] for penilai in PENILAI])
    return hasil


def simpan_penilaian_manual(path, prompts, nilai_base, nilai_ft) -> None:
    """Buat lembar baru atau pertahankan seluruh penilaian yang sudah diisi."""
    indeks = {}
    if path.exists():
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != KOLOM_MANUAL:
                raise ValueError(f"Skema lembar manual tidak sesuai: {path}")
            for row in reader:
                indeks[(row["id"], row["penilai"])] = row
    rows = buat_penilaian_manual(prompts, nilai_base, nilai_ft)
    for fresh in rows:
        saved = indeks.get((fresh[0], fresh[9]))
        if saved:
            identik = all(saved.get(col, "") == fresh[i] for i, col in enumerate(KOLOM_MANUAL[:5]))
            terisi = any(saved.get(col, "").strip() for col in KOLOM_MANUAL[5:])
            if terisi and not identik:
                raise ValueError(
                    f"Output untuk {fresh[0]} berubah setelah penilaian {fresh[9]} diisi. "
                    "Pulihkan pasangan output yang dinilai atau simpan lembar lama terpisah."
                )
            if identik:
                fresh[5:] = [saved.get(col, "") for col in KOLOM_MANUAL[5:]]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(KOLOM_MANUAL)
        writer.writerows(rows)


def main() -> None:
    cfg = load_config("eval")
    folder = resolve(cfg["folder_output"])
    prompts = read_jsonl(cfg["file_prompt"])
    validasi_prompt_sumber(prompts, cfg)
    train_set = set_pantun_train(cfg["file_train"])

    # Validasi kedua batch dulu. Jangan menulis skor parsial bila satu tag hilang
    # atau tidak cocok dengan prompt, config, dan provenance sumbernya.
    rows_per_tag = {}
    for tag in cfg["models"]:
        path = folder / f"output_{tag}.jsonl"
        if not path.exists():
            raise SystemExit(f"Output {path} belum ada; jalankan generate --tag {tag}.")
        rows = read_jsonl(path)
        validasi_output(rows, prompts, tag, cfg["models"][tag], cfg["generasi"])
        validasi_manifest(
            folder / f"manifest_{tag}.json", path, resolve(cfg["file_prompt"]),
            rows, tag, cfg["models"][tag], cfg["generasi"],
        )
        rows_per_tag[tag] = rows

    ringkasan, per_tag = {}, {}
    for tag, rows in rows_per_tag.items():
        nilai = [nilai_output(r, train_set) for r in rows]
        per_tag[tag] = {"rows": rows, "nilai": nilai}
        ringkasan[tag] = ringkas(nilai)
        write_json(f"reports/metrics/eval_{tag}.json", {"ringkasan": ringkasan[tag], "detail": nilai})

    tags = list(ringkasan)
    baris_md = ["| Metrik (%) | " + " | ".join(tags) + " |", "|---|" + "---|" * len(tags)]
    for m in METRIK + ["latensi_rata_detik"]:
        baris_md.append(f"| {m} | " + " | ".join(str(ringkasan[t]["semua"][m]) for t in tags) + " |")
    md = "## Perbandingan model (semua prompt)\n\n" + "\n".join(baris_md) + "\n"
    resolve("reports/metrics/perbandingan.md").write_text(md, encoding="utf-8")
    print(md)

    if {"base", "ft"} <= set(per_tag):
        path_csv = folder / "penilaian_manual.csv"
        simpan_penilaian_manual(path_csv, prompts, per_tag["base"]["nilai"], per_tag["ft"]["nilai"])
        print(f"[ok] lembar penilaian manual -> {path_csv}")


if __name__ == "__main__":
    main()
