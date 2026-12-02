"""Audit kualitas data sesudah pembersihan. Tidak mengubah data apa pun.

Keluaran:
  reports/metrics/audit_data.json   jumlah pantun yang masih punya masalah ejaan/gaya, per jenis masalah
  reports/eval/cek_manual_data.csv  sampel acak (n & seed dari configs/data.yaml) untuk dibaca manusia;
                                    kolom `masalah_manual` dan `tema_seharusnya` diisi tangan

Lembar CSV tidak ditimpa jika sudah ada (supaya catatan manual tidak hilang). Pakai --timpa untuk membuat ulang.

Jalankan: python -m pantun.data.audit
"""

from __future__ import annotations

import argparse
import csv
import random
import re
from collections import Counter

from pantun.paths import load_config, read_jsonl, resolve, write_json

_RE_KATA = re.compile(r"[a-z]+")


def cari_kata_ulang(teks: str, min_dasar: int = 4, kecuali: set[str] | None = None) -> list[str]:
    """Kata ulang yang masih tertulis tanpa tanda hubung, termasuk yang berimbuhan.

    >>> cari_kata_ulang("berlarilari di tepi pantai")
    ['berlarilari']
    """
    kecuali = kecuali or set()
    pola = re.compile(rf"([a-z]{{{min_dasar},}})\1")
    return [k for k in _RE_KATA.findall(teks.lower()) if k not in kecuali and pola.search(k)]


def temuan_otomatis(baris: list[str], cfg: dict) -> dict[str, list[str]]:
    """Kelompokkan masalah yang bisa dideteksi otomatis pada satu pantun.

    Hasilnya {jenis_masalah: [kata yang memicu]}; jenis tanpa temuan tidak dimasukkan.
    """
    teks = " ".join(baris)
    kata = _RE_KATA.findall(teks.lower())
    hasil = {
        "kata_ulang_tanpa_hubung": cari_kata_ulang(
            teks, cfg["kata_ulang_min_dasar"], set(cfg.get("kata_ulang_kecuali") or [])
        ),
        "kata_gaul": [k for k in kata if k in set(cfg["kata_gaul"])],
        "singkatan": [k for k in kata if k in set(cfg["singkatan"])],
        "kata_depan_digabung": [k for k in kata if k in set(cfg["kata_depan_digabung"])],
    }
    # Nama diri: hanya dihitung bila tertulis huruf kecil (kata pertama baris sudah dikapitalkan clean.py).
    nama = set(cfg["nama_diri"])
    hasil["nama_diri_huruf_kecil"] = [k for b in baris for k in re.findall(r"[A-Za-z]+", b) if k in nama]
    return {jenis: daftar for jenis, daftar in hasil.items() if daftar}


def ringkas(data: list[dict], cfg: dict, n_contoh: int = 10) -> dict:
    """Hitung berapa pantun yang terkena tiap jenis masalah, plus kata pemicu terbanyak."""
    pantun_kena: Counter = Counter()
    contoh: dict[str, Counter] = {}
    for r in data:
        for jenis, daftar in temuan_otomatis(r["baris"], cfg).items():
            pantun_kena[jenis] += 1
            contoh.setdefault(jenis, Counter()).update(daftar)
    n = len(data)
    return {
        "jumlah_pantun": n,
        "masalah": {
            jenis: {
                "pantun": jml,
                "persen": round(100 * jml / n, 1) if n else 0.0,
                "contoh_terbanyak": dict(contoh[jenis].most_common(n_contoh)),
            }
            for jenis, jml in pantun_kena.most_common()
        },
    }


def ambil_sampel(data: list[dict], n: int, seed: int) -> list[dict]:
    return random.Random(seed).sample(data, min(n, len(data)))


def tulis_lembar(path, sampel: list[dict], cfg: dict) -> None:
    # utf-8-sig supaya huruf tetap benar saat dibuka di Excel.
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["no", "id", "tema_label", "baris_1", "baris_2", "baris_3", "baris_4",
                    "rima", "suku_kata", "temuan_otomatis", "masalah_manual", "tema_seharusnya"])
        for i, r in enumerate(sampel, 1):
            temuan = "; ".join(f"{j}: {', '.join(d)}" for j, d in temuan_otomatis(r["baris"], cfg).items())
            w.writerow([i, r["id"], r.get("tema", ""), *r["baris"], "/".join(r["rima"]),
                        "/".join(map(str, r["suku_kata"])), temuan, "", ""])


