"""Gabungkan LoRA ke model dasar lalu ekspor ke GGUF (format Ollama / LM Studio).

Output: models/gguf/<nama_eksperimen>/*.gguf
Jalankan (di Colab, setelah training): python -m pantun.train.export_gguf
Lalu unduh file .gguf ke laptop dan taruh di folder models/gguf/ yang sama.
"""

from __future__ import annotations

import json
from pathlib import Path

from pantun.paths import load_config, resolve


def _pastikan_training_selesai(jalur_log: Path) -> dict:
    """Tolak ekspor jika log tidak ada atau training belum selesai."""
    if not jalur_log.is_file():
        raise FileNotFoundError(
            f"Log training tidak ditemukan: {jalur_log}. Jalankan training penuh terlebih dahulu."
        )
    log = json.loads(jalur_log.read_text(encoding="utf-8"))
    status = log.get("status")
    if status != "selesai":
        alasan = log.get("error", "")
        raise RuntimeError(
            f"Training belum berstatus selesai (status: {status or 'tidak diketahui'}). {alasan}".strip()
        )
    return log


def main() -> None:
    cfg = load_config("train")
    o = cfg["output"]
    lora = resolve(o["folder_lora"]) / cfg["nama_eksperimen"]
    out = resolve(o["folder_gguf"]) / cfg["nama_eksperimen"]
    if not lora.is_dir():
        raise FileNotFoundError(
            f"Adapter LoRA tidak ditemukan: {lora}. Jalankan training penuh terlebih dahulu."
        )
    _pastikan_training_selesai(resolve(o["log_history"]))

    # Impor berat hanya setelah validasi prasyarat agar pemeriksaan CPU-only tetap ringan.
    from unsloth import FastLanguageModel

    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=str(lora), max_seq_length=cfg["model"]["max_seq_length"], load_in_4bit=True,
    )
    model.save_pretrained_gguf(str(out), tokenizer, quantization_method=o["kuantisasi_gguf"])
    hasil = sorted(out.parent.rglob("*.gguf"))
    if not hasil:
        raise FileNotFoundError(f"Ekspor selesai tetapi tidak ada berkas GGUF di {out}.")
    print("[ok] file GGUF:")
    for p in hasil:
        print(f"     {p}  ({p.stat().st_size / 1e9:.2f} GB)")


if __name__ == "__main__":
    main()
