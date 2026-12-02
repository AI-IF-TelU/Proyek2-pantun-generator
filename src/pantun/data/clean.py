"""Langkah 2: parsing, pembersihan, filter aturan pantun, dan deduplikasi.

Input : data/raw/sampiran.txt   (format: <BOS> b1 <CLS> b2 <CONTENT> b3 <CLS> b4 <EOS>)
Output: data/interim/pantun_bersih.jsonl
        reports/metrics/laporan_pembersihan.json  (jumlah data di tiap tahap, untuk laporan)

Jalankan: python -m pantun.data.clean
"""

from __future__ import annotations

import re
from collections import Counter

from pantun.paths import load_config, resolve, write_json, write_jsonl
from pantun.rules import cek_pantun

_RE_SAMPIRAN = re.compile(r"<BOS>(.*?)<CLS>(.*?)<CONTENT>(.*?)<CLS>(.*?)<EOS>")
_TANDA_AKHIR = [",", ",", ",", "."]


def parse_baris_raw(baris: str) -> list[str] | None:
    m = _RE_SAMPIRAN.search(baris)
    if not m:
        return None
    return [re.sub(r"\s+", " ", x).strip().lower() for x in m.groups()]


def _alt(daftar: list[str]) -> str:
    # Yang panjang dicoba dulu, supaya "meng" tidak kalah oleh "me".
    return "|".join(re.escape(x) for x in sorted(daftar, key=len, reverse=True))


def perbaiki_kata_ulang(
    teks: str,
    min_dasar: int = 3,
    kecuali: set[str] | None = None,
    imbuhan: dict | None = None,
    min_dasar_imbuhan: int = 4,
) -> str:
    """'hatihati' -> 'hati-hati'. Kata dasar < min_dasar huruf tidak diubah (kuku, gigi).

    Jika `imbuhan` diberikan, kata ulang berimbuhan juga diperbaiki:
    'berlarilari' -> 'berlari-lari', 'rajinrajinlah' -> 'rajin-rajinlah'.
    Untuk kata berimbuhan, kata dasar minimal `min_dasar_imbuhan` huruf, karena dasar 3 huruf
    memberi banyak salah ubah ('pegangan' -> 'pegan-gan', 'tuntunan' -> 'tun-tunan').
    """
    kecuali = kecuali or set()

    def ganti(m: re.Match) -> str:
        if m.group(0) in kecuali:
            return m.group(0)
        return f"{m.group(1)}{m.group(2)}-{m.group(2)}{m.group(3)}"

    teks = re.sub(rf"\b()([a-z]{{{min_dasar},}})\2()\b", ganti, teks)
    if imbuhan:
        awal = f"(?:{_alt(imbuhan.get('awalan', []))})?"
        akhir = f"(?:{_alt(imbuhan.get('akhiran', []))})?(?:{_alt(imbuhan.get('partikel', []))})?"
        teks = re.sub(rf"\b({awal})([a-z]{{{min_dasar_imbuhan},}})\2({akhir})\b", ganti, teks)
    return teks


def ganti_singkatan(teks: str, peta: dict[str, str]) -> str:
    """'jgn lupa' -> 'jangan lupa'. Hanya kata utuh yang diganti."""
    for singkat, penuh in (peta or {}).items():
        teks = re.sub(rf"\b{re.escape(singkat)}\b", penuh, teks)
    return teks


def pisah_kata_depan(teks: str, daftar: list[str]) -> str:
    """'kemana' -> 'ke mana', 'disini' -> 'di sini'. Daftar berisi bentuk gabungan yang diawali di/ke."""
    for kata in daftar or []:
        teks = re.sub(rf"\b{re.escape(kata)}\b", f"{kata[:2]} {kata[2:]}", teks)
    return teks


def kapitalkan_nama_diri(baris: str, daftar: list[str]) -> str:
    """'ya allah' -> 'ya Allah'. Dijalankan sesudah format_tanda_baca."""
    for nama in daftar or []:
        baris = re.sub(rf"\b{re.escape(nama)}\b", nama.capitalize(), baris)
    return baris


