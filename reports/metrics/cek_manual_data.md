# Cek Manual Data Sesudah Pembersihan (Minggu 1)

**Pemeriksa:** Anggota 1 · **Tanggal:** 2026-12-02 · **Data:** `data/interim/pantun_bertema.jsonl` (5.089 pantun, hasil pipeline baseline)

Cara membuat ulang:

```bash
python -m pantun.data.audit           # angka otomatis + lembar sampel (tidak menimpa catatan manual)
```

- Sampel: 50 pantun acak, `seed = 42` (`configs/data.yaml` → `audit`)
- Lembar lengkap per pantun: [`reports/eval/cek_manual_data.csv`](../eval/cek_manual_data.csv)
  (kolom `masalah_manual` dan `tema_seharusnya` diisi tangan)
- Angka otomatis seluruh dataset: [`audit_data.json`](audit_data.json)

## Ringkasan

| Hasil | Jumlah |
|---|---|
| Pantun tanpa masalah ejaan/struktur | 19 / 50 |
| Pantun yang struktur atau rimanya meragukan | 5 / 50 |
| Label tema benar (cek manual) | **28 / 50 (56%)** |
| Label `umum` yang sebenarnya punya tema jelas | 12 / 19 |

Masalah yang paling banyak ditemukan adalah **ejaan dan gaya tulisan**. Rima dan jumlah suku kata hampir
semuanya benar, karena sudah disaring oleh `rules.py`. Masalah yang paling berdampak bagi model adalah **label tema**.

## 1. Masalah ejaan (dihitung otomatis di seluruh 5.089 pantun)

| Masalah | Pantun | % | Contoh terbanyak | Rencana |
|---|---|---|---|---|
| Nama diri huruf kecil | 419 | 8,2 | tuhan, allah, selasa, jakarta, jawa | Kapitalkan daftar nama diri di `clean.py` |
| Kata ulang tanpa tanda hubung | 304 | 6,0 | berenangrenang, berakitrakit, bersamasama, rajinrajinlah | Perluas `perbaiki_kata_ulang` ke kata berimbuhan |
| Kata gaul | 224 | 4,4 | udah, aja, ketemu, banget, nggak | **Biarkan**: pantun jenaka/modern memang memakainya |
| Kata depan tergabung | 134 | 2,6 | kemana, disini, disana, diatas | Pisahkan (`ke mana`, `di sini`) di `clean.py` |
| Singkatan | 29 | 0,6 | yg, jgn, lgsg, skrg | Ganti ke bentuk penuh atau buang pantunnya |

Akibat yang perlu diperhatikan:
- Data mentah semuanya huruf kecil, jadi model akan meniru nama diri berhuruf kecil ("ya allah").
- Singkatan seperti `jgn` dihitung 0 suku kata oleh `rules.py`, sehingga jumlah suku kata baris itu
  terhitung lebih sedikit dari seharusnya.
