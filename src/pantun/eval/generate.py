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
import time

from pantun.eval.ollama_client import chat, model_tersedia
from pantun.paths import load_config, read_jsonl, resolve, write_jsonl
from pantun.prompts import build_messages


def main() -> None:
    cfg = load_config("eval")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tag", required=True, choices=list(cfg["models"]))
    ap.add_argument("--batas", type=int, default=0, help="hanya N prompt pertama (uji coba)")
    args = ap.parse_args()

    model = cfg["models"][args.tag]
    if model not in model_tersedia() and f"{model}:latest" not in model_tersedia():
        raise SystemExit(f"Model '{model}' belum ada di Ollama. Lihat deploy/README.md.")

    prompts = read_jsonl(cfg["file_prompt"])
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
                      "latensi_detik": round(time.time() - mulai, 2)})
        print(f"[{i}/{len(prompts)}] {p['id']} ({hasil[-1]['latensi_detik']}s)")

    path = resolve(cfg["folder_output"]) / f"output_{args.tag}.jsonl"
    write_jsonl(path, hasil)
    print(f"[ok] {len(hasil)} output -> {path}")


if __name__ == "__main__":
    main()