def format_tanda_baca(baris: list[str]) -> list[str]:
    hasil = []
    for b, t in zip(baris, _TANDA_AKHIR):
        b = b.rstrip(" ,.;:!?")  # sebagian data mentah sudah bertanda baca
        hasil.append(b[:1].upper() + b[1:] + t)
    return hasil


def kunci(baris: list[str]) -> str:
    """Kunci pembanding duplikat: huruf saja, jadi "si bunga" = "sibunga" = "si-bunga"."""
    return re.sub(r"[^a-z]", "", "".join(baris).lower())


def main() -> None:
    cfg_all = load_config("data")
    cfg = cfg_all["pembersihan"]
    raw = resolve(cfg_all["sumber"]["file_raw"]).read_text(encoding="utf-8").splitlines()

    hitung: Counter = Counter(baris_raw=len(raw))
    alasan_buang: Counter = Counter()
    kecuali = set(cfg.get("kata_ulang_kecuali") or [])
    imbuhan = cfg_all.get("imbuhan") if cfg.get("kata_ulang_berimbuhan") else None
    lihat_penuh: set[str] = set()
    lihat_isi: set[str] = set()
    hasil = []

    for i, r in enumerate(raw):
        baris = parse_baris_raw(r)
        if baris is None or any(not b for b in baris):
            alasan_buang["gagal_parse"] += 1
            continue
        # Perbaikan ejaan dilakukan SEBELUM deduplikasi dan cek aturan, supaya suku kata
        # dihitung dari tulisan yang sudah benar.
        perbaikan = [
            ("baris_kata_ulang_diperbaiki", cfg["perbaiki_kata_ulang"],
             lambda b: perbaiki_kata_ulang(b, cfg["kata_ulang_min_dasar"], kecuali, imbuhan,
                                           cfg.get("kata_ulang_berimbuhan_min_dasar", 4))),
            ("baris_singkatan_diganti", bool(cfg.get("ganti_singkatan")),
             lambda b: ganti_singkatan(b, cfg["ganti_singkatan"])),
            ("baris_kata_depan_dipisah", bool(cfg.get("pisah_kata_depan")),
             lambda b: pisah_kata_depan(b, cfg["pisah_kata_depan"])),
        ]
        for nama, aktif, fungsi in perbaikan:
            if aktif:
                baru = [fungsi(b) for b in baris]
                hitung[nama] += sum(a != b for a, b in zip(baris, baru))
                baris = baru

        k_penuh, k_isi = kunci(baris), kunci(baris[2:])
        if k_penuh in lihat_penuh:
            alasan_buang["duplikat_persis"] += 1
            continue
        if cfg["hapus_duplikat_isi"] and k_isi in lihat_isi:
            alasan_buang["duplikat_isi"] += 1
            continue

        cek = cek_pantun(baris)
        if cfg["wajib_rima_abab"] and not cek.rima_abab:
            alasan_buang["rima_tidak_abab"] += 1
            continue
        if cfg["wajib_suku_kata"] and not cek.suku_kata_ok:
            alasan_buang["suku_kata_di_luar_8_12"] += 1
            continue

        lihat_penuh.add(k_penuh)
        lihat_isi.add(k_isi)
        if cfg["format_tanda_baca"]:
            baris = format_tanda_baca(baris)
        if cfg.get("kapital_nama_diri"):
            baru = [kapitalkan_nama_diri(b, cfg["kapital_nama_diri"]) for b in baris]
            hitung["baris_nama_diri_dikapitalkan"] += sum(a != b for a, b in zip(baris, baru))
            baris = baru
        hasil.append({"id": f"smp-{i:05d}", "baris": baris, "rima": cek.rima, "suku_kata": cek.suku_kata})

    hitung["lolos"] = len(hasil)
    write_jsonl(cfg["file_output"], hasil)
    laporan = {"jumlah": dict(hitung), "dibuang": dict(alasan_buang)}
    write_json(cfg["laporan"], laporan)
    print(f"[ok] {len(hasil)} dari {len(raw)} pantun lolos -> {cfg['file_output']}")
    for k, v in alasan_buang.most_common():
        print(f"     dibuang karena {k}: {v}")


if __name__ == "__main__":
    main()
