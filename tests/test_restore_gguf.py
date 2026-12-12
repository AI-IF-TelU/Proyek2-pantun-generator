"""Verifikasi penyatuan tanpa model besar atau jaringan."""

import hashlib

import pytest

from pantun.deploy.restore_gguf import satukan


def _manifest(tmp_path):
    payload = [b"GGUF", b"data-contoh"]
    files = []
    for i, b in enumerate(payload, 1):
        nama = f"contoh.gguf.part{i:02d}"
        (tmp_path / nama).write_bytes(b)
        files.append({"nama": nama, "byte": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    gabung = b"".join(payload)
    return {"files": files, "shards": [{"nama": "contoh.gguf", "jumlah_bagian": len(payload),
            "byte": len(gabung), "sha256": hashlib.sha256(gabung).hexdigest()}]}


def test_satukan_dan_tolak_penimpaan(tmp_path):
    manifest = _manifest(tmp_path)
    output = tmp_path / "hasil"
    hasil = satukan(manifest, tmp_path, output)
    assert hasil[0].read_bytes() == b"GGUFdata-contoh"
    with pytest.raises(FileExistsError):
        satukan(manifest, tmp_path, output)


def test_potongan_rusak_tidak_menjadi_gguf(tmp_path):
    manifest = _manifest(tmp_path)
    (tmp_path / manifest["files"][0]["nama"]).write_bytes(b"rusak")
    output = tmp_path / "hasil"
    with pytest.raises(ValueError, match="potongan tidak cocok"):
        satukan(manifest, tmp_path, output)
    assert list(output.iterdir()) == []
