from pantun.rules import cek_pantun, rima, suku_kata

BENAR = """Jalan-jalan ke kota Blitar,
Jangan lupa membeli roti,
Hari ini kita belajar,
Agar pintar di kemudian hari."""

SALAH = """Pergi ke pasar membeli sayur,
Sayurnya segar warnanya hijau,
Belajar giat setiap hari,
Supaya kelak menjadi pintar."""


def test_pantun_benar_valid():
    h = cek_pantun(BENAR)
    assert h.empat_baris and h.rima_abab and h.suku_kata_ok and h.valid
    assert h.rima == ["ar", "i", "ar", "i"]


def test_pantun_rima_salah():
    h = cek_pantun(SALAH)
    assert h.empat_baris and not h.rima_abab and not h.valid


def test_tiga_baris_tidak_valid():
    assert not cek_pantun("satu\ndua\ntiga").valid


def test_rima_ian_dan_an_dianggap_sama():
    assert rima("yang mengikatku hingga kematian") == rima("apa yang paling asyik dilakukan") == "an"


def test_tanda_baca_diabaikan():
    assert rima("membeli roti,") == rima("membeli roti") == "i"


def test_suku_kata_diftong_dan_vokal_rangkap():
    assert suku_kata("pantai") == 2       # pan-tai
    assert suku_kata("kematian") == 4     # ke-ma-ti-an
    assert suku_kata("Hari ini kita belajar") == 9
