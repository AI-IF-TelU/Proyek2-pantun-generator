"""Kontrak path agar notebook dari subfolder tetap membaca data repo."""

from pantun.paths import ROOT, load_config, resolve


def test_root_memuat_konfigurasi_dan_data_repo(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    assert (ROOT / "pyproject.toml").is_file()
    cfg = load_config("train")
    assert resolve(cfg["training"]["train_file"]).is_file()
    assert resolve(cfg["training"]["val_file"]).is_file()
