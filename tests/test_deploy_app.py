"""Tes Modelfile dan logika demo Gradio tanpa Ollama (panggilan chat di-mock)."""

import pytest
import requests

from pantun.app import gradio_app as app
from pantun.deploy.make_modelfile import TEMPLATES, isi_modelfile, pilih_gguf, sumber_from
from pantun.paths import load_config
from pantun.prompts import SYSTEM_PROMPT

PANTUN = "Pergi ke pasar membeli roti,\nJangan lupa membeli gula,\nRajin belajar sepenuh hati,\nAgar pintar di kemudian kala."


def test_pilih_gguf_shard_pertama(tmp_path):
    a = tmp_path / "model-f16-00001-of-00002.gguf"
    b = tmp_path / "model-f16-00002-of-00002.gguf"
    a.write_bytes(b"x")
    b.write_bytes(b"x")
    assert pilih_gguf([b, a]) == a


def test_pilih_gguf_shard_kurang(tmp_path):
    a = tmp_path / "model-f16-00001-of-00002.gguf"
    a.write_bytes(b"x")
    with pytest.raises(SystemExit, match="00002-of-00002"):
        pilih_gguf([a])


def test_sumber_from_split_jadi_folder(tmp_path):
    a = tmp_path / "model-f16-00001-of-00002.gguf"
    (tmp_path / "model-f16-00002-of-00002.gguf").write_bytes(b"x")
    a.write_bytes(b"x")
    assert sumber_from(a) == tmp_path
    tunggal = tmp_path / "lain.gguf"
    assert sumber_from(tunggal) == tunggal


def test_sumber_from_tolak_gguf_asing(tmp_path):
    a = tmp_path / "model-f16-00001-of-00002.gguf"
    for p in (a, tmp_path / "model-f16-00002-of-00002.gguf", tmp_path / "lain.gguf"):
        p.write_bytes(b"x")
    with pytest.raises(SystemExit, match="lain.gguf"):
        sumber_from(a)


def test_pilih_gguf_kosong():
    with pytest.raises(SystemExit):
        pilih_gguf([])


def test_isi_modelfile_dari_config_bersama():
    cfg = load_config("eval")["modelfile"]
    teks = isi_modelfile("../models/gguf/x/model.gguf", cfg)
    assert teks.startswith("FROM ../models/gguf/x/model.gguf\n")
    assert f'SYSTEM """{SYSTEM_PROMPT}"""' in teks
    assert TEMPLATES[cfg["template"]]["template"] in teks
    for k, v in cfg["parameter"].items():
        assert f"PARAMETER {k} {v}" in teks


def test_opsi_generasi_sama_dengan_eval():
    g = load_config("eval")["generasi"]
    o = app.opsi_generasi()
    assert (o["temperature"], o["top_p"], o["num_predict"], o["seed"]) == (
        g["temperature"], g["top_p"], g["num_predict"], g["seed"])
    assert app.opsi_generasi(0.3)["temperature"] == 0.3


def test_jalankan_tema_valid(monkeypatch):
    panggilan = {}

    def palsu(model, messages, **kw):
        panggilan.update(model=model, messages=messages, kw=kw)
        return PANTUN

    monkeypatch.setattr(app, "chat", palsu)
    hasil = app.jalankan("m", "tema", "persahabatan", "", "")
    assert panggilan["messages"][0]["content"] == SYSTEM_PROMPT
    assert "persahabatan" in panggilan["messages"][1]["content"]
    assert "✅ 4 baris" in hasil and "detik" in hasil and "Output mentah" in hasil


def test_jalankan_sampiran_gabung_isi(monkeypatch):
    monkeypatch.setattr(app, "chat", lambda *a, **k: "Rajin belajar sepenuh hati,\nAgar pintar di kemudian kala.")
    hasil = app.jalankan("m", "sampiran", "", "Pergi ke pasar membeli roti,", "Jangan lupa membeli gula,")
    assert "*Pergi ke pasar membeli roti,*" in hasil and "✅ 4 baris" in hasil


