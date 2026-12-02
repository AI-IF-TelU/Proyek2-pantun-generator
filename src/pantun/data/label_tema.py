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


def _alt(daftar: list[str]) -> str:
    # Yang panjang dicoba dulu, supaya "meng" tidak kalah oleh "me".
    return "|".join(re.escape(x) for x in sorted(daftar, key=len, reverse=True))


def pola_kata_kunci(kw: str, imbuhan: dict | None = None) -> re.Pattern:
    """Regex untuk satu kata kunci.

    - Frasa (mengandung spasi) dicocokkan utuh: "jatuh hati".
    - Satu kata dicocokkan sebagai kata dasar + imbuhan yang diizinkan, bukan awalan bebas.
      Dengan imbuhan default: "rindu" cocok dengan "merindukan" dan "rinduku", tetapi "setia" TIDAK
      cocok dengan "setiap".
    """
    if " " in kw or not imbuhan:
        return re.compile(rf"\b{re.escape(kw)}\b")
    awal = _alt(imbuhan.get("awalan", []))
    akhir = _alt(imbuhan.get("akhiran", []))
    partikel = _alt(imbuhan.get("partikel", []))
    return re.compile(rf"\b(?:{awal})?{re.escape(kw)}(?:{akhir})?(?:{partikel})?\b")


def label_kata_kunci(
    isi: str,
    kata_kunci: dict[str, list[str]],
    cadangan: str,
    imbuhan: dict | None = None,
    abaikan: list[str] | None = None,
) -> str:
    """Tema dengan kata kunci terbanyak di baris isi. Jika seri, tema yang ditulis lebih dulu menang."""
    teks = isi.lower()
    for frasa in abaikan or []:
        teks = re.sub(rf"\b{re.escape(frasa)}\b", " ", teks)
    terbaik, skor_terbaik = cadangan, 0
    for tema, daftar in kata_kunci.items():
        skor = sum(len(_pola(kw, imbuhan).findall(teks)) for kw in daftar)
        if skor > skor_terbaik:
            terbaik, skor_terbaik = tema, skor
    return terbaik


_CACHE_POLA: dict[tuple, re.Pattern] = {}


def _pola(kw: str, imbuhan: dict | None) -> re.Pattern:
    kunci = (kw, repr(imbuhan))
    if kunci not in _CACHE_POLA:
        _CACHE_POLA[kunci] = pola_kata_kunci(kw, imbuhan)
    return _CACHE_POLA[kunci]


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
            row["tema"] = label_kata_kunci(" ".join(row["baris"][2:]), kk, cadangan,
                                           cfg_all.get("imbuhan"), cfg.get("abaikan_frasa"))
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
