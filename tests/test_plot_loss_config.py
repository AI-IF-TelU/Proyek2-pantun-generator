"""Grafik eksperimen lain tidak boleh menimpa grafik hasil utama."""

import json

import yaml

from pantun.train import plot_loss


def test_konfigurasi_dan_output_terpisah(tmp_path, monkeypatch):
    default = tmp_path / "utama"
    default.mkdir()
    lama = default / "kurva_loss.png"
    lama.write_bytes(b"grafik-utama-jangan-ditimpa")
    monkeypatch.setattr(plot_loss, "FIGURES", default)
    log = tmp_path / "lain.json"
    log.write_text(json.dumps({"nama_eksperimen": "lain", "log_history": [
        {"step": 1, "loss": 3.0}, {"step": 2, "loss": 2.0},
    ]}), encoding="utf-8")
    cfg = tmp_path / "lain.yaml"
    cfg.write_text(yaml.safe_dump({"output": {"log_history": str(log)}}), encoding="utf-8")
    out = tmp_path / "baru" / "lain.png"
    plot_loss.main(["--config", str(cfg), "--output", str(out)])
    assert out.read_bytes().startswith(b"\x89PNG")
    assert lama.read_bytes() == b"grafik-utama-jangan-ditimpa"
