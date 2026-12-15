"""Ukur waktu respons satu model Ollama di laptop ini (GPU atau CPU).

Prompt diambil dari awal `data/eval/prompts_uji.jsonl` (separuh tema, separuh sampiran)
dan parameter generasi dari `configs/eval.yaml`, sama dengan evaluasi dan demo.
Panggilan pertama (pemanasan, termasuk memuat model) dicatat terpisah, tidak ikut rata-rata.

Jalankan:
  python -m pantun.deploy.ukur_latensi --model llama3.2:3b
  python -m pantun.deploy.ukur_latensi --model llama3.2:3b --cpu
Output: reports/metrics/latensi_<model>_<gpu|cpu>.json
"""

from __future__ import annotations

import argparse
import platform
import re
import statistics
import subprocess
import time

import requests

from pantun.eval.ollama_client import _host, chat
from pantun.paths import METRICS, load_config, read_jsonl, write_json
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages


def pilih_prompt(prompts: list[dict], n: int) -> list[dict]:
    """Ambil n prompt pertama secara berimbang: ceil(n/2) tema lalu sisanya sampiran."""
    tema = [p for p in prompts if p["mode"] == MODE_TEMA][: (n + 1) // 2]
    smp = [p for p in prompts if p["mode"] == MODE_SAMPIRAN][: n - len(tema)]
    return tema + smp


def ringkas(latensi: list[float]) -> dict:
    return {
        "n": len(latensi),
        "rata_detik": round(statistics.mean(latensi), 2),
        "median_detik": round(statistics.median(latensi), 2),
        "min_detik": round(min(latensi), 2),
        "maks_detik": round(max(latensi), 2),
    }


def _gpu() -> str | None:
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=10, check=True).stdout.strip()
        return out or None
    except (OSError, subprocess.SubprocessError):
        return None


def main() -> None:
    cfg = load_config("eval")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model", default=cfg["models"]["base"])
    ap.add_argument("--n", type=int, default=10, help="jumlah prompt terukur (default 10)")
    ap.add_argument("--cpu", action="store_true", help="paksa CPU (options.num_gpu=0)")
    args = ap.parse_args()

    g = cfg["generasi"]
    tambahan = {"num_gpu": 0} if args.cpu else None
    prompts = pilih_prompt(read_jsonl(cfg["file_prompt"]), args.n + 1)
    hasil = []
    for i, p in enumerate(prompts):
        msgs = build_messages(p["mode"], tema=p.get("tema"), sampiran=p.get("sampiran"))
        mulai = time.perf_counter()
        chat(args.model, msgs, temperature=g["temperature"], top_p=g["top_p"], num_predict=g["num_predict"],
             seed=g["seed"], timeout=cfg["ollama"]["timeout_detik"] * 5, opsi_tambahan=tambahan)
        detik = time.perf_counter() - mulai
        hasil.append({"id": p["id"], "mode": p["mode"], "latensi_detik": round(detik, 2)})
        print(f"[{'pemanasan' if i == 0 else i}] {p['id']}: {detik:.2f} detik")

    terukur = [h["latensi_detik"] for h in hasil[1:]]
    perangkat = "cpu" if args.cpu else "gpu"
    laporan = {
        "model": args.model,
        "perangkat_diminta": perangkat,
        "pemanasan_detik": hasil[0]["latensi_detik"],
        "terukur": ringkas(terukur),
        "per_mode": {m: ringkas([h["latensi_detik"] for h in hasil[1:] if h["mode"] == m])
                     for m in (MODE_TEMA, MODE_SAMPIRAN) if any(h["mode"] == m for h in hasil[1:])},
        "generasi": {k: g[k] for k in ("temperature", "top_p", "num_predict", "seed")},
        "lingkungan": {
            "ollama": requests.get(f"{_host().rstrip('/')}/api/version", timeout=10).json().get("version"),
            "os": platform.platform(),
            "cpu": platform.processor(),
            "gpu": _gpu(),
        },
        "rincian": hasil,
        "catatan": "Latensi wall-clock dari klien; panggilan pertama (memuat model) tidak dirata-rata.",
    }
    nama = re.sub(r"[^a-zA-Z0-9.]+", "-", args.model)
    path = METRICS / f"latensi_{nama}_{perangkat}.json"
    write_json(path, laporan)
    print(f"[ok] rata {laporan['terukur']['rata_detik']} detik -> {path}")


if __name__ == "__main__":
    main()
