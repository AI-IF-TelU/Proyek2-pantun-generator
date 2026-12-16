"""Buat deploy/Modelfile untuk Ollama dari file GGUF + SYSTEM_PROMPT di prompts.py.

SYSTEM diambil dari prompts.py agar sama persis dengan saat training.

Jalankan:
  python -m pantun.deploy.make_modelfile
  ollama create pantun-llama32 -f deploy/Modelfile
"""

from __future__ import annotations

import argparse
import os
import re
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


_RE_SHARD = re.compile(r"-(\d{5})-of-(\d{5})\.gguf$")


def pilih_gguf(semua: list[Path]) -> Path:
    """Pilih GGUF untuk FROM. GGUF terpecah (`-0000N-of-0000M`) diwakili shard pertama,
    dan semua shard harus ada di folder yang sama (llama.cpp memuat sisanya otomatis)."""
    kandidat = []
    for p in semua:
        m = _RE_SHARD.search(p.name)
        if not m:
            kandidat.append(p)
            continue
        if int(m.group(1)) != 1:
            continue
        total = int(m.group(2))
        hilang = [p.with_name(_RE_SHARD.sub(f"-{i:05d}-of-{total:05d}.gguf", p.name))
                  for i in range(2, total + 1)]
        hilang = [h.name for h in hilang if not h.exists()]
        if hilang:
            raise SystemExit(f"Shard GGUF belum lengkap di {p.parent}: {', '.join(hilang)}")
        kandidat.append(p)
    if not kandidat:
        raise SystemExit("Tidak ada file .gguf di models/gguf/. Ekspor dulu (pantun.train.export_gguf) "
                         "atau satukan handoff (pantun.deploy.restore_gguf).")
    return max(kandidat, key=lambda p: p.stat().st_mtime)


def sumber_from(gguf: Path) -> Path:
    """Path untuk baris FROM. GGUF terpecah ditulis sebagai FOLDER-nya: `ollama create` hanya menyalin
    file yang disebut di FROM, sehingga FROM shard 00001 gagal ("has 1 shards, expected 2")."""
    if not _RE_SHARD.search(gguf.name):
        return gguf
    awalan = _RE_SHARD.sub("", gguf.name)
    asing = [p.name for p in gguf.parent.glob("*.gguf") if not p.name.startswith(awalan + "-")]
    if asing:
        raise SystemExit(f"Folder {gguf.parent} juga berisi GGUF lain ({', '.join(asing)}); "
                         "pindahkan agar Ollama hanya membaca shard model ini.")
    return gguf.parent


def cari_gguf() -> str:
    gguf = pilih_gguf(sorted((MODELS / "gguf").rglob("*.gguf")))
    return Path(os.path.relpath(sumber_from(gguf), DEPLOY)).as_posix()


def isi_modelfile(gguf: str, cfg: dict) -> str:
    """Teks Modelfile: FROM, TEMPLATE & stop dari keluarga template, SYSTEM dari prompts.py, PARAMETER."""
    t = TEMPLATES[cfg["template"]]
    isi = [f"FROM {gguf}", "", f'TEMPLATE """{t["template"]}"""', "", f'SYSTEM """{SYSTEM_PROMPT}"""', ""]
    isi += [f'PARAMETER stop "{s}"' for s in t["stop"]]
    isi += [f"PARAMETER {k} {v}" for k, v in cfg["parameter"].items()]
    return "\n".join(isi) + "\n"


def main() -> None:
    cfg = load_config("eval")["modelfile"]
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--gguf", help="path file .gguf (default: yang terbaru di models/gguf/; "
                                   "untuk GGUF terpecah sebut shard 00001, FROM menjadi foldernya)")
    args = ap.parse_args()

    if args.gguf:
        gguf = Path(os.path.relpath(sumber_from(pilih_gguf([resolve(args.gguf)])), DEPLOY)).as_posix()
    else:
        gguf = cari_gguf()
    out = resolve(cfg["file_output"])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(isi_modelfile(gguf, cfg), encoding="utf-8")
    nama = load_config("eval")["models"]["ft"]
    print(f"[ok] {out}\nLangkah berikutnya:\n  ollama create {nama} -f {cfg['file_output']}\n  ollama run {nama}")


if __name__ == "__main__":
    main()