def test_jalankan_sampiran_diulang_diberi_peringatan(monkeypatch):
    # Kasus nyata model dasar (skenario demo uji-smp-003): sampiran ditulis ulang di depan isi.
    s1, s2 = "Gemuruh tubuh bukan kepalang,", "Diasah lembing berkilat-kilat,"
    out = f"Sampiran:\n{s1}\n{s2}\n\nIsi:\nBunyi pedih mengguncang jiwa,\nMata memandang sang pemenang."
    monkeypatch.setattr(app, "chat", lambda *a, **k: out)
    hasil = app.jalankan("m", "sampiran", "", s1, s2)
    assert "mengulang sampiran" in hasil
    assert "🟢 **Pantun valid**" not in hasil
    assert app.periksa(out, "sampiran", [s1, s2])[0][2:] == [
        "Bunyi pedih mengguncang jiwa,", "Mata memandang sang pemenang."]


def test_jalankan_sampiran_kosong_tidak_memanggil(monkeypatch):
    monkeypatch.setattr(app, "chat", lambda *a, **k: pytest.fail("tidak boleh memanggil Ollama"))
    assert "kedua baris sampiran" in app.jalankan("m", "sampiran", "", "satu", " ")
    assert "Pilih model" in app.jalankan("", "tema", "", "", "")


def test_jalankan_basa_basi_ditandai(monkeypatch):
    monkeypatch.setattr(app, "chat", lambda *a, **k: "Berikut pantunnya:\n" + PANTUN)
    assert "⚠️ format bersih" in app.jalankan("m", "tema", "", "", "")


def test_pesan_error():
    assert "ollama serve" in app.pesan_error(requests.ConnectionError(), "m")
    assert "detik" in app.pesan_error(requests.Timeout(), "m")
    resp = requests.Response()
    resp.status_code = 404
    ft = load_config("eval")["models"]["ft"]
    assert "ollama create" in app.pesan_error(requests.HTTPError(response=resp), ft)
    assert "ollama pull" in app.pesan_error(requests.HTTPError(response=resp), "llama3.2:3b")


def test_jalankan_error_ollama(monkeypatch):
    def gagal(*a, **k):
        raise requests.ConnectionError()

    monkeypatch.setattr(app, "chat", gagal)
    assert app.jalankan("m", "tema", "", "", "").startswith("❌")


def test_contoh_input_dari_prompt_uji():
    tema, smp = app.contoh_input()
    assert tema and all(len(t) == 1 and t[0] for t in tema)
    assert smp and all(len(s) == 2 for s in smp)


def test_bangkitkan_tampilkan_status_memuat_bergantian(monkeypatch):
    dipanggil = []

    def palsu(model, *a, **k):
        dipanggil.append(model)
        return PANTUN

    monkeypatch.setattr(app, "chat", palsu)
    langkah = list(app.bangkitkan("tema", "", "", "", None, "base", "ft"))
    assert len(langkah) == 3
    assert "Sedang memuat model `base`" in langkah[0][0] and "Menunggu giliran" in langkah[0][1]
    assert "Sedang memuat model `ft`" in langkah[1][1] and "Pantun valid" in langkah[1][0]
    assert "Pantun valid" in langkah[2][1]
    assert dipanggil == ["base", "ft"]  # bergantian, kiri dulu


def test_kandidat_skenario_lewati_tanpa_tumpang_tindih():
    from pantun.deploy.skenario_demo import kandidat

    prompts = [{"id": f"t{i}", "mode": "tema", "tema": f"tema{i % 4}"} for i in range(8)]
    prompts += [{"id": f"s{i}", "mode": "sampiran", "sampiran": ["a", "b"]} for i in range(6)]
    awal = kandidat(prompts, 2, 3)
    lanjut = kandidat(prompts, 2, 3, lewati_tema=2, lewati_sampiran=3)
    assert [p["id"] for p in awal] == ["t0", "t1", "s0", "s1", "s2"]
    assert [p["id"] for p in lanjut] == ["t2", "t3", "s3", "s4", "s5"]  # tema unik, tanpa duplikat


def test_payload_lmstudio_memakai_parameter_generasi_bersama():
    from pantun.deploy.uji_lmstudio import ID_DEFAULT, payload_openai
    from pantun.paths import read_jsonl

    opsi = app.opsi_generasi()
    p = payload_openai("m", [{"role": "user", "content": "x"}], opsi)
    g = load_config("eval")["generasi"]
    assert (p["temperature"], p["top_p"], p["max_tokens"], p["seed"]) == (
        g["temperature"], g["top_p"], g["num_predict"], g["seed"])
    ada = {r["id"] for r in read_jsonl(load_config("eval")["file_prompt"])}
    assert set(ID_DEFAULT) <= ada
