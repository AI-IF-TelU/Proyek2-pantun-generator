"""Uji cepat adapter LoRA langsung di Colab (sebelum ekspor ke GGUF).

Jalankan:
  python -m pantun.train.coba_lora --tema persahabatan
  python -m pantun.train.coba_lora --sampiran "Pergi ke pasar membeli tomat," "Jangan lupa membeli kain,"
"""

from __future__ import annotations

import argparse

from pantun.paths import load_config, resolve
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages, parse_output
from pantun.rules import cek_pantun


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tema")
    ap.add_argument("--sampiran", nargs=2)
    ap.add_argument("--n", type=int, default=3, help="jumlah pantun yang dihasilkan")
    args = ap.parse_args()
    cfg = load_config("train")

    from unsloth import FastLanguageModel
    from unsloth.chat_templates import get_chat_template

    lora = resolve(cfg["output"]["folder_lora"]) / cfg["nama_eksperimen"]
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=str(lora), max_seq_length=cfg["model"]["max_seq_length"], load_in_4bit=True,
    )
    tokenizer = get_chat_template(tokenizer, chat_template=cfg["model"]["chat_template"])
    FastLanguageModel.for_inference(model)

    mode = MODE_SAMPIRAN if args.sampiran else MODE_TEMA
    msgs = build_messages(mode, tema=args.tema, sampiran=args.sampiran)
    ids = tokenizer.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt").to("cuda")
    for i in range(args.n):
        out = model.generate(input_ids=ids, max_new_tokens=100, do_sample=True, temperature=0.8, top_p=0.9)
        teks = tokenizer.decode(out[0][ids.shape[1]:], skip_special_tokens=True)
        baris, _ = parse_output(teks, mode, sampiran=args.sampiran)
        lengkap = (list(args.sampiran) + baris) if args.sampiran else baris
        print(f"\n--- #{i + 1} {'✅' if cek_pantun(lengkap).valid else '❌'}\n" + "\n".join(lengkap))


if __name__ == "__main__":
    main()
