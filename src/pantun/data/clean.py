"""Langkah 2: parsing, pembersihan, filter aturan pantun, dan deduplikasi.

Input : data/raw/sampiran.txt   (format: <BOS> b1 <CLS> b2 <CONTENT> b3 <CLS> b4 <EOS>)
Output: data/interim/pantun_bersih.jsonl
        reports/metrics/laporan_pembersihan.json  (jumlah data di tiap tahap, untuk laporan)

Jalankan: python -m pantun.data.clean
"""

from __future__ import annotations

import re
from collections import Counter

from pantun.paths import load_config, resolve, write_json, write_jsonl
from pantun.rules import cek_pantun

_RE_SAMPIRAN = re.compile(r"<BOS>(.*?)<CLS>(.*?)<CONTENT>(.*?)<CLS>(.*?)<EOS>")
_TANDA_AKHIR = [",", ",", ",", "."]


def parse_baris_raw(baris: str) -> list[str] | None:
    m = _RE_SAMPIRAN.search(baris)
    if not m:
        return None
    return [re.sub(r"\s+", " ", x).strip().lower() for x in m.groups()]


def perbaiki_kata_ulang(teks: str, min_dasar: int = 3, kecuali: set[str] | None = None) -> str:
    """'hatihati' -> 'hati-hati'. Kata dasar < min_dasar huruf tidak diubah (kuku, gigi)."""
    kecuali = kecuali or set()
    pola = re.compile(r"\b([a-z]{%d,})\1\b" % min_dasar)

    def ganti(m: re.Match) -> str:
        return m.group(0) if m.group(0) in kecuali else f"{m.group(1)}-{m.group(1)}"

    return pola.sub(ganti, teks)


def format_tanda_baca(baris: list[str]) -> list[str]:
    hasil = []
    for b, t in zip(baris, _TANDA_AKHIR):
        b = b.rstrip(" ,.;:!?")  # sebagian data mentah sudah bertanda baca
        hasil.append(b[:1].upper() + b[1:] + t)
    return hasil


def kunci(baris: list[str]) -> str:
    """Kunci pembanding duplikat: huruf saja, jadi "si bunga" = "sibunga" = "si-bunga"."""
    return re.sub(r"[^a-z]", "", "".join(baris).lower())


def main() -> None:
    cfg_all = load_config("data")
    cfg = cfg_all["pembersihan"]
    raw = resolve(cfg_all["sumber"]["file_raw"]).read_text(encoding="utf-8").splitlines()

    hitung: Counter = Counter(baris_raw=len(raw))
    alasan_buang: Counter = Counter()
    kecuali = set(cfg.get("kata_ulang_kecuali") or [])
    lihat_penuh: set[str] = set()
    lihat_isi: set[str] = set()
    hasil = []

    for i, r in enumerate(raw):
        baris = parse_baris_raw(r)
        if baris is None or any(not b for b in baris):
            alasan_buang["gagal_parse"] += 1
            continue
        if cfg["perbaiki_kata_ulang"]:
            baru = [perbaiki_kata_ulang(b, cfg["kata_ulang_min_dasar"], kecuali) for b in baris]
            hitung["baris_kata_ulang_diperbaiki"] += sum(a != b for a, b in zip(baris, baru))
            baris = baru

        k_penuh, k_isi = kunci(baris), kunci(baris[2:])
        if k_penuh in lihat_penuh:
            alasan_buang["duplikat_persis"] += 1
            continue
        if cfg["hapus_duplikat_isi"] and k_isi in lihat_isi:
            alasan_buang["duplikat_isi"] += 1
            continue

        cek = cek_pantun(baris)
        if cfg["wajib_rima_abab"] and not cek.rima_abab:
            alasan_buang["rima_tidak_abab"] += 1
            continue
        if cfg["wajib_suku_kata"] and not cek.suku_kata_ok:
            alasan_buang["suku_kata_di_luar_8_12"] += 1
            continue

        lihat_penuh.add(k_penuh)
        lihat_isi.add(k_isi)
        if cfg["format_tanda_baca"]:
            baris = format_tanda_baca(baris)
        hasil.append({"id": f"smp-{i:05d}", "baris": baris, "rima": cek.rima, "suku_kata": cek.suku_kata})

    hitung["lolos"] = len(hasil)
    write_jsonl(cfg["file_output"], hasil)
    laporan = {"jumlah": dict(hitung), "dibuang": dict(alasan_buang)}
    write_json(cfg["laporan"], laporan)
    print(f"[ok] {len(hasil)} dari {len(raw)} pantun lolos -> {cfg['file_output']}")
    for k, v in alasan_buang.most_common():
        print(f"     dibuang karena {k}: {v}")


if __name__ == "__main__":
    main()
