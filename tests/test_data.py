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
    "kata_ulang_kecuali": ["melanglang"],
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


# --- perbaikan ejaan & label tema (Minggu 2) ---------------------------------------

_IMBUHAN = {"awalan": ["ber", "be", "ter", "me", "men", "di", "ke"], "akhiran": ["i", "an", "kan"],
            "partikel": ["nya", "ku", "mu", "lah"]}


def test_kata_ulang_berimbuhan():
    ulang = lambda t: perbaiki_kata_ulang(t, 3, {"melanglang"}, _IMBUHAN)  # noqa: E731
    assert ulang("berlarilari lalu terbatukbatuk") == "berlari-lari lalu terbatuk-batuk"
    assert ulang("rajinrajinlah belajar") == "rajin-rajinlah belajar"
    assert ulang("berenangrenang ke tepian") == "berenang-renang ke tepian"
    assert ulang("citacitaku tinggi") == "cita-citaku tinggi"
    # dasar 3 huruf berimbuhan tidak diubah: terlalu banyak salah ubah
    assert ulang("pegangan dan tuntunan") == "pegangan dan tuntunan"
    assert ulang("melanglang buana") == "melanglang buana"
    # tanpa imbuhan perilakunya tetap sama seperti sebelumnya
    assert perbaiki_kata_ulang("berlarilari") == "berlarilari"


def test_singkatan_kata_depan_nama_diri():
    from pantun.data.clean import ganti_singkatan, kapitalkan_nama_diri, pisah_kata_depan

    assert ganti_singkatan("jgn lupa yg penting", {"jgn": "jangan", "yg": "yang"}) == "jangan lupa yang penting"
    assert ganti_singkatan("dengan senang", {"dgn": "dengan"}) == "dengan senang"
    assert pisah_kata_depan("kemana saja dimana-mana", ["kemana", "dimana"]) == "ke mana saja di mana-mana"
    assert pisah_kata_depan("keluar rumah", ["kemana"]) == "keluar rumah"
    assert kapitalkan_nama_diri("Semoga allah memberkahi,", ["allah"]) == "Semoga Allah memberkahi,"


def test_label_kata_kunci_dengan_imbuhan():
    kk = {"persahabatan": ["teman"], "cinta": ["rindu", "setia", "jatuh hati", "kasih"],
          "nasihat": ["rendah hati"]}
    lab = lambda t: label_kata_kunci(t, kk, "umum", _IMBUHAN, ["terima kasih"])  # noqa: E731
    assert lab("aku merindukanmu setiap malam") == "cinta"          # me-rindu-kan-mu
    assert lab("sapu kamar setiap hari") == "umum"                  # "setia" tidak cocok "setiap"
    assert lab("terima kasih atas bantuannya") == "umum"            # frasa diabaikan
    assert lab("jadilah orang yang rendah hati") == "nasihat"       # frasa
    assert lab("teman yang setia") == "persahabatan"                # seri -> tema yang ditulis lebih dulu


def test_akurasi_label():
    from pantun.data.audit import akurasi_label

    data = [{"id": "a", "tema": "cinta"}, {"id": "b", "tema": "umum"}, {"id": "c", "tema": "agama"}]
    lembar = [{"id": "a", "tema_seharusnya": "cinta"}, {"id": "b", "tema_seharusnya": "nasihat"},
              {"id": "c", "tema_seharusnya": ""}, {"id": "hilang", "tema_seharusnya": "cinta"}]
    hasil = akurasi_label(lembar, data)
    assert (hasil["dinilai"], hasil["benar"], hasil["persen"]) == (2, 1, 50.0)
    assert hasil["salah_label_mesin_ke_manual"] == {"umum -> nasihat": 1}


def test_seimbangkan_tema():
    from collections import Counter

    from pantun.data.build_jsonl import seimbangkan_tema

    def c(i, tema, mode="tema"):
        return {"messages": [], "meta": {"id": f"{tema}{i}", "tema": tema, "mode": mode}}

    contoh = ([c(i, "besar") for i in range(10)] + [c(i, "sedang") for i in range(5)]
              + [c(i, "kecil") for i in range(2)] + [c(i, "besar", "sampiran") for i in range(10)])
    hasil, lap = seimbangkan_tema(contoh, maks=6, minimum=5, maks_ulang=2, seed=42)

    tema = Counter(x["meta"]["tema"] for x in hasil if x["meta"]["mode"] == "tema")
    assert tema == {"besar": 6, "sedang": 5, "kecil": 4}          # kecil: min(5, 2*2) = 4
    assert lap["besar"] == {"sebelum": 10, "sesudah": 6}
    # tema besar diambil tanpa pengulangan; tema kecil diulang merata (tiap pantun 2x)
    assert len({x["meta"]["id"] for x in hasil if x["meta"]["tema"] == "besar" and x["meta"]["mode"] == "tema"}) == 6
    assert Counter(x["meta"]["id"] for x in hasil if x["meta"]["tema"] == "kecil") == {"kecil0": 2, "kecil1": 2}
    # mode sampiran tidak disentuh
    assert sum(x["meta"]["mode"] == "sampiran" for x in hasil) == 10
    # deterministik
    assert seimbangkan_tema(contoh, 6, 5, 2, 42)[0] == hasil


# --- analisis output gagal -----------------------------------------------------

_PANTUN_VALID = ["Anak raja bermain kuda,", "Mereka pergi membeli roti,",
                 "Banyaknya ilmu baik guna,", "Pula yang baik bagaikan hati."]


def test_output_unik_hanya_membuang_pantun_yang_sama_persis():
    from pantun.data.analisis_gagal import output_unik

    a = {"id": "t0", "mode": "tema", "pantun": _PANTUN_VALID}
    sama = {"id": "t1", "mode": "tema", "pantun": [b.lower().rstrip(",.") for b in _PANTUN_VALID]}
    beda_mode = {"id": "s0", "mode": "sampiran", "pantun": _PANTUN_VALID}
    assert [d["id"] for d in output_unik([a, sama, beda_mode])] == ["t0", "s0"]


def test_pola_gagal():
    from pantun.data.analisis_gagal import pola_gagal

    rima_salah = [*_PANTUN_VALID[:2], "Banyaknya ilmu baik sekali,", _PANTUN_VALID[3]]
    hasil = pola_gagal([{"pantun": p} for p in (_PANTUN_VALID, rima_salah, _PANTUN_VALID[:3])])
    assert hasil["jenis"] == {"valid": 1, "rima_saja": 1, "bukan_empat_baris": 1}
    assert hasil["pasangan_rima"] == {"vokal": {"cocok": 3, "total": 4}}   # output 3 baris tidak dihitung
    assert hasil["rima_meleset_di"] == {"baris_3": 1}


def test_skor_valid_per_kelompok():
    from pantun.data.analisis_gagal import skor_valid

    detail = [{"id": "a", "valid": True}, {"id": "b", "valid": False}, {"id": "c", "valid": True}]
    assert skor_valid(detail, {"a", "b"}) == {"valid": 1, "n": 2, "persen": 50.0}
    assert skor_valid(detail, set())["persen"] is None
