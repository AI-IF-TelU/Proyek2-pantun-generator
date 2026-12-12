"""Catat versi lingkungan aktual untuk replikasi notebook lokal maupun Colab."""

from __future__ import annotations

import argparse
import importlib.metadata
import platform
import subprocess
import sys

from pantun.paths import write_json


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", default="reports/training_logs/runtime_vscode.json")
    args = ap.parse_args()
    paket = {}
    for nama in ("unsloth", "torch", "trl", "transformers", "bitsandbytes", "ipykernel"):
        try:
            paket[nama] = importlib.metadata.version(nama)
        except importlib.metadata.PackageNotFoundError:
            paket[nama] = None
    try:
        gpu = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=15, check=True,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        gpu = None
    hasil = {"python": sys.version, "platform": platform.platform(), "paket": paket, "gpu": gpu}
    write_json(args.output, hasil)
    print(f"[ok] Versi runtime aktual disimpan ke {args.output}")


if __name__ == "__main__":
    main()
