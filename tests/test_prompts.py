import pytest

from pantun.prompts import SYSTEM_PROMPT, build_messages, parse_output


def test_build_messages_tema():
    m = build_messages("tema", tema="persahabatan")
    assert m[0] == {"role": "system", "content": SYSTEM_PROMPT}
    assert "persahabatan" in m[1]["content"] and len(m) == 2


def test_build_messages_sampiran_butuh_dua_baris():
    with pytest.raises(ValueError):
        build_messages("sampiran", sampiran=["cuma satu"])


def test_parse_output_bersih():
    baris, patuh = parse_output("A,\nB,\nC,\nD.", "tema")
    assert baris == ["A,", "B,", "C,", "D."] and patuh


def test_parse_output_buang_basa_basi():
    teks = "Berikut pantunnya:\n\n1. Pergi ke pasar,\n2. Beli roti,\n3. Rajin belajar,\n4. Jadi pintar.\n"
    baris, patuh = parse_output(teks, "tema")
    assert baris == ["Pergi ke pasar,", "Beli roti,", "Rajin belajar,", "Jadi pintar."]
    assert not patuh


@pytest.mark.parametrize('awalan', ['', 'Sampiran:\n'])
def test_sampiran_diulang_di_depan_isi_tidak_diambil_sebagai_isi(awalan):
    sampiran = ['Gemuruh tubuh bukan kepalang,', 'Diasah lembing berkilat-kilat,']
    isi = ['Bunyi pedih mengguncang jiwa,', 'Mata memandang sang pemenang.']
    teks = awalan + '\n'.join(sampiran) + '\nIsi:\n' + '\n'.join(isi)
    baris, patuh = parse_output(teks, 'sampiran', sampiran=sampiran)
    assert baris == isi
    assert not patuh


def test_hanya_salinan_sampiran_bukan_jawaban_dua_baris():
    sampiran = ['Gemuruh tubuh bukan kepalang,', 'Diasah lembing berkilat-kilat,']
    teks = '1. GEMURUH TUBUH BUKAN KEPALANG.\n2. Diasah lembing berkilat kilat!'
    assert parse_output(teks, 'sampiran', sampiran=sampiran) == ([], False)


def test_isi_asli_tetap_patuh_dan_satu_baris_sama_tidak_dihapus():
    sampiran = ['Pergi ke pasar,', 'Membeli gula.']
    isi = ['Pergi ke pasar,', 'Mari belajar bersama.']
    assert parse_output('\n'.join(isi), 'sampiran', sampiran=sampiran) == (isi, True)
