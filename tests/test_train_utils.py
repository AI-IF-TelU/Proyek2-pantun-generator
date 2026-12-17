"""Tes utilitas training yang tidak memerlukan GPU atau Unsloth."""

from __future__ import annotations

import json

import pytest

from pantun.train.plot_loss import _ambil_titik
from pantun.train.train_unsloth import _setelan_langkah
from pantun.train.export_gguf import _pastikan_training_selesai


def test_setelan_smoke_test_menjalankan_evaluasi_dan_simpan_dalam_batas_langkah():
    cfg = {"training": {"eval_steps": 50}}

    assert _setelan_langkah(cfg, 30) == (30, 30, "steps")


def test_setelan_training_penuh_mempertahankan_evaluasi_per_langkah():
    cfg = {"training": {"eval_steps": 50}}

    assert _setelan_langkah(cfg, -1) == (-1, 50, "epoch")


@pytest.mark.parametrize("langkah", [0, -2])
def test_setelan_menolak_batas_langkah_tidak_valid(langkah):
    cfg = {"training": {"eval_steps": 50}}

    with pytest.raises(ValueError, match="--maks-langkah"):
        _setelan_langkah(cfg, langkah)


def test_ekspor_menolak_jika_log_tidak_ada(tmp_path):
    with pytest.raises(FileNotFoundError, match="Log training tidak ditemukan"):
        _pastikan_training_selesai(tmp_path / "absen.json")


@pytest.mark.parametrize("status", ["berjalan", "gagal", None])
def test_ekspor_menolak_log_yang_belum_selesai(tmp_path, status):
    log = tmp_path / "log.json"
    log.write_text(json.dumps({"status": status}), encoding="utf-8")

    with pytest.raises(RuntimeError, match="belum berstatus selesai"):
        _pastikan_training_selesai(log)


def test_ekspor_menerima_log_selesai(tmp_path):
    log = tmp_path / "log.json"
    log.write_text(json.dumps({"status": "selesai"}), encoding="utf-8")

    assert _pastikan_training_selesai(log) == {"status": "selesai"}


def test_ambil_titik_loss_mengabaikan_nilai_tidak_numerik():
    hist = [
        {"step": 10, "loss": 1.25},
        {"step": 20, "loss": None},
        {"step": 30, "loss": "1.0"},
    ]

    assert _ambil_titik(hist, "loss") == [(10, 1.25)]


def test_plot_loss_memberi_pesan_jelas_jika_log_belum_ada(tmp_path, monkeypatch):
    from pantun.train import plot_loss

    monkeypatch.setattr(plot_loss, "load_config", lambda _: {"output": {"log_history": tmp_path / "absen.json"}})
    monkeypatch.setattr(plot_loss, "FIGURES", tmp_path / "figures")

    with pytest.raises(FileNotFoundError, match="Log training belum ditemukan"):
        plot_loss.main([])


def test_plot_loss_menghasilkan_png_dari_log(tmp_path, monkeypatch):
    from pantun.train import plot_loss

    log = tmp_path / "log.json"
    log.write_text(json.dumps({
        "nama_eksperimen": "uji",
        "log_history": [
            {"step": 10, "loss": 1.2},
            {"step": 10, "eval_loss": 1.1},
            {"step": 20, "loss": 0.9},
        ],
    }), encoding="utf-8")
    out = tmp_path / "figures"
    monkeypatch.setattr(plot_loss, "load_config", lambda _: {"output": {"log_history": log}})
    monkeypatch.setattr(plot_loss, "FIGURES", out)

    plot_loss.main([])

    assert (out / "kurva_loss.png").is_file()
