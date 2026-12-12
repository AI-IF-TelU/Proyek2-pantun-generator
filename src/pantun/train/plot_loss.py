"""Gambar kurva train loss & val loss dari reports/training_logs/log_history.json.

Output: reports/figures/kurva_loss.png
Jalankan: python -m pantun.train.plot_loss
"""

from __future__ import annotations

import json
import argparse

import yaml

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from pantun.paths import FIGURES, load_config, resolve  # noqa: E402


def _ambil_titik(hist: list[dict], kunci: str) -> list[tuple[int, float]]:
    """Ambil pasangan step/nilai numerik dari log Trainer."""
    titik = []
    for entri in hist:
        nilai = entri.get(kunci)
        if isinstance(nilai, (int, float)):
            titik.append((int(entri.get("step", len(titik))), float(nilai)))
    return titik


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", help="konfigurasi eksperimen; default configs/train.yaml")
    ap.add_argument("--output", help="jalur PNG hasil; default reports/figures/kurva_loss.png")
    args = ap.parse_args(argv)
    cfg = (yaml.safe_load(resolve(args.config).read_text(encoding="utf-8"))
           if args.config else load_config("train"))
    jalur_log = resolve(cfg["output"]["log_history"])
    if not jalur_log.is_file():
        raise FileNotFoundError(
            f"Log training belum ditemukan: {jalur_log}. Jalankan `python -m pantun.train.train_unsloth` dahulu."
        )
    log = json.loads(jalur_log.read_text(encoding="utf-8"))
    hist = log["log_history"]
    train = _ambil_titik(hist, "loss")
    val = _ambil_titik(hist, "eval_loss")
    if not train and not val:
        raise ValueError(f"Log {jalur_log} belum berisi titik loss yang dapat digambar.")

    fig, ax = plt.subplots(figsize=(7, 4))
    if train:
        ax.plot(*zip(*train), label="train loss", color="#4C72B0")
    if val:
        ax.plot(*zip(*val), "o-", label="val loss", color="#C44E52")
    ax.set_xlabel("Langkah (step)")
    ax.set_ylabel("Loss")
    ax.set_title(f"Kurva loss: {log['nama_eksperimen']}")
    if train or val:
        ax.legend()
    ax.grid(alpha=0.3)
    FIGURES.mkdir(parents=True, exist_ok=True)
    path = resolve(args.output) if args.output else FIGURES / "kurva_loss.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"[ok] {path}")
    if val and len(val) > 2 and val[-1][1] > min(v for _, v in val) * 1.05:
        print("[peringatan] val loss naik di akhir: kemungkinan overfitting, coba kurangi epoch.")


if __name__ == "__main__":
    main()
