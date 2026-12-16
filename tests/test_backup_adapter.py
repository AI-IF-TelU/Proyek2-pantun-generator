"""Tes cadangan model memakai berkas kecil tanpa GPU."""

import hashlib
import tarfile

import pytest

from pantun.train.backup_adapter import buat_arsip, _pastikan_penuh


def test_cadangan_dapat_disatukan_dan_memuat_sumber(tmp_path):
    src = tmp_path / "adapter"
    src.mkdir()
    (src / "weights.txt").write_text("bobot-contoh", encoding="utf-8")
    dest = tmp_path / "backup"
    m = buat_arsip({"adapter": src}, dest, 31)
    gabung = b"".join((dest / x["nama"]).read_bytes() for x in m["files"])
    assert hashlib.sha256(gabung).hexdigest() == m["shards"][0]["sha256"]
    assert all(x["byte"] <= 31 for x in m["files"])
    with tarfile.open(dest / "adapter-checkpoint.tar.gz") as tf:
        assert tf.extractfile("adapter/weights.txt").read() == b"bobot-contoh"
    with pytest.raises(FileExistsError):
        buat_arsip({"adapter": src}, dest, 31)


def test_checkpoint_smoke_ditolak_sebagai_cadangan_penuh(tmp_path):
    data = tmp_path / "train.jsonl"
    data.write_text("{}\n{}\n{}\n", encoding="utf-8")
    cfg = {"training": {"train_file": str(data), "per_device_batch_size": 1,
                        "gradient_accumulation_steps": 1, "epochs": 2}}
    with pytest.raises(ValueError, match="belum memenuhi training penuh"):
        _pastikan_penuh(cfg, {"global_step": 2})
    _pastikan_penuh(cfg, {"global_step": 6})
