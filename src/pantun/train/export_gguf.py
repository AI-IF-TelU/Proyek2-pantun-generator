"""Gabungkan LoRA ke model dasar lalu ekspor ke GGUF (format Ollama / LM Studio).

Output: models/gguf/<nama_eksperimen>/*.gguf
Jalankan (di Colab, setelah training): python -m pantun.train.export_gguf
Lalu unduh file .gguf ke laptop dan taruh di folder models/gguf/ yang sama.
"""

from __future__ import annotations

import json

from pantun.paths import load_config, resolve


def main() -> None:
    cfg = load_config("train")
    o = cfg["output"]
    from unsloth import FastLanguageModel

    lora = resolve(o["folder_lora"]) / cfg["nama_eksperimen"]
    out = resolve(o["folder_gguf"]) / cfg["nama_eksperimen"]
    if not lora.is_dir():
        raise FileNotFoundError(
            f"Adapter LoRA tidak ditemukan: {lora}. Jalankan training penuh terlebih dahulu."
        )
    log_path = resolve(o["log_history"])
    if log_path.is_file():
        log = json.loads(log_path.read_text(encoding="utf-8"))
        if log.get("status") == "gagal":
            raise RuntimeError(f"Log menunjukkan training gagal: {log.get('error', 'error tidak tercatat')}")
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
