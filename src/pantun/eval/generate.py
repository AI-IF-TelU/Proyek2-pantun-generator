"""Jalankan semua prompt uji ke satu model (base atau ft) lewat Ollama.

Model dasar diberi SYSTEM_PROMPT yang sama dengan model fine-tuned supaya adil:
perbedaan hasil murni karena fine-tuning, bukan karena instruksi.

Output: reports/eval/output_<tag>.jsonl
Jalankan:
  python -m pantun.eval.generate --tag base
  python -m pantun.eval.generate --tag ft
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from datetime import datetime, timezone

import requests

from pantun.eval.ollama_client import _host, chat, model_tersedia
from pantun.paths import load_config, read_jsonl, resolve, write_jsonl
from pantun.prompts import build_messages
from pantun.eval.validation import validasi_prompt_sumber


def main() -> None:
    cfg = load_config("eval")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True, choices=list(cfg["models"]))
    ap.add_argument("--batas", type=int, default=0, help="hanya N prompt pertama (uji coba)")
    args = ap.parse_args()
    prompts = read_jsonl(cfg["file_prompt"])
    try:
        validasi_prompt_sumber(prompts, cfg)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    model = cfg["models"][args.tag]
    try:
        models = model_tersedia()
    except requests.exceptions.RequestException as exc:
        raise SystemExit(
            "Tidak dapat menghubungi Ollama di "
            f"{_host()}. Jalankan layanan Ollama dan periksa OLLAMA_HOST."
        ) from exc
    if model not in models and f"{model}:latest" not in models:
        raise SystemExit(f"Model '{model}' belum ada di Ollama. Lihat deploy/README.md.")

    endpoint = _host().rstrip("/")
    runtime = requests.get(f"{endpoint}/api/version", timeout=10).json()
    detail = requests.post(f"{endpoint}/api/show", json={"model": model}, timeout=30).json()

    if args.batas:
        prompts = prompts[: args.batas]
    g = cfg["generasi"]
    hasil = []
    for i, p in enumerate(prompts, 1):
        msgs = build_messages(p["mode"], tema=p.get("tema"), sampiran=p.get("sampiran"))
        mulai = time.time()
        out = chat(model, msgs, temperature=g["temperature"], top_p=g["top_p"],
                   num_predict=g["num_predict"], seed=g["seed"], timeout=cfg["ollama"]["timeout_detik"])
        hasil.append({**p, "tag": args.tag, "model": model, "output": out,
                      "latensi_detik": round(time.time() - mulai, 2), "generasi": g})
        print(f"[{i}/{len(prompts)}] {p['id']} ({hasil[-1]['latensi_detik']}s)")

    path = resolve(cfg["folder_output"]) / f"output_{args.tag}.jsonl"
    write_jsonl(path, hasil)
    prompt_path = resolve(cfg["file_prompt"])
    checksum = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    manifest = {
        "dibuat_utc": datetime.now(timezone.utc).isoformat(),
        "tag": args.tag,
        "model": model,
        "model_detail_ollama": detail.get("details", {}),
        "ollama": runtime.get("version"),
        "python": sys.version,
        "platform": platform.platform(),
        "generasi": g,
        "jumlah_prompt": len(prompts),
        "sha256_prompt": checksum(prompt_path),
        "sha256_output": checksum(path),
        "file_output": path.name,
    }
    (path.parent / f"manifest_{args.tag}.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[ok] {len(hasil)} output -> {path}")


if __name__ == "__main__":
    main()
