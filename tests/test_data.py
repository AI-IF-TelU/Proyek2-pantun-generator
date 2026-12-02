from pantun.data.build_jsonl import contoh_dari_pantun, split_data
from pantun.data.clean import format_tanda_baca, kunci, parse_baris_raw, perbaiki_kata_ulang
from pantun.data.label_tema import label_kata_kunci


def test_parse_format_sampiran():
    raw = "<BOS> lebah sembunyi didalam sarang <CLS>  jangan dekatdekat berbahaya <CONTENT> a <CLS> b <EOS>"
    assert parse_baris_raw(raw) == ["lebah sembunyi didalam sarang", "jangan dekatdekat berbahaya", "a", "b"]
    assert parse_baris_raw("baris rusak") is None


def test_kata_ulang_diperbaiki_tanpa_merusak_kata_pendek():
    assert perbaiki_kata_ulang("jangan dekatdekat") == "jangan dekat-dekat"
    assert perbaiki_kata_ulang("kamu hatihati di jalan") == "kamu hati-hati di jalan"
    assert perbaiki_kata_ulang("potong kuku dan sikat gigi") == "potong kuku dan sikat gigi"


def test_format_tanda_baca():
    assert format_tanda_baca(["a b", "c d", "e f", "g h"]) == ["A b,", "C d,", "E f,", "G h."]
    # tanda baca bawaan data mentah tidak boleh jadi ganda
    assert format_tanda_baca(["a b.", "c d,", "e f", "g h!"]) == ["A b,", "C d,", "E f,", "G h."]


def test_kunci_duplikat_mengabaikan_spasi_dan_tanda_baca():
    assert kunci(["adakah sibunga merasa nyaman"]) == kunci(["Adakah si bunga merasa nyaman,"])
    assert kunci(["belajar lah sungguh sungguh"]) == kunci(["belajarlah sungguh-sungguh."])
    assert kunci(["janganlah dililitlilit juga"]) == kunci(["janganlah dililit lilit juga"])
    # kata yang memang berbeda tetap dianggap berbeda
    assert kunci(["adat dunia memang begitu"]) != kunci(["ada dunia memang begitu"])


def test_label_kata_kunci():
    kk = {"cinta": ["rindu", "sayang"], "pendidikan": ["belajar"]}
    assert label_kata_kunci("aku rindu padamu sayang", kk, "umum") == "cinta"
    assert label_kata_kunci("rajin belajar setiap hari", kk, "umum") == "pendidikan"
    assert label_kata_kunci("makan nasi pakai sambal", kk, "umum") == "umum"


def _dummy(n):
    return [{"id": f"p{i}", "baris": [f"b{i}1", f"b{i}2", f"b{i}3", f"b{i}4"], "tema": "cinta"} for i in range(n)]


def test_split_tanpa_kebocoran():
    s = split_data(_dummy(100), {"train": 0.8, "val": 0.1, "test": 0.1}, seed=1)
    ids = [set(r["id"] for r in s[k]) for k in ("train", "val", "test")]
    assert sum(map(len, ids)) == 100
    assert not (ids[0] & ids[1]) and not (ids[0] & ids[2]) and not (ids[1] & ids[2])


def test_contoh_per_mode():
    c = contoh_dari_pantun(_dummy(1)[0], ["tema", "sampiran"])
    assert [x["meta"]["mode"] for x in c] == ["tema", "sampiran"]
    assert c[0]["messages"][-1]["content"].count("\n") == 3   # 4 baris
    assert c[1]["messages"][-1]["content"].count("\n") == 1   # 2 baris isi
    assert all(x["messages"][0]["role"] == "system" for x in c)


# --- audit kualitas data -------------------------------------------------------

_CFG_AUDIT = {
    "kata_ulang_min_dasar": 4,
    "bukan_kata_ulang": ["melanglang"],
    "kata_gaul": ["nggak", "pake"],
    "singkatan": ["jgn"],
    "kata_depan_digabung": ["disini", "kemana"],
    "nama_diri": ["allah", "jumat"],
}


def test_cari_kata_ulang_berimbuhan():
    from pantun.data.audit import cari_kata_ulang

    assert cari_kata_ulang("berlarilari lalu terbatukbatuk") == ["berlarilari", "terbatukbatuk"]
    assert cari_kata_ulang("rajinrajinlah belajar") == ["rajinrajinlah"]
    # sudah bertanda hubung, kata dasar pendek, atau dikecualikan -> tidak dihitung
    assert cari_kata_ulang("berlari-lari ke pipi") == []
    assert cari_kata_ulang("melanglang buana", kecuali={"melanglang"}) == []


def test_temuan_otomatis():
    from pantun.data.audit import temuan_otomatis

    baris = ["Hari jumat pake baju,", "Pergi kemana saja,", "Jgn lupa berdoa,", "Allah maha esa allah."]
    hasil = temuan_otomatis(baris, _CFG_AUDIT)
    assert hasil["kata_gaul"] == ["pake"]
    assert hasil["kata_depan_digabung"] == ["kemana"]
    assert hasil["singkatan"] == ["jgn"]
    # "Allah" di awal baris sudah kapital -> hanya yang huruf kecil yang dihitung
    assert hasil["nama_diri_huruf_kecil"] == ["jumat", "allah"]
    assert "kata_ulang_tanpa_hubung" not in hasil


def test_ringkas_dan_sampel_tetap():
    from pantun.data.audit import ambil_sampel, ringkas

    data = [{"id": f"p{i}", "baris": ["a nggak", "b", "c", "d"] if i % 2 else ["a", "b", "c", "d"]}
            for i in range(10)]
    lap = ringkas(data, _CFG_AUDIT)
    assert lap["masalah"]["kata_gaul"] == {"pantun": 5, "persen": 50.0, "contoh_terbanyak": {"nggak": 5}}
    # seed sama -> sampel sama (supaya cek manual bisa direplikasi)
    assert ambil_sampel(data, 3, 42) == ambil_sampel(data, 3, 42)
    assert len(ambil_sampel(data, 99, 42)) == 10
