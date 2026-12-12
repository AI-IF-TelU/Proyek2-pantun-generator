"""Satukan potongan GGUF yang diunduh Anggota 3 dan periksa SHA-256 manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from pantun.paths import MODELS, resolve


def satukan(manifest: dict, bagian: Path, output: Path) -> list[Path]:
    """Periksa tiap potongan sebelum menyatukannya; jangan timpa file yang sudah ada."""
    hasil = []
    output.mkdir(parents=True, exist_ok=True)
    for shard in manifest["shards"]:
        nama = shard["nama"]
        if Path(nama).name != nama or "/" in nama or "\\" in nama:
            raise ValueError("Nama shard harus berupa nama file saja.")
        items = [x for x in manifest["files"] if x["nama"].startswith(nama + ".part")]
        items.sort(key=lambda x: x["nama"])
        if len(items) != shard["jumlah_bagian"]:
            raise ValueError(f"Jumlah potongan tidak lengkap: {nama}")
        if any(item["nama"] != f"{nama}.part{i:02d}" for i, item in enumerate(items, 1)):
            raise ValueError(f"Urutan/nama potongan tidak valid: {nama}")
        target = output / nama
        if target.exists():
            raise FileExistsError(f"File sudah ada; tidak ditimpa: {target}")
        sementara = target.with_suffix(target.suffix + ".tmp")
        digest = hashlib.sha256()
        ukuran = 0
        with sementara.open("xb") as dst:
            try:
                for item in items:
                    sumber = bagian / item["nama"]
                    part_hash = hashlib.sha256()
                    part_size = 0
                    with sumber.open("rb") as src:
                        for block in iter(lambda: src.read(1024 * 1024), b""):
                            dst.write(block)
                            digest.update(block)
                            part_hash.update(block)
                            part_size += len(block)
                    if part_size != item["byte"] or part_hash.hexdigest() != item["sha256"]:
                        raise ValueError(f"Ukuran/checksum potongan tidak cocok: {sumber.name}")
                    ukuran += part_size
                if ukuran != shard["byte"] or digest.hexdigest() != shard["sha256"]:
                    raise ValueError(f"Ukuran/checksum shard tidak cocok: {nama}")
            except Exception:
                dst.close()
                sementara.unlink()
                raise
        sementara.rename(target)
        hasil.append(target)
    return hasil


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", default="deploy/GGUF_HANDOFF.json")
    ap.add_argument("--bagian", required=True, help="folder berisi file .partXX yang diunduh")
    ap.add_argument("--output", help="folder hasil; default models/gguf/<kandidat>")
    args = ap.parse_args()
    manifest = json.loads(resolve(args.manifest).read_text(encoding="utf-8"))
    folder = resolve(args.output) if args.output else MODELS / "gguf" / manifest["kandidat"]
    for path in satukan(manifest, resolve(args.bagian), folder):
        print(f"[ok] SHA-256 cocok: {path}")


if __name__ == "__main__":
    main()
