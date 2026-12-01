"""Gabungkan LoRA ke model dasar lalu ekspor ke GGUF (format Ollama / LM Studio).

Output: models/gguf/<nama_eksperimen>/*.gguf
Jalankan (di Colab, setelah training): python -m pantun.train.export_gguf
Lalu unduh file .gguf ke laptop dan taruh di folder models/gguf/ yang sama.
"""

from __future__ import annotations

from pantun.paths import load_config, resolve


def main() -> None:
    cfg = load_config("train")
    o = cfg["output"]
    from unsloth import FastLanguageModel

    lora = resolve(o["folder_lora"]) / cfg["nama_eksperimen"]
    out = resolve(o["folder_gguf"]) / cfg["nama_eksperimen"]
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=str(lora), max_seq_length=cfg["model"]["max_seq_length"], load_in_4bit=True,
    )
    model.save_pretrained_gguf(str(out), tokenizer, quantization_method=o["kuantisasi_gguf"])
    hasil = sorted(out.parent.rglob("*.gguf"))
    print("[ok] file GGUF:")
    for p in hasil:
        print(f"     {p}  ({p.stat().st_size / 1e9:.2f} GB)")


if __name__ == "__main__":
    main()
