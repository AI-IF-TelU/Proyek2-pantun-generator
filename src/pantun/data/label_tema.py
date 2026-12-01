"""Langkah 3: beri label tema ke tiap pantun.

Dua metode (atur di configs/data.yaml -> label_tema.metode):
- kata_kunci : cepat, tanpa GPU. Mencocokkan kata kunci ke baris ISI (3-4).
- llm        : lebih akurat. Memakai model lokal via Ollama (butuh `ollama serve`).
               Hasil di-cache, jadi aman dihentikan lalu dilanjutkan.

Setelah melabel, AMBIL SAMPEL ACAK ~50 pantun dan cek manual. Catat akurasinya
di laporan (bagian "analisis data").

Jalankan: python -m pantun.data.label_tema [--metode llm]
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter

from pantun.paths import INTERIM, load_config, read_jsonl, write_jsonl


def label_kata_kunci(isi: str, kata_kunci: dict[str, list[str]], cadangan: str) -> str:
    teks = isi.lower()
    skor = Counter()
    for tema, daftar in kata_kunci.items():
        for kw in daftar:
            skor[tema] += len(re.findall(rf"\b{re.escape(kw)}\w*", teks))
    if not skor or skor.most_common(1)[0][1] == 0:
        return cadangan
    return skor.most_common(1)[0][0]


def label_llm(pantun: str, daftar_tema: list[str], model: str, cadangan: str) -> str:
    from pantun.eval.ollama_client import chat

    pilihan = ", ".join(daftar_tema + [cadangan])
    pesan = [
        {"role": "system", "content": "Kamu pengklasifikasi tema pantun. Jawab dengan SATU kata dari daftar."},
        {"role": "user", "content": f"Daftar tema: {pilihan}\n\nPantun:\n{pantun}\n\nTema:"},
    ]
    jawab = chat(model, pesan, temperature=0.0, num_predict=8).strip().lower()
    for t in daftar_tema:
        if t in jawab:
            return t
    return cadangan


def main() -> None:
    cfg_all = load_config("data")
    cfg = cfg_all["label_tema"]
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--metode", choices=["kata_kunci", "llm"], default=cfg["metode"])
    args = ap.parse_args()

    data = read_jsonl(cfg_all["pembersihan"]["file_output"])
    kk, cadangan = cfg["kata_kunci"], cfg["tema_cadangan"]

    cache_path = INTERIM / "cache_label_llm.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    for n, row in enumerate(data, 1):
        if args.metode == "kata_kunci":
            row["tema"] = label_kata_kunci(" ".join(row["baris"][2:]), kk, cadangan)
        else:
            if row["id"] not in cache:
                cache[row["id"]] = label_llm("\n".join(row["baris"]), list(kk), cfg["llm_model_ollama"], cadangan)
                if n % 50 == 0:
                    cache_path.write_text(json.dumps(cache), encoding="utf-8")
                    print(f"  {n}/{len(data)}")
            row["tema"] = cache[row["id"]]
        row["tema_sumber"] = args.metode

    if args.metode == "llm":
        cache_path.write_text(json.dumps(cache), encoding="utf-8")
    write_jsonl(cfg["file_output"], data)
    dist = Counter(r["tema"] for r in data)
    print(f"[ok] {len(data)} pantun dilabel ({args.metode}) -> {cfg['file_output']}")
    for t, c in dist.most_common():
        print(f"     {t:<16} {c:>5}  ({c / len(data):.1%})")


if __name__ == "__main__":
    main()
