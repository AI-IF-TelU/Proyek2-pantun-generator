"""Cadangkan adapter dan checkpoint akhir yang telah selesai, beserta checksum."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import tarfile
from pathlib import Path

import yaml

from pantun.paths import TRAIN_LOGS, resolve, write_json


def _pastikan_penuh(cfg: dict, state: dict) -> None:
    """Tolak checkpoint smoke untuk kontrak training penuh satu GPU proyek ini."""
    t = cfg["training"]
    with resolve(t["train_file"]).open(encoding="utf-8") as src:
        jumlah = sum(1 for line in src if line.strip())
    efektif = t["per_device_batch_size"] * t["gradient_accumulation_steps"]
    wajib = math.ceil(math.ceil(jumlah / efektif) * t["epochs"])
    if state["global_step"] < wajib:
        raise ValueError(f"Checkpoint belum memenuhi training penuh: {state['global_step']}/{wajib} langkah.")


def buat_arsip(sumber: dict[str, Path], tujuan: Path, batas_byte: int) -> dict:
    """Tulis arsip dan potongan berchecksum tanpa menimpa cadangan yang sudah ada."""
    if batas_byte <= 0:
        raise ValueError("Ukuran potongan harus positif.")
    tujuan.mkdir(parents=True, exist_ok=True)
    archive = tujuan / "adapter-checkpoint.tar.gz"
    with tarfile.open(archive, "x:gz") as tf:
        for nama, path in sumber.items():
            tf.add(path, arcname=nama)
    files = []
    seluruh = hashlib.sha256()
    with archive.open("rb") as src:
        i = 0
        while block := src.read(batas_byte):
            i += 1
            part = tujuan / f"{archive.name}.part{i:02d}"
            with part.open("xb") as dst:
                dst.write(block)
            seluruh.update(block)
            files.append({"nama": part.name, "byte": len(block),
                          "sha256": hashlib.sha256(block).hexdigest()})
    return {"files": files, "shards": [{"nama": archive.name, "jumlah_bagian": len(files),
            "byte": archive.stat().st_size, "sha256": seluruh.hexdigest()}]}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True)
    ap.add_argument("--backup-config", default="configs/backup.yaml")
    args = ap.parse_args()
    cfg = yaml.safe_load(resolve(args.config).read_text(encoding="utf-8"))
    backup = yaml.safe_load(resolve(args.backup_config).read_text(encoding="utf-8"))
    log = json.loads(resolve(cfg["output"]["log_history"]).read_text(encoding="utf-8"))
    if log.get("status") != "selesai":
        raise ValueError("Training belum selesai; cadangan penuh tidak dibuat.")
    if log.get("config") != cfg:
        raise ValueError("Konfigurasi saat ini berbeda dari konfigurasi pada log training.")
    name = cfg["nama_eksperimen"]
    adapter = resolve(cfg["output"]["folder_lora"]) / name
    folder = resolve(cfg["output"]["folder_checkpoint"]) / name
    checkpoints = sorted(folder.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1]))
    if not checkpoints or not (adapter / "adapter_model.safetensors").is_file():
        raise FileNotFoundError("Adapter/checkpoint akhir tidak ditemukan.")
    final = checkpoints[-1]
    state = json.loads((final / "trainer_state.json").read_text(encoding="utf-8"))
    _pastikan_penuh(cfg, state)
    if state["global_step"] != max(x.get("step", 0) for x in log["log_history"]):
        raise ValueError("Checkpoint akhir tidak sesuai langkah terakhir log.")
    manifest = buat_arsip({"adapter": adapter, "checkpoint": final,
                          "train.yaml": resolve(args.config),
                          "log_history.json": resolve(cfg["output"]["log_history"])},
                          resolve(backup["folder"]) / name, backup["ukuran_bagian_mib"] * 1024 * 1024)
    manifest.update({"kandidat": name, "config": args.config, "global_step": state["global_step"],
                     "epoch": state.get("epoch"), "status_training": log["status"],
                     "config_sha256": hashlib.sha256(resolve(args.config).read_bytes()).hexdigest(),
                     "log_sha256": hashlib.sha256(resolve(cfg["output"]["log_history"]).read_bytes()).hexdigest(),
                     "train_sha256": hashlib.sha256(resolve(cfg["training"]["train_file"]).read_bytes()).hexdigest(),
                     "val_sha256": hashlib.sha256(resolve(cfg["training"]["val_file"]).read_bytes()).hexdigest()})
    # Hash mentah mencatat sumber run; hash LF memeriksa isi lintas checkout Git.
    for label, path in {"config": resolve(args.config),
                        "log": resolve(cfg["output"]["log_history"]),
                        "train": resolve(cfg["training"]["train_file"]),
                        "val": resolve(cfg["training"]["val_file"])}.items():
        manifest[f"{label}_sha256_lf"] = hashlib.sha256(
            path.read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
    out = TRAIN_LOGS / f"backup_{name}.json"
    write_json(out, manifest)
    print(f"[ok] Cadangan dan checksum dibuat: {out}")


if __name__ == "__main__":
    main()
