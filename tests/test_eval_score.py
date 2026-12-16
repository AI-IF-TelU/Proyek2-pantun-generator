import pytest

from pantun.eval.score import buat_penilaian_manual, validasi_output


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
    assert all(row[-6:] == ["", "", "", "", "", ""] for row in rows)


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
