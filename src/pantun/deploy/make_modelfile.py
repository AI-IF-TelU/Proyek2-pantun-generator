"""Buat deploy/Modelfile untuk Ollama dari file GGUF + SYSTEM_PROMPT di prompts.py.

SYSTEM diambil dari prompts.py agar sama persis dengan saat training.

Jalankan:
  python -m pantun.deploy.make_modelfile
  ollama create pantun-llama32 -f deploy/Modelfile
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from pantun.paths import DEPLOY, MODELS, load_config, resolve
from pantun.prompts import SYSTEM_PROMPT

TEMPLATES = {
    "llama3": {
        "template": (
            "{{ if .System }}<|start_header_id|>system<|end_header_id|>\n\n{{ .System }}<|eot_id|>{{ end }}"
            "{{ if .Prompt }}<|start_header_id|>user<|end_header_id|>\n\n{{ .Prompt }}<|eot_id|>{{ end }}"
            "<|start_header_id|>assistant<|end_header_id|>\n\n{{ .Response }}<|eot_id|>"
        ),
        "stop": ["<|eot_id|>", "<|start_header_id|>", "<|end_header_id|>"],
    },
    "gemma2": {
        "template": (
            "<start_of_turn>user\n{{ if .System }}{{ .System }}\n\n{{ end }}{{ .Prompt }}<end_of_turn>\n"
            "<start_of_turn>model\n{{ .Response }}<end_of_turn>\n"
        ),
        "stop": ["<end_of_turn>", "<start_of_turn>"],
    },
    "chatml": {  # Qwen 2.5
        "template": (
            "{{ if .System }}<|im_start|>system\n{{ .System }}<|im_end|>\n{{ end }}"
            "{{ if .Prompt }}<|im_start|>user\n{{ .Prompt }}<|im_end|>\n{{ end }}"
            "<|im_start|>assistant\n{{ .Response }}<|im_end|>\n"
        ),
        "stop": ["<|im_end|>", "<|im_start|>"],
    },
}


def cari_gguf() -> str:
    semua = sorted((MODELS / "gguf").rglob("*.gguf"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not semua:
        raise SystemExit("Tidak ada file .gguf di models/gguf/. Ekspor dulu (pantun.train.export_gguf).")
    return Path(os.path.relpath(semua[0], DEPLOY)).as_posix()


def main() -> None:
    cfg = load_config("eval")["modelfile"]
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--gguf", help="path file .gguf (default: yang terbaru di models/gguf/)")
    args = ap.parse_args()

    gguf = Path(os.path.relpath(resolve(args.gguf), DEPLOY)).as_posix() if args.gguf else cari_gguf()
    t = TEMPLATES[cfg["template"]]
    isi = [f"FROM {gguf}", "", f'TEMPLATE """{t["template"]}"""', "", f'SYSTEM """{SYSTEM_PROMPT}"""', ""]
    isi += [f'PARAMETER stop "{s}"' for s in t["stop"]]
    isi += [f"PARAMETER {k} {v}" for k, v in cfg["parameter"].items()]

    out = resolve(cfg["file_output"])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(isi) + "\n", encoding="utf-8")
    nama = load_config("eval")["models"]["ft"]
    print(f"[ok] {out}\nLangkah berikutnya:\n  ollama create {nama} -f {cfg['file_output']}\n  ollama run {nama}")


if __name__ == "__main__":
    main()
