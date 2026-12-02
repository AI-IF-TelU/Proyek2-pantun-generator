"""Langkah 5: statistik dan grafik dataset untuk laporan (kriteria "analisis singkat data").

Output:
  reports/figures/distribusi_tema.png
  reports/figures/sebaran_suku_kata.png
  reports/figures/rima_terbanyak.png
  reports/metrics/statistik_data.json

Jalankan: python -m pantun.data.analyze
"""

from __future__ import annotations

import json
from collections import Counter
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from pantun.paths import load_config, read_jsonl, resolve, write_json  # noqa: E402


def _simpan(fig, path) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[ok] {path}")


def main() -> None:
    cfg_all = load_config("data")
    folder = resolve(cfg_all["analisis"]["folder_gambar"])
    folder.mkdir(parents=True, exist_ok=True)
    data = read_jsonl(cfg_all["label_tema"]["file_output"])

    tema = Counter(r["tema"] for r in data)
    suku = [s for r in data for s in r["suku_kata"]]
    rima_ab = Counter(f"{r['rima'][0]}/{r['rima'][1]}" for r in data)
    kata = Counter(w for r in data for b in r["baris"] for w in b.lower().strip(",.").split())

    split_n = {}
    for nama in ("train", "val", "test"):
        p = resolve(f"{cfg_all['dataset']['folder_output']}/{nama}.jsonl")
        split_n[nama] = sum(1 for _ in open(p, encoding="utf-8")) if p.exists() else None

    laporan_bersih = resolve(cfg_all["pembersihan"]["laporan"])
    statistik = {
        "jumlah_pantun": len(data),
        "contoh_per_split": split_n,
        "distribusi_tema": dict(tema.most_common()),
        "rata_suku_kata_per_baris": round(mean(suku), 2),
        "kosakata_unik": len(kata),
        "pola_rima_terbanyak": dict(rima_ab.most_common(10)),
        "pembersihan": json.loads(laporan_bersih.read_text()) if laporan_bersih.exists() else None,
    }
    write_json(cfg_all["analisis"]["file_statistik"], statistik)

    fig, ax = plt.subplots(figsize=(7, 4))
    nama, nilai = zip(*tema.most_common())
    ax.barh(nama[::-1], nilai[::-1], color="#4C72B0")
    ax.set_title("Distribusi tema pantun")
    ax.set_xlabel("Jumlah pantun")
    _simpan(fig, folder / "distribusi_tema.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(suku, bins=range(min(suku), max(suku) + 2), color="#55A868", edgecolor="white", align="left")
    ax.set_title("Sebaran jumlah suku kata per baris")
    ax.set_xlabel("Suku kata")
    ax.set_ylabel("Jumlah baris")
    _simpan(fig, folder / "sebaran_suku_kata.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    nama, nilai = zip(*rima_ab.most_common(10))
    ax.barh(nama[::-1], nilai[::-1], color="#C44E52")
    ax.set_title("10 pasangan rima (a/b) terbanyak")
    _simpan(fig, folder / "rima_terbanyak.png")

    seimbang = cfg_all["dataset"].get("seimbang_tema") or {}
    path_seimbang = resolve(seimbang["laporan"]) if seimbang.get("laporan") else None
    if path_seimbang and path_seimbang.exists():
        lap = json.loads(path_seimbang.read_text(encoding="utf-8"))["per_split"].get("train", {})
        urut = sorted(lap, key=lambda t: lap[t]["sebelum"])
        y = range(len(urut))
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.barh([i + 0.2 for i in y], [lap[t]["sebelum"] for t in urut], height=0.4, color="#BBBBBB", label="sebelum")
        ax.barh([i - 0.2 for i in y], [lap[t]["sesudah"] for t in urut], height=0.4, color="#4C72B0", label="sesudah")
        ax.set_yticks(list(y), urut)
        ax.set_title("Contoh mode tema di train: sebelum vs sesudah penyeimbangan")
        ax.set_xlabel("Jumlah contoh")
        ax.legend()
        _simpan(fig, folder / "seimbang_tema.png")

    print(json.dumps({k: v for k, v in statistik.items() if k != "pembersihan"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
