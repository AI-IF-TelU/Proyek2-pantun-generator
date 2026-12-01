"""Langkah 1: unduh dataset Sampiran ke data/raw/.

Jalankan: python -m pantun.data.download
"""

from __future__ import annotations

import argparse
import urllib.request

from pantun.paths import load_config, resolve


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--paksa", action="store_true", help="unduh ulang walau file sudah ada")
    args = ap.parse_args()

    cfg = load_config("data")["sumber"]
    tujuan = resolve(cfg["file_raw"])
    if tujuan.exists() and not args.paksa:
        print(f"[lewati] {tujuan} sudah ada. Pakai --paksa untuk unduh ulang.")
        return
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    print(f"Mengunduh {cfg['url']} ...")
    urllib.request.urlretrieve(cfg["url"], tujuan)
    n = sum(1 for _ in open(tujuan, encoding="utf-8"))
    print(f"[ok] {n} baris disimpan ke {tujuan} (lisensi {cfg['lisensi']})")


if __name__ == "__main__":
    main()
