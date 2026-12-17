"""Validasi set prompt resmi agar generasi dan score memakai sumber yang sama."""

from __future__ import annotations

from collections import Counter


def validasi_prompt_sumber(prompts: list[dict], konfigurasi: dict) -> None:
    """Pastikan jumlah, mode, ID, dan field prompt sesuai kontrak evaluasi."""
    target = konfigurasi["prompt_resmi"]
    ids = [prompt.get("id") for prompt in prompts]
    if len(prompts) != target["jumlah"]:
        raise ValueError(
            f"Evaluasi resmi memerlukan {target['jumlah']} prompt, ditemukan {len(prompts)}."
        )
    if None in ids or len(ids) != len(set(ids)):
        raise ValueError("Prompt sumber memiliki ID kosong atau duplikat.")
    jumlah_mode = Counter(prompt.get("mode") for prompt in prompts)
    if dict(jumlah_mode) != target["per_mode"]:
        raise ValueError(
            f"Komposisi mode prompt tidak sesuai configs/eval.yaml: {dict(jumlah_mode)}."
        )
    for prompt in prompts:
        if prompt["mode"] == "tema" and (
            not isinstance(prompt.get("tema"), str) or not prompt["tema"].strip()
        ):
            raise ValueError(f"Prompt {prompt['id']}: field tema harus berupa teks.")
        if prompt["mode"] == "sampiran":
            sampiran = prompt.get("sampiran")
            if (not isinstance(sampiran, list) or len(sampiran) != 2
                    or not all(isinstance(baris, str) and baris.strip() for baris in sampiran)):
                raise ValueError(f"Prompt {prompt['id']}: sampiran harus berisi dua baris.")
