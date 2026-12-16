"""Uji adapter dengan satu set kasus bersama dan simpan keluaran yang dapat diperiksa."""

from __future__ import annotations

import argparse
import time

import yaml

from pantun.paths import EVAL_OUT, resolve, write_jsonl
from pantun.prompts import build_messages, parse_output
from pantun.rules import cek_pantun


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True, help="konfigurasi training adapter")
    ap.add_argument("--suite", default="configs/adapter_suite.yaml")
    args = ap.parse_args()
    cfg = yaml.safe_load(resolve(args.config).read_text(encoding="utf-8"))
    suite = yaml.safe_load(resolve(args.suite).read_text(encoding="utf-8"))
    from unsloth import FastLanguageModel
    from unsloth.chat_templates import get_chat_template
    import torch

    folder = resolve(cfg["output"]["folder_lora"]) / cfg["nama_eksperimen"]
    model, tok = FastLanguageModel.from_pretrained(
        model_name=str(folder), max_seq_length=cfg["model"]["max_seq_length"], load_in_4bit=True,
    )
    tok = get_chat_template(tok, chat_template=cfg["model"]["chat_template"])
    FastLanguageModel.for_inference(model)
    hasil = []
    for kasus in suite["kasus"]:
        torch.manual_seed(suite["seed"])
        mode = kasus["mode"]
        msgs = build_messages(mode, tema=kasus.get("tema"), sampiran=kasus.get("sampiran"))
        encoded = tok.apply_chat_template(
            msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True,
        )
        if isinstance(encoded, torch.Tensor):
            encoded = {"input_ids": encoded.to("cuda")}
        else:
            encoded = {k: v.to("cuda") for k, v in encoded.items()}
        mulai = time.perf_counter()
        with torch.inference_mode():
            out = model.generate(**encoded, **suite["generasi"])
        teks = tok.decode(out[0][encoded["input_ids"].shape[1]:], skip_special_tokens=True)
        baris, _ = parse_output(teks, mode, sampiran=kasus.get("sampiran"))
        lengkap = list(kasus.get("sampiran", [])) + baris
        hasil.append({"mode": mode, "input": {k: v for k, v in kasus.items() if k != "mode"},
                      "raw": teks, "pantun": lengkap, "checks": cek_pantun(lengkap).to_dict(),
                      "latensi_detik": round(time.perf_counter() - mulai, 3),
                      "seed": suite["seed"], "eksperimen": cfg["nama_eksperimen"],
                      "generasi": suite["generasi"], "model_dasar": cfg["model"]["base"]})
        print(f"[ok] {cfg['nama_eksperimen']} {len(hasil)}/{len(suite['kasus'])}", flush=True)
    output = EVAL_OUT / f"adapter_{cfg['nama_eksperimen']}.jsonl"
    write_jsonl(output, hasil)
    print(f"[ok] Keluaran uji eksploratif: {output}")


if __name__ == "__main__":
    main()
