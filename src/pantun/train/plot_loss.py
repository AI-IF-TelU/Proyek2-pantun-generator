"""Gambar kurva train loss & val loss dari reports/training_logs/log_history.json.

Output: reports/figures/kurva_loss.png
Jalankan: python -m pantun.train.plot_loss
"""

from __future__ import annotations

import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from pantun.paths import FIGURES, load_config, resolve  # noqa: E402


def main() -> None:
    cfg = load_config("train")
    log = json.loads(resolve(cfg["output"]["log_history"]).read_text(encoding="utf-8"))
    hist = log["log_history"]
    train = [(h["step"], h["loss"]) for h in hist if "loss" in h]
    val = [(h["step"], h["eval_loss"]) for h in hist if "eval_loss" in h]

    fig, ax = plt.subplots(figsize=(7, 4))
    if train:
        ax.plot(*zip(*train), label="train loss", color="#4C72B0")
    if val:
        ax.plot(*zip(*val), "o-", label="val loss", color="#C44E52")
    ax.set_xlabel("Langkah (step)")
    ax.set_ylabel("Loss")
    ax.set_title(f"Kurva loss: {log['nama_eksperimen']}")
    ax.legend()
    ax.grid(alpha=0.3)
    FIGURES.mkdir(parents=True, exist_ok=True)
    path = FIGURES / "kurva_loss.png"
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    print(f"[ok] {path}")
    if val and len(val) > 2 and val[-1][1] > min(v for _, v in val) * 1.05:
        print("[peringatan] val loss naik di akhir: kemungkinan overfitting, coba kurangi epoch.")


if __name__ == "__main__":
    main()
