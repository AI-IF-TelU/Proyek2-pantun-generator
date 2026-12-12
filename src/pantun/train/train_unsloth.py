"""Fine-tuning QLoRA dengan Unsloth. Butuh GPU NVIDIA (Colab T4 cukup).

Semua hyperparameter ada di configs/train.yaml.
Output:
  models/lora/<nama_eksperimen>/            adapter LoRA + tokenizer
  reports/training_logs/log_history.json    loss train & val per langkah (untuk kurva)

Jalankan: python -m pantun.train.train_unsloth [--config configs/train.yaml] [--maks-langkah 30]
`--maks-langkah` berguna untuk uji coba cepat sebelum training penuh.
"""

from __future__ import annotations

import argparse
import inspect
import json
import time
from pathlib import Path

import yaml

from pantun.paths import resolve, write_json


def _hanya_yang_didukung(cls, kwargs: dict) -> dict:
    """Saring argumen sesuai versi library (nama argumen TRL sering berubah antar versi)."""
    params = inspect.signature(cls.__init__).parameters
    return {k: v for k, v in kwargs.items() if k in params}


def _setelan_langkah(cfg: dict, maks_langkah: int) -> tuple[int, int, str]:
    """Atur batas smoke test dan strategi evaluasi/simpan sesuai jumlah langkah."""
    if maks_langkah == 0 or maks_langkah < -1:
        raise ValueError("--maks-langkah harus -1 (penuh) atau bilangan positif.")
    t = cfg["training"]
    langkah = maks_langkah if maks_langkah > 0 else -1
    interval = min(t["eval_steps"], langkah) if langkah > 0 else t["eval_steps"]
    strategi = "steps" if langkah > 0 else "epoch"
    return langkah, max(1, interval), strategi


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default="configs/train.yaml")
    ap.add_argument("--maks-langkah", type=int, default=-1, help="batasi jumlah langkah (uji coba)")
    args = ap.parse_args()
    with open(resolve(args.config), encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    max_steps, interval, strategi = _setelan_langkah(cfg, args.maks_langkah)
    m, lc, t, o = cfg["model"], cfg["lora"], cfg["training"], cfg["output"]

    # Impor berat di sini supaya modul lain (dan pytest) tidak butuh GPU.
    from unsloth import FastLanguageModel, is_bfloat16_supported  # noqa: I001
    from unsloth.chat_templates import get_chat_template, train_on_responses_only
    from datasets import load_dataset
    from trl import SFTConfig, SFTTrainer
    import torch

    # Batas allocator opsional untuk eksperimen pembanding kecil pada GPU bersama.
    fraksi = cfg.get("runtime", {}).get("fraksi_memori_gpu")
    if fraksi is not None:
        if not 0 < fraksi <= 1:
            raise ValueError("runtime.fraksi_memori_gpu harus lebih dari 0 dan paling besar 1.")
        torch.cuda.set_per_process_memory_fraction(fraksi)

    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=m["base"], max_seq_length=m["max_seq_length"], load_in_4bit=m["load_in_4bit"], dtype=None,
    )
    model = FastLanguageModel.get_peft_model(
        model,
        r=lc["r"],
        lora_alpha=lc["alpha"],
        lora_dropout=lc["dropout"],
        target_modules=lc["target_modules"],
        bias="none",
        use_gradient_checkpointing="unsloth",
        random_state=t["seed"],
    )
    tokenizer = get_chat_template(tokenizer, chat_template=m["chat_template"])

    ds = load_dataset("json", data_files={"train": str(resolve(t["train_file"])), "val": str(resolve(t["val_file"]))})

    def format_chat(batch):
        return {"text": [tokenizer.apply_chat_template(x, tokenize=False, add_generation_prompt=False)
                         for x in batch["messages"]]}

    ds = ds.map(format_chat, batched=True, remove_columns=ds["train"].column_names)
    print("Contoh data setelah template chat:\n", ds["train"][0]["text"])

    out_ckpt = resolve(o["folder_checkpoint"]) / cfg["nama_eksperimen"]
    sft_kwargs = dict(
        output_dir=str(out_ckpt),
        dataset_text_field="text",
        max_seq_length=m["max_seq_length"],   # TRL lama
        max_length=m["max_seq_length"],       # TRL baru
        packing=False,
        num_train_epochs=t["epochs"],
        max_steps=max_steps,
        learning_rate=t["learning_rate"],
        per_device_train_batch_size=t["per_device_batch_size"],
        per_device_eval_batch_size=t["per_device_batch_size"],
        gradient_accumulation_steps=t["gradient_accumulation_steps"],
        warmup_ratio=t["warmup_ratio"],
        weight_decay=t["weight_decay"],
        lr_scheduler_type=t["lr_scheduler"],
        logging_steps=t["logging_steps"],
        eval_strategy=strategi,
        evaluation_strategy=strategi,          # nama lama di transformers < 4.46
        eval_steps=interval,
        save_strategy=strategi,
        save_steps=interval,
        optim="adamw_8bit",
        fp16=not is_bfloat16_supported(),
        bf16=is_bfloat16_supported(),
        seed=t["seed"],
        report_to="none",
    )
    trainer_kwargs = dict(
        model=model,
        processing_class=tokenizer,            # TRL baru
        tokenizer=tokenizer,                   # TRL lama
        train_dataset=ds["train"],
        eval_dataset=ds["val"],
        args=SFTConfig(**_hanya_yang_didukung(SFTConfig, sft_kwargs)),
    )
    trainer = SFTTrainer(**_hanya_yang_didukung(SFTTrainer, trainer_kwargs))

    if t["train_on_responses_only"]:
        trainer = train_on_responses_only(
            trainer, instruction_part=t["penanda_user"], response_part=t["penanda_asisten"],
        )

    out_lora = resolve(o["folder_lora"]) / cfg["nama_eksperimen"]
    jalur_log = resolve(o["log_history"])
    catatan = {
        "nama_eksperimen": cfg["nama_eksperimen"],
        "config": cfg,
        "status": "berjalan",
        "durasi_detik": None,
        "train_loss_akhir": None,
        "log_history": [],
    }
    mulai = time.time()
    write_json(o["log_history"], catatan)
    try:
        stats = trainer.train()
        durasi = time.time() - mulai
        model.save_pretrained(str(out_lora))
        tokenizer.save_pretrained(str(out_lora))
        catatan.update({
            "status": "selesai",
            "durasi_detik": round(durasi),
            "train_loss_akhir": stats.training_loss,
            "log_history": trainer.state.log_history,
        })
    except Exception as e:
        catatan.update({
            "status": "gagal",
            "durasi_detik": round(time.time() - mulai),
            "log_history": trainer.state.log_history,
            "error": f"{type(e).__name__}: {e}",
        })
        write_json(o["log_history"], catatan)
        raise
    write_json(o["log_history"], catatan)
    print(json.dumps({"lora": str(out_lora), "durasi_menit": round(durasi / 60, 1),
                      "train_loss": stats.training_loss}, indent=2))


if __name__ == "__main__":
    main()