- Ada kata ulang yang tidak terdeteksi otomatis, yaitu kata ulang berubah bunyi
  ("Tolongmenolonglah" di sampel #7). Bentuk ini perlu ditangani terpisah.

Masalah ejaan lain di sampel yang tidak bisa dideteksi otomatis (perlu kamus):
- `Di suruh` → `Disuruh`
- `Bolehkan` → `Bolehkah`
- `Siapapun` → `Siapa pun`
- `tauladan` → `teladan`
- `Macam` → `Masam` (kemungkinan typo sumber)

Jumlahnya kecil (±1 per 10 pantun), jadi tidak sebanding dengan usaha untuk memperbaikinya.

## 2. Rima dan struktur (yang lolos `rules.py` padahal kurang baik)

Di sampel tidak ditemukan rima yang benar-benar salah. Yang ditemukan adalah kasus yang lolos aturan
tetapi kualitasnya rendah:

- **Rima longgar:** hanya vokal akhirnya yang sama, misalnya `pancaroba/binasa` (#15) dan
  `mama/busana/sepeda/masa` (#49). Ini akibat cara `rules.rima()` bekerja: untuk kata berakhiran vokal,
  yang dibandingkan hanya vokal terakhir. Dalam pantun tradisional hal ini masih diterima. Ini keterbatasan
  yang perlu disebut di laporan, bukan bug.
- **Rima identik:** kata yang sama diulang di baris 2 dan 4, misalnya `mulut/mulut` (#37).
- **Bukan pantun:** keempat baris berisi isi dan tidak ada sampiran (#9). Ada juga baris 1 yang sudah
  bermakna, sehingga sampiran dan isi bercampur (#47). Aturan berbasis ejaan tidak bisa mendeteksi ini.
- **Pantun teka-teki** (#6, #34, #37): ini jenis pantun yang sah, tetapi tidak ada label tema untuknya.

## 3. Label tema (bahan perbaikan Minggu 2)

Ada 22 label salah dari 50. Polanya:

| Penyebab | Contoh | Kasus di sampel |
|---|---|---|
| Tidak ada kata kunci, jatuh ke `umum` | nasihat hidup sehat, pantun jenaka | 12 |
| `hati` memicu cinta | "rendah hati", "bersihkan hati" | 4 |
| Pencocokan awalan: `setia` cocok dengan **setiap** | "sapu kamar setiap hari" → persahabatan | 1 (41 di seluruh data) |
| Kata kunci tersebar di tema lain | "ingat senyummu" → nasihat; "pacaran … dosa/pahala" → cinta | 3 |
| Lainnya | teka-teki "teman", pantun jenaka "pintar" | 2 |

Usulan perbaikan:
1. Cocokkan kata utuh atau daftar imbuhan, bukan awalan bebas.
2. Hapus kata kunci yang terlalu umum (`hati`, `ingat`, `pergi`, `tinggal`) atau ganti dengan frasa
   (`jatuh hati`, `sakit hati`).
3. Tambah kata kunci untuk nasihat dan jenaka.
4. Jika setelah itu label `umum` masih di atas ±20%, pakai `--metode llm`.

## Sesudah perbaikan (Minggu 2, 2026-12-02)

Rincian keputusan ada di `docs/03_DECISIONS.md`.

| Masalah | Sebelum | Sesudah |
|---|---|---|
| Kata ulang tanpa tanda hubung | 304 pantun | 10 (sisa berawalan "ku-"/gaul, mis. "kutunggutunggu") |
| Nama diri huruf kecil | 419 | 0 (untuk daftar `kapital_nama_diri`) |
| Kata depan tergabung | 134 | 0 |
| Singkatan | 29 | 1 ("dr", sengaja tidak diganti karena ambigu) |
| Kata gaul | 224 | 224 (sengaja dibiarkan) |
| Akurasi label, lembar uji buta `cek_label_tema.csv` | 50% | **66%** |
| Akurasi label, lembar penyetelan (tabel di atas) | 56% | 82% (dipakai menyetel, jadi bias) |
| Porsi `umum` | 35% | 25% |

Pedoman pelabelan manual yang dipakai untuk kedua lembar:
- Label ditentukan dari makna **isi** (baris 3–4).
- Pantun teka-teki, pembuka/penutup acara, dan ucapan terima kasih masuk `umum`.
- Pantun yang menyebut Tuhan, ibadah, atau pahala masuk `agama`, meskipun bernada nasihat.
- Kasus ambigu diberi catatan di kolom `catatan`.

## Keputusan

- **Kata gaul dibiarkan.** Kata gaul adalah bagian dari gaya pantun modern di dataset, dan membuangnya
  akan menghapus ±4% data.
- **Perbaikan ejaan** (nama diri, kata ulang berimbuhan, kata depan, singkatan) dan **perbaikan label**
  dikerjakan di Minggu 2 sebelum data final dibuat. Setiap perubahan aturan dicatat di `docs/03_DECISIONS.md`.
