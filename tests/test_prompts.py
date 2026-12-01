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
