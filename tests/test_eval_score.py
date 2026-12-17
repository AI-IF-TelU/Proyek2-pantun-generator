import csv

import pytest

from pantun.eval.score import (
    buat_penilaian_manual, simpan_penilaian_manual, validasi_manifest, validasi_output,
)
from pantun.eval.validation import validasi_prompt_sumber


def _row(prompt, tag="base"):
    return {
        **prompt,
        "tag": tag,
        "model": "llama3.2:3b",
        "output": "baris pantun",
        "latensi_detik": 1.2,
    }


def test_validasi_output_menerima_semua_prompt_dalam_urutan_sama():
    prompts = [
        {"id": "uji-1", "mode": "tema", "tema": "cinta"},
        {"id": "uji-2", "mode": "sampiran", "sampiran": ["a", "b"]},
    ]
    validasi_output([_row(p) for p in prompts], prompts, "base", "llama3.2:3b")


def test_validasi_output_menolak_model_yang_tidak_sesuai_config():
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    with pytest.raises(ValueError, match="configs/eval.yaml"):
        validasi_output([_row(prompt)], [prompt], "base", "model-lain")


def test_lembar_manual_membuat_empat_slot_kosong_dengan_pasangan_id():
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    base = [{"id": "uji-1", "mode": "tema", "pantun": ["base"]}]
    ft = [{"id": "uji-1", "mode": "tema", "pantun": ["ft"]}]
    rows = buat_penilaian_manual([prompt], base, ft)
    assert len(rows) == 4
    assert all(len(row) == 11 for row in rows)
    assert {row[0] for row in rows} == {"uji-1"}
    assert [row[9] for row in rows] == ["Taura", "Fajri", "Haikal", "Alif"]
    assert all(row[5:9] == ["", "", "", ""] and row[10] == "" for row in rows)


def test_lembar_manual_mempertahankan_skor_yang_sudah_diisi(tmp_path):
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    base = [{"id": "uji-1", "mode": "tema", "pantun": ["base"]}]
    ft = [{"id": "uji-1", "mode": "tema", "pantun": ["ft"]}]
    path = tmp_path / "penilaian_manual.csv"
    simpan_penilaian_manual(path, [prompt], base, ft)
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    rows[0]["skor_tema_base(1-5)"] = "4"
    rows[0]["catatan"] = "sesuai"
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    simpan_penilaian_manual(path, [prompt], base, ft)
    with path.open(newline="", encoding="utf-8-sig") as f:
        after = list(csv.DictReader(f))
    assert len(after) == 4
    assert after[0]["skor_tema_base(1-5)"] == "4"
    assert after[0]["catatan"] == "sesuai"


def test_lembar_manual_menolak_output_berubah_setelah_dinilai(tmp_path):
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    base = [{"id": "uji-1", "mode": "tema", "pantun": ["base lama"]}]
    ft = [{"id": "uji-1", "mode": "tema", "pantun": ["ft"]}]
    path = tmp_path / "penilaian_manual.csv"
    simpan_penilaian_manual(path, [prompt], base, ft)
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    rows[0]["skor_tema_base(1-5)"] = "4"
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    changed = [{"id": "uji-1", "mode": "tema", "pantun": ["base baru"]}]
    with pytest.raises(ValueError, match="Output untuk uji-1 berubah"):
        simpan_penilaian_manual(path, [prompt], changed, ft)
    with path.open(newline="", encoding="utf-8-sig") as f:
        preserved = list(csv.DictReader(f))
    assert len(preserved) == 4
    assert preserved[0]["skor_tema_base(1-5)"] == "4"


@pytest.mark.parametrize("latensi", [-0.1, float("nan"), float("inf"), True])
def test_validasi_output_menolak_latensi_tidak_valid(latensi):
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    row = _row(prompt)
    row["latensi_detik"] = latensi
    with pytest.raises(ValueError, match="latensi tidak valid"):
        validasi_output([row], [prompt], "base")


def test_validasi_output_menolak_config_generasi_berbeda():
    prompt = {"id": "uji-1", "mode": "tema", "tema": "cinta"}
    row = _row(prompt)
    row["generasi"] = {"temperature": 0.1}
    with pytest.raises(ValueError, match="konfigurasi generasi"):
        validasi_output([row], [prompt], "base", generasi_diharapkan={"temperature": 0.8})


def test_validasi_prompt_memastikan_komposisi_resmi_dan_sampiran():
    prompts = [
        {"id": "uji-tema", "mode": "tema", "tema": "cinta"},
        {"id": "uji-smp", "mode": "sampiran", "sampiran": ["baris satu", "baris dua"]},
    ]
    cfg = {"prompt_resmi": {"jumlah": 2, "per_mode": {"tema": 1, "sampiran": 1}}}
    validasi_prompt_sumber(prompts, cfg)
    prompts[1]["sampiran"] = ["hanya satu"]
    with pytest.raises(ValueError, match="dua baris"):
        validasi_prompt_sumber(prompts, cfg)


def test_manifest_menolak_checksum_output_yang_berbeda(tmp_path):
    import hashlib
    import json

    output = tmp_path / "output_base.jsonl"
    prompt = tmp_path / "prompts.jsonl"
    output.write_text("data", encoding="utf-8")
    prompt.write_text("prompt", encoding="utf-8")
    manifest = tmp_path / "manifest_base.json"
    manifest.write_text(json.dumps({
        "tag": "base", "model": "llama3.2:3b", "generasi": {}, "jumlah_prompt": 1,
        "file_output": output.name, "sha256_output": "salah",
        "sha256_prompt": hashlib.sha256(prompt.read_bytes()).hexdigest(),
        "dibuat_utc": "2026-12-17T00:00:00+00:00", "ollama": "0.1",
        "python": "3.10", "platform": "Windows",
    }), encoding="utf-8")
    with pytest.raises(ValueError, match="sha256_output"):
        validasi_manifest(manifest, output, prompt, [{}], "base", "llama3.2:3b", {})


@pytest.mark.parametrize("ubah", ["hilang", "duplikat", "urutan"])
def test_validasi_output_menolak_id_tidak_lengkap_atau_tidak_selaras(ubah):
    prompts = [
        {"id": "uji-1", "mode": "tema", "tema": "cinta"},
        {"id": "uji-2", "mode": "tema", "tema": "jenaka"},
    ]
    rows = [_row(p) for p in prompts]
    if ubah == "hilang":
        rows = rows[:1]
    elif ubah == "duplikat":
        rows[1]["id"] = rows[0]["id"]
    else:
        rows.reverse()
    with pytest.raises(ValueError):
        validasi_output(rows, prompts, "base")
