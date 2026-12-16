"""Uji GGUF yang sama di LM Studio (alternatif Ollama) dengan prompt dan pengecekan yang sama.

LM Studio menyediakan API kompatibel OpenAI (`/v1/chat/completions`). Prompt dibangun oleh
`pantun.prompts`, parameter generasi dari `configs/eval.yaml` (lewat `opsi_generasi` UI), dan
hasil diperiksa oleh `periksa` (parser + `rules.py`) sehingga bisa dibandingkan dengan Ollama.

Syarat: LM Studio terpasang, model diimpor (`lms import`), dimuat (`lms load`), dan server
menyala (`lms server start`). Lihat tutorial Bab 4.6.

Jalankan:
  python -m pantun.deploy.uji_lmstudio --model llama32-3b-r16-v1
Output: reports/eval/lmstudio_uji.jsonl
"""

from __future__ import annotations

import argparse
import time

import requests

from pantun.app.gradio_app import opsi_generasi, periksa
from pantun.paths import EVAL_OUT, load_config, read_jsonl, write_jsonl
from pantun.prompts import build_messages

# Prompt skenario demo final (tutorial Bab 5.1): 3 tema, 2 sampiran, 1 contoh gagal.
ID_DEFAULT = ["uji-tema-002", "uji-tema-005", "uji-tema-011", "uji-smp-004", "uji-smp-014", "uji-tema-007"]


def payload_openai(model: str, messages: list[dict], opsi: dict) -> dict:
    """Terjemahkan opsi generasi bersama ke nama parameter API OpenAI."""
    return {"model": model, "messages": messages, "stream": False,
            "temperature": opsi["temperature"], "top_p": opsi["top_p"],
            "max_tokens": opsi["num_predict"], "seed": opsi["seed"]}


def chat_lmstudio(host: str, model: str, messages: list[dict], opsi: dict) -> str:
    r = requests.post(f"{host.rstrip('/')}/v1/chat/completions",
                      json=payload_openai(model, messages, opsi), timeout=opsi["timeout"])
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


def main() -> None:
    cfg = load_config("eval")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--host", default="http://localhost:1234")
    ap.add_argument("--model", default="llama32-3b-r16-v1", help="identifier dari `lms ps`")
    ap.add_argument("--id", nargs="*", default=ID_DEFAULT, help="id prompt dari prompts_uji.jsonl")
    args = ap.parse_args()

    prompts = {p["id"]: p for p in read_jsonl(cfg["file_prompt"])}
    opsi = opsi_generasi()
    hasil = []
    for pid in args.id:
        p = prompts[pid]
        sampiran = p.get("sampiran")
        msgs = build_messages(p["mode"], tema=p.get("tema"), sampiran=sampiran)
        mulai = time.perf_counter()
        out = chat_lmstudio(args.host, args.model, msgs, opsi)
        detik = round(time.perf_counter() - mulai, 2)
        _, cek, patuh = periksa(out, p["mode"], sampiran)
        hasil.append({"id": pid, "mode": p["mode"], "prompt_singkat": p.get("tema") or " / ".join(sampiran),
                      "runtime": "lmstudio", "model": args.model, "output": out, "format_patuh": patuh,
                      "cek": cek.to_dict(), "latensi_detik": detik})
        print(f"{pid}: valid={cek.valid} rima={'-'.join(cek.rima)} ({detik}s)")
    write_jsonl(EVAL_OUT / "lmstudio_uji.jsonl", hasil)
    print(f"[ok] {sum(r['cek']['valid'] for r in hasil)}/{len(hasil)} valid → {EVAL_OUT / 'lmstudio_uji.jsonl'}")


if __name__ == "__main__":
    main()