def tulis_lembar_uji_label(path, sampel: list[dict]) -> None:
    """Lembar label buta: hanya teks pantun, label mesin sengaja TIDAK ditampilkan."""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["no", "id", "baris_1", "baris_2", "baris_3", "baris_4", "tema_seharusnya", "catatan"])
        for i, r in enumerate(sampel, 1):
            w.writerow([i, r["id"], *r["baris"], "", ""])


def akurasi_label(lembar: list[dict], data: list[dict]) -> dict:
    """Bandingkan `tema_seharusnya` (manual) dengan label di data, dicocokkan lewat id.

    Baris lembar yang belum diisi atau id-nya sudah tidak ada di data dilewati.
    """
    tema_data = {r["id"]: r.get("tema") for r in data}
    pasangan = [(tema_data[b["id"]], b["tema_seharusnya"].strip()) for b in lembar
                if b.get("tema_seharusnya", "").strip() and b["id"] in tema_data]
    benar = sum(a == b for a, b in pasangan)
    salah = Counter(f"{a} -> {b}" for a, b in pasangan if a != b)
    return {
        "dinilai": len(pasangan),
        "benar": benar,
        "persen": round(100 * benar / len(pasangan), 1) if pasangan else None,
        "salah_label_mesin_ke_manual": dict(salah.most_common()),
    }


def _baca_csv(path) -> list[dict]:
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit kualitas data pantun sesudah pembersihan.")
    ap.add_argument("--timpa", action="store_true", help="buat ulang lembar cek manual walau sudah ada")
    args = ap.parse_args()

    cfg_all = load_config("data")
    bersih = cfg_all["pembersihan"]
    # Daftar ejaan diambil dari `pembersihan`, supaya audit mengukur sisa masalah yang memang ingin diperbaiki.
    cfg = {
        **cfg_all["audit"],
        "kata_ulang_kecuali": bersih.get("kata_ulang_kecuali") or [],
        "singkatan": list(bersih.get("ganti_singkatan") or {}) + (cfg_all["audit"].get("singkatan_tambahan") or []),
        "kata_depan_digabung": bersih.get("pisah_kata_depan") or [],
        "nama_diri": bersih.get("kapital_nama_diri") or [],
    }
    data = read_jsonl(cfg_all["label_tema"]["file_output"])

    # 1. Lembar yang belum ada dibuat dulu (tidak menimpa catatan manual kecuali --timpa).
    path = resolve(cfg["file_sampel"])
    if path.exists() and not args.timpa:
        print(f"[lewati] {path.name} sudah ada. Pakai --timpa untuk membuat ulang.")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        tulis_lembar(path, ambil_sampel(data, cfg["n_sampel"], cfg["seed"]), cfg)
        print(f"[ok] lembar cek manual ({cfg['n_sampel']} pantun) -> {path}")

    uji = cfg["uji_label"]
    path_uji = resolve(uji["file"])
    if path_uji.exists() and not args.timpa:
        print(f"[lewati] {path_uji.name} sudah ada. Pakai --timpa untuk membuat ulang.")
    else:
        path_uji.parent.mkdir(parents=True, exist_ok=True)
        tulis_lembar_uji_label(path_uji, ambil_sampel(data, uji["n_sampel"], uji["seed"]))
        print(f"[ok] lembar uji label ({uji['n_sampel']} pantun, label disembunyikan) -> {path_uji}")

    # 2. Laporan: masalah ejaan + akurasi label terhadap lembar yang sudah diisi.
    laporan = ringkas(data, cfg)
    laporan["akurasi_label"] = {
        p.name: akurasi_label(_baca_csv(p), data) for p in (path, path_uji) if p.exists()
    }
    write_json(cfg["file_laporan"], laporan)
    print(f"[ok] laporan audit -> {cfg['file_laporan']}")
    for jenis, info in laporan["masalah"].items():
        print(f"  {jenis:<26} {info['pantun']:>5} pantun ({info['persen']}%)")
    for nama, ak in laporan["akurasi_label"].items():
        if ak["dinilai"]:
            print(f"  akurasi label vs {nama:<22} {ak['benar']}/{ak['dinilai']} ({ak['persen']}%)")


if __name__ == "__main__":
    main()
