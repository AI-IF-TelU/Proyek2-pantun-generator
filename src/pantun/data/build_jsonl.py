"""Langkah 4: ubah pantun bertema menjadi dataset instruksi (format chat) + prompt uji.

Split dilakukan PER PANTUN sebelum dibuat contoh per mode, supaya satu pantun
tidak muncul di train dan test sekaligus (kebocoran data).

Output:
  data/processed/{train,val,test}.jsonl   -> {"messages": [...], "meta": {...}}
  data/eval/prompts_uji.jsonl             -> prompt untuk evaluasi sebelum/sesudah

Jalankan: python -m pantun.data.build_jsonl
"""

from __future__ import annotations

import random
from collections import Counter

from pantun.paths import load_config, read_jsonl, write_jsonl
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages


def split_data(data: list[dict], rasio: dict[str, float], seed: int) -> dict[str, list[dict]]:
    acak = data[:]
    random.Random(seed).shuffle(acak)
    n = len(acak)
    n_train = int(n * rasio["train"])
    n_val = int(n * rasio["val"])
    return {
        "train": acak[:n_train],
        "val": acak[n_train : n_train + n_val],
        "test": acak[n_train + n_val :],
    }


def contoh_dari_pantun(row: dict, modes: list[str]) -> list[dict]:
    b = row["baris"]
    out = []
    meta = {"id": row["id"], "tema": row.get("tema", "umum")}
    if MODE_TEMA in modes:
        out.append({
            "messages": build_messages(MODE_TEMA, tema=meta["tema"], jawaban="\n".join(b)),
            "meta": {**meta, "mode": MODE_TEMA},
        })
    if MODE_SAMPIRAN in modes:
        out.append({
            "messages": build_messages(MODE_SAMPIRAN, sampiran=b[:2], jawaban="\n".join(b[2:])),
            "meta": {**meta, "mode": MODE_SAMPIRAN},
        })
    return out


def buat_prompt_uji(test: list[dict], cfg: dict, daftar_tema: list[str], seed: int) -> list[dict]:
    rng = random.Random(seed)
    semua_tema = daftar_tema + cfg["tema_tambahan"]
    prompts = []
    for i in range(cfg["n_tema"]):
        tema = semua_tema[i % len(semua_tema)]
        prompts.append({"id": f"uji-tema-{i:03d}", "mode": MODE_TEMA, "tema": tema,
                        "tema_di_luar_data": tema in cfg["tema_tambahan"]})
    for i, row in enumerate(rng.sample(test, min(cfg["n_sampiran"], len(test)))):
        prompts.append({"id": f"uji-smp-{i:03d}", "mode": MODE_SAMPIRAN, "sampiran": row["baris"][:2],
                        "referensi_isi": row["baris"][2:], "sumber_id": row["id"]})
    return prompts


def main() -> None:
    cfg_all = load_config("data")
    cfg = cfg_all["dataset"]
    data = read_jsonl(cfg_all["label_tema"]["file_output"])

    split = split_data(data, cfg["rasio_split"], cfg["seed"])
    for nama, rows in split.items():
        contoh = [c for r in rows for c in contoh_dari_pantun(r, cfg["mode"])]
        random.Random(cfg["seed"]).shuffle(contoh)
        n = write_jsonl(f"{cfg['folder_output']}/{nama}.jsonl", contoh)
        mode_count = Counter(c["meta"]["mode"] for c in contoh)
        print(f"[ok] {nama:<5}: {len(rows):>5} pantun -> {n:>5} contoh {dict(mode_count)}")

    prompts = buat_prompt_uji(split["test"], cfg["prompt_uji"], list(cfg_all["label_tema"]["kata_kunci"]), cfg["seed"])
    write_jsonl(cfg["prompt_uji"]["file_output"], prompts)
    print(f"[ok] {len(prompts)} prompt uji -> {cfg['prompt_uji']['file_output']}")


if __name__ == "__main__":
    main()
