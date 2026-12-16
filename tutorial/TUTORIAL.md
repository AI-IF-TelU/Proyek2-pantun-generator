# Tutorial: Membuat Generator Pantun dengan Fine-Tuning Local LLM

> Dari dataset mentah sampai model pantun yang jalan di laptop sendiri.

**Kelompok:** Kelompok 2 · **Anggota:** Taura Muhammad Sanubari (103012330280), Muhammad Fajri (103012300062), Muchammad Izza Haikal Rochman (103012300092), Muhammad Alif Italiano Syaiza (103012400321)
**Repo:** [AI-IF-TelU/Proyek2-pantun-generator](https://github.com/AI-IF-TelU/Proyek2-pantun-generator) · **Video demo:** belum tersedia; lihat bukti screenshot UI pada [PR deployment #62](https://github.com/AI-IF-TelU/Proyek2-pantun-generator/pull/62).

<!--
PANDUAN MENULIS (hapus komentar ini sebelum dikumpulkan)
- Gaya: santai tapi ringkas. Pembaca adalah mahasiswa lain yang ingin mengulang proyek ini.
- Setiap langkah: perintah yang bisa disalin → output yang diharapkan → screenshot.
- Simpan gambar di tutorial/images/ dengan nama berawalan nomor bab: 3_kurva_loss.png
- Tandai bagian yang belum selesai dengan TODO agar mudah dicari (grep TODO).
- Pemilik tiap bab tertulis di judulnya; Anggota 4 menyunting keseluruhan.
-->

## Daftar Isi
0. [Hasil Akhir](#0-hasil-akhir)
1. [Pendahuluan & Arsitektur](#1-pendahuluan--arsitektur)
2. [Persiapan Dataset](#2-persiapan-dataset)
3. [Fine-Tuning dengan QLoRA](#3-fine-tuning-dengan-qlora)
4. [Deployment Lokal dengan Ollama](#4-deployment-lokal-dengan-ollama)
5. [Demo: Sebelum vs Sesudah](#5-demo-sebelum-vs-sesudah)
6. [Evaluasi](#6-evaluasi)
7. [Troubleshooting](#7-troubleshooting)
8. [Pembagian Peran](#8-pembagian-peran)
9. [Referensi](#9-referensi)

---

## 0. Hasil Akhir

Proyek ini menghasilkan generator pantun Indonesia lokal dengan dua masukan: tema untuk membuat satu pantun, atau dua baris sampiran untuk dilanjutkan dengan dua baris isi. Target bentuknya empat baris, rima a-b-a-b, dan 8–12 suku kata per baris. Model dasar dan model hasil QLoRA didemokan berdampingan melalui Gradio.

![Contoh UI model dasar dan fine-tuned pada prompt tema](https://raw.githubusercontent.com/AI-IF-TelU/Proyek2-pantun-generator/deploy/ollama-gradio-demo/reports/figures/demo_tema_jenaka.png)

Cuplikan di atas berasal dari bukti UI pada branch deployment Haikal. Itu contoh demo, bukan hasil 100 prompt. Tabel evaluasi terkontrol dan penilaian manual belum tersedia; hasil otomatis harus diisi setelah Bab 6 dijalankan sampai selesai.

## 1. Pendahuluan & Arsitektur
*Pemilik: Anggota 4*

Pantun umumnya terdiri dari empat baris. Dua baris pertama menjadi sampiran, dua baris terakhir menyampaikan isi, dan pola bunyi yang dituju adalah a-b-a-b. Proyek ini juga memeriksa 8–12 suku kata per baris sebagai aturan praktis. Pengecek repo menghitung rima dari ejaan dan suku kata secara perkiraan, sehingga penilaian otomatis tidak menggantikan pembacaan manusia.

Model bahasa umum dilatih untuk melanjutkan teks yang masuk akal, bukan untuk memenuhi semua batas bentuk sekaligus. Ia dapat memberi pengantar, membuat jumlah baris yang salah, atau kehilangan rima ketika mengejar tema. Fine-tuning mengajarkan pola dari contoh pantun yang telah disiapkan. LoRA menambahkan parameter kecil yang dilatih di atas bobot model dasar; QLoRA memuat bobot dasar dalam kuantisasi 4-bit selama training agar pemakaian VRAM lebih rendah. Ekspor kandidat proyek ke Ollama menggunakan GGUF F16.

```mermaid
flowchart LR
    A[Dataset Sampiran] --> B[Pembersihan dan label tema]
    B --> C[Train / val / test dan prompt uji]
    C --> D[QLoRA pada Llama 3.2 3B]
    D --> E[Adapter dan ekspor GGUF F16]
    E --> F[Ollama: pantun-llama32]
    G[llama3.2:3b] --> H[Gradio: sebelum vs sesudah]
    F --> H
    C --> I[generate.py: 100 prompt tetap]
    G --> I
    F --> I
    I --> J[score.py dan penilaian manusia]
```

Prompt inferensi, demo, dan training dibangun dari `src/pantun/prompts.py`. Aturan bentuk yang dipakai pembersihan, UI, dan evaluasi terpusat di `src/pantun/rules.py`. Parameter dan path disimpan di YAML agar pengulangan tidak bergantung pada angka tersebar di kode. Detail alur ada di [arsitektur](../docs/01_ARCHITECTURE.md).

Untuk pipeline data dan QA CPU, siapkan Git dan Python 3.10 atau lebih baru. Evaluasi/inferensi memerlukan Ollama dan kedua model tersedia. Fine-tuning memerlukan Linux/WSL2 (atau Colab alternatif), GPU NVIDIA, driver CUDA yang sesuai, dan paket training pada [panduan VS Code](../docs/06_VSCODE.md). Laptop tanpa GPU tetap dapat menyiapkan data, menjalankan tes, membaca hasil, dan membuat grafik. Langkah instalasi yang dapat disalin ada di Bab 2 dan Bab 3; deployment lokal ada di Bab 4.

## 2. Persiapan Dataset
*Pemilik: Anggota 1 (Taura Muhammad Sanubari)*

Bab ini mengubah 7.880 pantun mentah menjadi **5.092 pantun bersih berlabel tema**. Hasil akhirnya adalah
**9.188 contoh** (train/val/test) dalam format chat JSONL dan **100 prompt uji** untuk evaluasi. Semua langkah berjalan di
laptop tanpa GPU, dengan total waktu sekitar 20 detik.

Semua angka di bab ini bisa dibuat ulang. Kami sudah menguji kelima perintah di bawah pada clone repo yang bersih
dengan data yang diunduh ulang, dan semua file hasilnya identik dengan yang ada di repo.

```
data/raw/sampiran.txt                    7.880 baris, tidak pernah diedit
   │  clean.py       perbaiki ejaan → buang duplikat → filter rima & suku kata → tanda baca
   ▼
data/interim/pantun_bersih.jsonl         5.092 pantun
   │  label_tema.py  kata kunci + imbuhan pada baris isi
   ▼
data/interim/pantun_bertema.jsonl        5.092 pantun + tema
   │  build_jsonl.py split per pantun 80/10/10 → 2 contoh chat per pantun → seimbangkan tema (train)
   ▼
data/processed/{train,val,test}.jsonl    7.150 / 1.018 / 1.020 contoh  ← input training (Bab 3)
data/eval/prompts_uji.jsonl              100 prompt                    ← input evaluasi (Bab 6)
   │  analyze.py, audit.py
   ▼
reports/figures/*.png, reports/metrics/*.json
```

Semua aturan dan angka (daftar kata kunci, rasio split, seed) ada di `configs/data.yaml`, bukan di kode.
Kalau ingin mengubah perilaku pipeline, ubah file itu lalu jalankan ulang perintahnya.

### 2.1 Instalasi lingkungan lokal

Yang dibutuhkan: Python 3.10 atau lebih baru, dan Git. GPU tidak diperlukan.

```bash
git clone <url-repo>
cd pantun-generator
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux       : source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python -m pytest -q
```

Output yang diharapkan di baris terakhir:

```
37 passed
```

Jumlah tes dapat bertambah seiring pengembangan. Pada verifikasi 12 Desember 2026, hasilnya `37 passed`.

`pip install -e .` memasang folder `src/pantun` sebagai paket. Dengan begitu perintah seperti
`python -m pantun.data.clean` bisa dijalankan dari root repo. Tes (`pytest`) tidak butuh GPU maupun internet,
jadi harus lolos di laptop mana pun.

> **Error yang kami temui:** `No module named pytest` padahal sudah `pip install`. Penyebabnya, laptop punya
> beberapa versi Python dan perintah `python` mengarah ke Python di luar venv. Solusinya, aktifkan venv dulu,
> atau panggil langsung `.venv\Scripts\python.exe -m pytest -q`. Di PowerShell, jika `Activate.ps1` ditolak,
> jalankan sekali `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

### 2.2 Mengunduh dataset Sampiran

Kami memakai dataset **Sampiran** (Siallagan & Alfina, 2023). Isinya sekitar 7,8 ribu pantun Indonesia yang
dikumpulkan dari berbagai sumber online, dan baris sampiran sudah dipisahkan dari baris isi. Kami memilihnya
karena dataset ini adalah kumpulan pantun Indonesia terbuka terbesar yang lisensinya jelas. Dataset pantun Melayu
sengaja tidak dipakai supaya kosakatanya tidak tercampur (lihat `docs/03_DECISIONS.md`).

**Lisensi: AGPL-3.0.** Data turunan kami (`data/processed/`) mengikuti lisensi yang sama, dan sumbernya
wajib disitasi (lihat Bab 9 dan `data/README.md`).

```bash
python -m pantun.data.download
```

```
Mengunduh https://raw.githubusercontent.com/ir-nlp-csui/sampiran/main/sampiran.txt ...
[ok] 7880 baris disimpan ke ...\data\raw\sampiran.txt (lisensi AGPL-3.0)
```

Satu baris = satu pantun. `<CLS>` memisahkan baris, dan `<CONTENT>` memisahkan sampiran dari isi:

```
<BOS> di bawah pohon yang mati <CLS>  mereka asyik membaca buku <CONTENT> akan datang waktunya nanti <CLS>  kau akan menyesal tlah pergi dariku <EOS>
```

Ciri data mentah yang perlu ditangani:
- semua huruf kecil
- tanpa tanda baca
- kata ulang tanpa tanda hubung ("berakitrakit")
- singkatan ("jgn", "yg")
- banyak pantun duplikat

File `data/raw/sampiran.txt` **tidak pernah diedit**. Semua perbaikan dilakukan oleh `clean.py`, supaya siapa pun
yang mengunduh ulang mendapat hasil yang sama.

### 2.3 Pembersihan

```bash
python -m pantun.data.clean
```

```
[ok] 5092 dari 7880 pantun lolos -> data/interim/pantun_bersih.jsonl
     dibuang karena duplikat_persis: 1591
     dibuang karena suku_kata_di_luar_8_12: 626
     dibuang karena duplikat_isi: 338
     dibuang karena rima_tidak_abab: 232
     dibuang karena gagal_parse: 1
```

`clean.py` menjalankan langkah-langkah berikut **berurutan** pada setiap pantun:

| # | Langkah | Contoh | Alasan |
|---|---|---|---|
| 1 | Parsing 4 baris | `<BOS> … <EOS>` → 4 string | Baris yang formatnya rusak dibuang |
| 2 | Kata ulang diberi tanda hubung | "berlarilari" → "berlari-lari" | Model meniru ejaan data latih |
| 3 | Singkatan ditulis penuh | "jgn" → "jangan" | Singkatan tidak baku, dan "jgn" terhitung 0 suku kata |
| 4 | Kata depan dipisah | "kemana" → "ke mana" | Ejaan baku |
| 5 | Buang duplikat persis | — | Lihat penjelasan di bawah |
| 6 | Buang duplikat isi | isi sama, sampiran beda | Isi populer dipakai ulang dengan sampiran lain |
| 7 | Wajib rima a-b-a-b | — | Model belajar dari contoh, jadi semua contoh harus berima benar |
| 8 | Wajib 8–12 suku kata per baris | — | Aturan pantun |
| 9 | Tanda baca + kapital awal baris | "akan datang" → "Akan datang," | Format keluaran yang rapi |
| 10 | Kapital nama diri | "allah" → "Allah" | Data mentah huruf kecil semua |

Urutan ini penting. Ejaan diperbaiki **sebelum** cek suku kata, supaya "jgn" (0 suku kata menurut pengecek)
dihitung sebagai "jangan" (3 suku kata). Langkah 7 dan 8 memakai `src/pantun/rules.py`, pengecek yang sama
dengan yang dipakai saat evaluasi (Bab 6). Jadi definisi "pantun yang benar" konsisten dari data sampai penilaian.

**Jumlah data di setiap tahap** (dari `reports/metrics/laporan_pembersihan.json`):

| Tahap | Jumlah pantun | % dari mentah |
|---|---|---|
| Data mentah | 7.880 | 100% |
| Dibuang: duplikat persis | −1.591 | 20,2% |
| Dibuang: duplikat isi | −338 | 4,3% |
| Dibuang: suku kata di luar 8–12 | −626 | 7,9% |
| Dibuang: rima bukan a-b-a-b | −232 | 2,9% |
| Dibuang: gagal parsing | −1 | 0,0% |
| **Lolos** | **5.092** | **64,6%** |

Baris yang diperbaiki ejaannya: kata ulang 1.570, kata depan 299, nama diri 434, singkatan 58.

**Kenapa deduplikasi penting?** Seperlima data adalah duplikat persis, karena pantun yang sama beredar di banyak
situs. Kalau tidak dibuang, ada dua masalah:
1. Model akan menghafal pantun yang sering muncul.
2. Pantun yang sama bisa masuk ke data latih sekaligus data uji, sehingga hasil evaluasi terlihat lebih bagus
   dari kenyataan.

Duplikat dibandingkan dari **hurufnya saja**, karena data mentah sering hanya beda spasi ("sibunga" dan
"si bunga"). Tanpa aturan ini, 22 kelompok pantun identik sempat lolos ke split yang berbeda.

**Contoh sebelum → sesudah** (data asli):

```
mentah : berakitrakit ke hulu / berenangrenang ke tepian / katanya mau sendiri dulu / eh besoknya malah jadian
bersih : Berakit-rakit ke hulu, / Berenang-renang ke tepian, / Katanya mau sendiri dulu, / Eh besoknya malah jadian.

mentah : … / jgn malumalu panggil sayang / kita kan udah resmi jadian
bersih : … / Jangan malu-malu panggil sayang, / Kita kan udah resmi jadian.

mentah : … / jangan tanya tahun baruan kemana / namanya jomblo ya di rumah aja
bersih : … / Jangan tanya tahun baruan ke mana, / Namanya jomblo ya di rumah aja.

mentah : … / hidup mati di tangan tuhan / kepada allah kita bermohon
bersih : … / Hidup mati di tangan Tuhan, / Kepada Allah kita bermohon.
```

**Pelajaran: periksa hasilnya, jangan hanya hitung jumlahnya.** Perbaikan kata ulang awalnya mengubah
"cincin" → "cin-cin" dan "pegangan" → "pegan-gan". Kesalahan ini baru ketahuan setelah kami mendaftar semua
kata yang diubah dan membacanya satu per satu. Solusinya:
- Kata ulang berimbuhan hanya diperbaiki jika kata dasarnya minimal 4 huruf.
- Kata yang hanya terlihat seperti kata ulang dimasukkan ke `kata_ulang_kecuali` di `configs/data.yaml`.

**Audit sesudah pembersihan.** Perintah berikut menghitung masalah ejaan yang masih tersisa, lalu menyiapkan
lembar sampel untuk dibaca manusia:

```bash
python -m pantun.data.audit
```

Hasil audit seluruh data, sebelum dan sesudah perbaikan ejaan:

| Masalah (seluruh data) | Sebelum | Sesudah |
|---|---|---|
| Kata ulang tanpa tanda hubung | 304 pantun | 10 |
| Nama diri huruf kecil | 419 | 0 |
| Kata depan tergabung ("kemana") | 134 | 0 |
| Singkatan ("yg", "jgn") | 29 | 1 |
| Kata gaul ("udah", "aja", "nggak") | 224 | 224 (sengaja dibiarkan) |

Kata gaul **tidak** dihapus. Kata gaul adalah bagian dari gaya pantun jenaka dan modern di dataset, dan
membuangnya berarti kehilangan sekitar 4% data. Dari 50 pantun yang dibaca, rima dan jumlah suku kata hampir
selalu benar. Masalah terbesar yang ditemukan adalah label tema (lihat 2.4). Rincian per pantun ada di
`reports/eval/cek_manual_data.csv`, dan ringkasannya di `reports/metrics/cek_manual_data.md`.

### 2.4 Pelabelan tema

Mode `tema` butuh pasangan *tema → pantun*, sedangkan dataset Sampiran tidak punya label tema. Jadi kami
melabelinya sendiri dengan 9 tema:

- cinta
- nasihat
- agama
- pendidikan
- persahabatan
- jenaka
- ramadan_lebaran
- perpisahan
- umum (jika tidak ada tema yang cocok)

```bash
python -m pantun.data.label_tema
```

```
[ok] 5092 pantun dilabel (kata_kunci) -> data/interim/pantun_bertema.jsonl
     umum              1307  (25.7%)
     cinta              898  (17.6%)
     nasihat            882  (17.3%)
     pendidikan         857  (16.8%)
     agama              600  (11.8%)
     persahabatan       265  (5.2%)
     jenaka             149  (2.9%)
     ramadan_lebaran    102  (2.0%)
     perpisahan          32  (0.6%)
```

**Metode: kata kunci pada baris isi.** Hanya baris 3–4 yang dicocokkan, karena sampiran biasanya hanya
menggambarkan alam ("Burung pelatuk di atas dahan") dan tidak berhubungan dengan tema. Tema dengan kata kunci
terbanyak yang menang. Jika skor seri, yang menang tema yang ditulis lebih dulu di config, sehingga tema
spesifik (ramadan_lebaran, agama) didahulukan daripada tema luas (cinta, nasihat).

Kata kunci dicocokkan sebagai **kata dasar + imbuhan** (daftar `imbuhan` di config), bukan awalan bebas:

| Teks di baris isi | Kata kunci | Cocok? | Keterangan |
|---|---|---|---|
| "aku merindukanmu" | `rindu` (cinta) | ✅ | me- + rindu + -kan + -mu |
| "sapu kamar setiap hari" | `setia` (cinta) | ❌ | "-p" bukan imbuhan. Versi lama salah melabeli 41 pantun seperti ini sebagai persahabatan |
| "jadilah orang yang rendah hati" | `rendah hati` (nasihat) | ✅ | frasa dicocokkan utuh |
| "terima kasih atas bantuannya" | `kasih` (cinta) | ❌ | `terima kasih` ada di `abaikan_frasa` |

**Akurasi.** Label otomatis harus dicek manual. Kami memakai dua lembar berisi masing-masing 50 pantun acak:
- `cek_manual_data.csv` (seed 42) dipakai untuk **menyetel** daftar kata kunci, jadi akurasinya pasti
  terlalu optimistis.
- `cek_label_tema.csv` (seed 2026) adalah **lembar uji**. Pantunnya dilabel manual **tanpa melihat label mesin**
  (kolom label sengaja disembunyikan), dan tidak dipakai untuk menyetel.

| Versi labeler | Akurasi lembar uji | Porsi `umum` |
|---|---|---|
| v1: awalan bebas, ±10 kata kunci per tema | 25/50 (**50%**) | 35% |
| v2: kata dasar + imbuhan, kata kunci diperluas | 33/50 (66%) | 25% |
| v3: kata kunci perpisahan dipersempit (lihat 2.5) | 34/50 (**68%**) | 26% |

Akurasi dihitung otomatis oleh `python -m pantun.data.audit` (lihat `akurasi_label` di
`reports/metrics/audit_data.json`).

Pedoman pelabelan manual yang kami pakai:
- Tema ditentukan dari makna isi.
- Pantun teka-teki, pembuka/penutup acara, dan ucapan terima kasih masuk `umum`.
- Pantun yang menyebut Tuhan atau ibadah masuk `agama`, meskipun bernada nasihat.

**Sisa kesalahan butuh pemahaman makna**, sesuatu yang tidak bisa dilakukan kata kunci:

```
"Aduhai manisnya kamu punya wajah, / Bolehkan abang mengenal dirimu."     mesin: umum    seharusnya: cinta
"Kalau mencintaimu itu dosa, / Mending aku balikan ama mantan."          mesin: cinta   seharusnya: jenaka
"Malam minggu pergi nonton, / Nonton film ditemani kamu."               mesin: persahabatan (di- + teman + -i)
```

Alternatifnya adalah melabeli dengan LLM: `python -m pantun.data.label_tema --metode llm`. Cara ini butuh
Ollama dengan model `qwen2.5:7b`, dan hasilnya di-cache. Kami belum memakainya, karena melabeli 5.092 pantun di
laptop tanpa GPU makan berjam-jam. Jika kamu punya GPU, coba jalankan lalu ukur dengan lembar uji yang sama
(`python -m pantun.data.audit`), supaya perbandingannya adil.

**Apa dampaknya ke model?** Sekitar sepertiga label tema meleset. Akibatnya, prompt "bertema X" kadang
dipasangkan dengan pantun bertema lain, sehingga kepatuhan tema model akan terbatas. Bentuk pantunnya (4 baris,
rima, suku kata) tidak terpengaruh, karena semua data sudah lolos filter di 2.3. Kepatuhan tema diukur di
penilaian manual Bab 6.

### 2.5 Format JSONL chat dan split train/val/test

```bash
python -m pantun.data.build_jsonl
```

```
     train mode tema  umum              1026 ->   500
     train mode tema  cinta              725 ->   500
     train mode tema  nasihat            711 ->   500
     train mode tema  pendidikan         686 ->   500
     train mode tema  agama              486 ->   486
     train mode tema  persahabatan       213 ->   213
     train mode tema  jenaka             119 ->   150
     train mode tema  ramadan_lebaran     81 ->   150
     train mode tema  perpisahan          26 ->    78
[ok] train:  4073 pantun ->  7150 contoh {'tema': 3077, 'sampiran': 4073}
[ok] val  :   509 pantun ->  1018 contoh {'tema': 509, 'sampiran': 509}
[ok] test :   510 pantun ->  1020 contoh {'tema': 510, 'sampiran': 510}
[ok] 100 prompt uji -> data/eval/prompts_uji.jsonl
```

Langkahnya ada tiga:
1. Pantun di-split **per pantun** dengan rasio 80/10/10 dan `seed: 42`.
2. Setiap pantun dijadikan **dua contoh**: satu untuk mode `tema`, satu untuk mode `sampiran`.
3. Contoh mode `tema` di **train** diseimbangkan (penjelasan di bawah).

**Kenapa split per pantun, bukan per contoh?** Kalau contoh diacak langsung, satu pantun bisa masuk train sebagai
contoh mode `tema` dan masuk test sebagai contoh mode `sampiran`. Artinya model sudah pernah melihat jawaban
soal ujiannya.

**Penyeimbangan tema.** Sebelum diseimbangkan, contoh `umum` di train 39 kali lebih banyak daripada
`perpisahan` (1.026 vs 26). Model yang dilatih dengan data seperti ini cenderung mengabaikan tema kecil.
Pengaturannya ada di `configs/data.yaml` → `dataset.seimbang_tema`:

| Pengaturan | Nilai | Efek |
|---|---|---|
| `maks_per_tema` | 500 | Tema besar diambil acak 500 contoh, tanpa pengulangan |
| `min_per_tema` | 150 | Tema kecil diulang sampai 150 contoh |
| `maks_pengulangan` | 3 | Tetapi satu pantun paling banyak muncul 3 kali, supaya tidak dihafal model |

![Penyeimbangan tema](../reports/figures/seimbang_tema.png)

Selisih tema terbesar dan terkecil turun dari 39 kali menjadi sekitar 6 kali. Perpisahan hanya mencapai 78
contoh karena dibatasi `maks_pengulangan`. Ada tiga hal yang perlu dicatat:
- Penyeimbangan **hanya** untuk contoh mode `tema` di train. Contoh mode `sampiran` tetap memakai **semua**
  4.073 pantun train, jadi tidak ada pantun yang hilang dari bahan belajar bentuk pantun.
- Val, test, dan prompt uji tidak diseimbangkan, supaya evaluasi tetap mencerminkan data asli.
- **Periksa label sebelum menggandakan.** Saat kami membaca 20 pantun acak berlabel perpisahan, hanya sekitar 8
  yang benar. Contoh yang salah: "terpisah jarak" (cinta jarak jauh), "dikenang", "anak rantau". Kalau langsung
  digandakan, kesalahannya ikut berlipat tiga. Kata kunci perpisahan kami persempit dulu (`berpisah`,
  `selamat jalan`, …), sehingga labelnya benar sekitar 17/20. Konsekuensinya, jumlahnya turun dari 92 ke 32 pantun.

Satu baris `train.jsonl` (mode tema), dirapikan supaya mudah dibaca:

```json
{
  "messages": [
    {"role": "system",    "content": "Kamu adalah penyair pantun Indonesia. Pantun terdiri dari 4 baris dengan rima a-b-a-b dan 8-12 suku kata per baris. Baris 1-2 adalah sampiran, baris 3-4 adalah isi. Jawab hanya dengan baris pantun, tanpa judul, nomor, atau penjelasan."},
    {"role": "user",      "content": "Buatkan satu pantun bertema ramadan lebaran."},
    {"role": "assistant", "content": "Di halaman ada pohon jambu,\nDi taman depan ada melati,\nSelamat lebaran buat kamu,\nOrang yang selalu di dalam hati."}
  ],
  "meta": {"id": "smp-06552", "tema": "ramadan_lebaran", "mode": "tema"}
}
```

| Field | Isi | Catatan |
|---|---|---|
| `messages[0]` system | aturan pantun | Diambil dari `src/pantun/prompts.py`. Teks yang **sama persis** dipakai saat training, evaluasi, demo, dan di Modelfile Ollama. Kalau berbeda, kualitas model turun. |
| `messages[1]` user | permintaan | Mode tema: "Buatkan satu pantun bertema …" (tema `umum` menjadi "Buatkan satu pantun."). Mode sampiran: instruksi + 2 baris sampiran. |
| `messages[2]` assistant | jawaban target | Mode tema: 4 baris. Mode sampiran: 2 baris isi. Baris dipisah `\n`. |
| `meta.id` | `smp-06552` | Nomor baris di `sampiran.txt` (mulai dari 0), untuk melacak pantun ke data mentah. |
| `meta.tema`, `meta.mode` | label & mode | Tidak dipakai training. Gunanya untuk analisis. |

Format `messages` ini adalah format chat standar yang dibaca langsung oleh TRL/Unsloth di Bab 3.

**Prompt uji** (`data/eval/prompts_uji.jsonl`) berisi 100 prompt yang dipakai untuk membandingkan model sebelum
dan sesudah fine-tuning:
- **50 prompt tema.** Isinya 9 tema dari data ditambah 5 tema yang **tidak ada** di data (lingkungan, teknologi,
  olahraga, kesehatan, kemerdekaan), untuk menguji apakah model bisa menggeneralisasi.
- **50 prompt sampiran**, diambil dari split test. Isi aslinya disimpan sebagai referensi.

```json
{"id": "uji-smp-002", "mode": "sampiran", "sampiran": ["Siapa orang melukis batik,", "Kainnya bagus dari pekalongan,"], "referensi_isi": ["Siapa yang bertanam budi baik,", "Kan dikenang sepanjang zaman."], "sumber_id": "smp-05313"}
```

### 2.6 Analisis data

```bash
python -m pantun.data.analyze
```

Perintah ini menulis `reports/metrics/statistik_data.json` dan grafik di `reports/figures/` (termasuk `seimbang_tema.png` di 2.5).

| Statistik | Nilai |
|---|---|
| Jumlah pantun | 5.092 |
| Contoh train / val / test | 7.150 / 1.018 / 1.020 (train sudah diseimbangkan) |
| Rata-rata suku kata per baris | 9,7 |
| Kosakata unik | 9.956 kata |

![Distribusi tema](../reports/figures/distribusi_tema.png)

**Distribusi tema.**
- Tiga tema besar (cinta, nasihat, pendidikan) masing-masing sekitar 17%, dan `umum` 26%.
- Tema kecil sangat sedikit: ramadan_lebaran 102 pantun (2%), dan perpisahan hanya 32 pantun (0,6%).
  Model kemungkinan lebih lemah di tema-tema ini.
- Grafik ini menghitung **pantun**, sebelum penyeimbangan. Distribusi contoh latih sesudah penyeimbangan ada di
  2.5. Kami tidak memotong data sampai semua tema setara, karena itu berarti membuang lebih dari 90% contoh
  mode tema.

![Sebaran suku kata](../reports/figures/sebaran_suku_kata.png)

**Sebaran suku kata.** Semua baris berada di 8–12 suku kata karena difilter di 2.3. Sebanyak 68% baris punya
9–10 suku kata, sesuai dengan pantun pada umumnya.

![Rima terbanyak](../reports/figures/rima_terbanyak.png)

**Pola rima.**
- Pasangan rima yang paling sering adalah `a/a`: baris 1 & 3 berakhiran "a", dan baris 2 & 4 juga "a".
- 28% pantun berpola a-a-a-a (rima a sama dengan rima b). Pola ini tetap lolos aturan a-b-a-b.
- Hampir separuh (47%) pantun punya baris 1 yang berakhir dengan vokal, sehingga rimanya hanya dibandingkan dari
  satu huruf ("pancaroba/binasa" dianggap berima). Ini konsekuensi pengecek berbasis ejaan, dibahas di 2.7.

### 2.7 Keterbatasan data

- **Rima dihitung dari ejaan, bukan bunyi.** `rules.py` mengambil vokal terakhir beserta konsonan sesudahnya.
  Untuk kata berakhiran vokal, yang dibandingkan hanya satu huruf. Jumlah suku kata juga perkiraan: "main"
  dihitung 1 suku kata karena "ai" dianggap diftong, padahal ma-in = 2.
- **Label tema benar 68%** (lihat 2.4).
- **Sampiran yang sama dengan isi berbeda** masih tersebar di split yang berbeda (59 kelompok). Isinya berbeda,
  jadi ini bukan duplikat. Namun model mungkin sudah pernah melihat sampiran dari prompt uji mode sampiran.
- **Nama diri hanya dikapitalkan dari daftar** (Allah, Tuhan, nama hari, beberapa nama tempat). Nama lain seperti
  "surabaya" tetap huruf kecil.
- **Typo dari sumber tidak diperbaiki** ("Jiga" untuk "Jika", "berapirapi" untuk "berapi-api"), karena butuh
  kamus dan jumlahnya kecil.

### Ringkasan perintah

| Perintah | Output | Waktu* |
|---|---|---|
| `python -m pantun.data.download` | `data/raw/sampiran.txt` | ±2 detik |
| `python -m pantun.data.clean` | `data/interim/pantun_bersih.jsonl`, `laporan_pembersihan.json` | ±6 detik |
| `python -m pantun.data.label_tema` | `data/interim/pantun_bertema.jsonl` | ±8 detik |
| `python -m pantun.data.build_jsonl` | `data/processed/*.jsonl`, `data/eval/prompts_uji.jsonl`, `seimbang_tema.json` | ±1 detik |
| `python -m pantun.data.analyze` | `reports/figures/*.png`, `statistik_data.json` | ±2 detik |
| `python -m pantun.data.audit` (opsional) | `audit_data.json`, lembar cek manual | ±1 detik |

\*Diukur di laptop Windows tanpa GPU. Pengguna macOS/Linux bisa menjalankan lima perintah pertama sekaligus
dengan `make data`.

`data/processed/` dan `data/eval/` sudah di-commit ke repo. Jadi kalau kamu hanya ingin melanjutkan ke
training (Bab 3), langkah-langkah di bab ini tidak wajib dijalankan ulang.

## 3. Fine-Tuning dengan QLoRA
*Pemilik: Anggota 2 (Muhammad Fajri, 103012300062)*

> Eksperimen Anggota 2 sudah dijalankan secara lokal di WSL dengan RTX 4050 6 GB, bukan di Colab. Log, kurva loss, evaluasi adapter, dan GGUF F16 tersedia sebagaimana dirangkum di bawah. Notebook Colab sudah disiapkan, tetapi belum dieksekusi pada runtime Colab T4; versi paket Colab dan hasil smoke test khusus Colab belum tersedia.

### 3.1 Mengapa QLoRA dan Llama 3.2 3B

Model dasar adalah `unsloth/Llama-3.2-3B-Instruct`, dengan template chat keluarga Llama (`llama-3.1`). QLoRA memuat bobot dasar dalam 4-bit, lalu melatih adapter LoRA yang lebih kecil. Ini mengurangi kebutuhan VRAM dibanding fine-tuning seluruh bobot dan sesuai untuk Colab T4 16 GB. Adapter disimpan terpisah; untuk Ollama, adapter diekspor dan dikuantisasi sebagai GGUF.

`r` mengatur kapasitas adapter LoRA, sedangkan `alpha` mengatur skala kontribusinya. Titik awal keduanya 16 untuk tugas format dan gaya yang sempit.

### 3.2 Jalankan Python di VS Code/WSL

**Serah terima bobot v1:** tautan privat per potongan, checksum, keluarga template dan
perintah penyatuan tersedia di [panduan Anggota 3](../deploy/HANDOFF_ANGGOTA3.md).
Gunakan `python -m pantun.deploy.restore_gguf --bagian <folder-unduhan>`; file rusak
atau tidak lengkap ditolak dan file hasil yang sudah ada tidak ditimpa.

**Jalur lokal tim (12 Desember 2026):** gunakan `notebooks/finetune_vscode.ipynb`
dan [panduan VS Code](../docs/06_VSCODE.md). Kode, config, data dan laporan dibagikan
melalui repo; Docker tidak diperlukan. Jalur Colab di bawah menjadi alternatif.

Buka repo di VS Code (Remote WSL/Linux untuk training), pasang paket sesuai panduan,
lalu pilih interpreter lingkungan GPU. Modul Python ada di `src/pantun/train/` dan
konfigurasi Run/Debug bersama ada di `.vscode/launch.json`. Jalankan **Pantun: catat
versi runtime**, kemudian **Pantun: uji GPU 30 langkah**. Setelah berhasil, jalankan
training penuh. Notebook `notebooks/finetune_vscode.ipynb` memanggil modul yang sama.

```bash
python -m pantun.train.train_unsloth --config configs/train_smoke.yaml --maks-langkah 30
python -m pantun.train.train_unsloth
python -m pantun.train.plot_loss
python -m pantun.train.coba_lora --tema persahabatan --n 3
python -m pantun.train.coba_lora --sampiran "Pergi ke pasar membeli tomat," "Jangan lupa membeli kain," --n 3
python -m pantun.train.export_gguf
```

Training penuh menyimpan adapter ke `models/lora/llama32-3b-r16-v1/` dan log ke `reports/training_logs/log_history.json`. Smoke test memakai nama `llama32-3b-r16-smoke` dan `log_history_smoke.json`. Grafik ada di `reports/figures/kurva_loss.png`. Ekspor memakai kuantisasi dari config; hasil F16 terdahulu dan kegagalan Q4_K_M dijelaskan di bawah. Cadangkan bobot ke penyimpanan model tim; commit log, grafik dan versi runtime melalui PR.

Runner menulis status `berjalan` sebelum training dan status `selesai` atau `gagal` setelahnya. Ekspor GGUF hanya diteruskan jika log menunjukkan training selesai; log yang hilang atau masih berjalan ditolak agar checkpoint parsial tidak diekspor.

Kurva v1:

![Kurva loss v1](../reports/figures/kurva_loss_v1.png)

Kurva v2:

![Kurva loss v2](../reports/figures/kurva_loss_v2.png)

**Hasil eksperimen (dijalankan lokal di WSL, bukan Colab):** GPU NVIDIA RTX 4050 Laptop 6 GB, Python 3.12.3, PyTorch 2.14.1+cu132, Unsloth 2026.12.3, Transformers 5.17.0, TRL 1.15.0, bitsandbytes 0.50.2, Triton 3.8.0. Smoke test 30 langkah berhasil. Dua training penuh selesai (894 langkah per eksperimen, 2 epoch). V1: train loss 2.152, val loss 2.345 → 2.351, durasi 58,6 menit. V2 memakai LR 1e-4: train loss 2.284, val loss 2.397 → 2.375, durasi 59,2 menit. Log masing-masing ada di `reports/training_logs/log_history.json` dan `log_history_exp2.json`; konfigurasi v2 di `configs/train_exp2.yaml`.

Uji eksploratif dengan seed 3407 pada 3 tema dan 2 sampiran menghasilkan 1/5 pantun valid untuk v1 dan 0/5 untuk v2 menurut `rules.py`. Kandidat sementara adalah v1, tetapi hasil ini belum memenuhi sasaran dan lima prompt tidak cukup untuk klaim kualitas umum. Hasil lengkap ada di `reports/eval/adapter_llama32-3b-r16-v1.jsonl` dan `adapter_llama32-3b-r16-lr1e4-v2.jsonl`. Kurva loss v1 ditampilkan di bawah; loss validasi relatif datar dari epoch 1 ke 2. Rima dicek dari ejaan dan merupakan perkiraan. Duplikasi sampiran lintas split (21 train-val, 31 train-test) harus ditangani sebelum metrik evaluasi final ditafsirkan.

Ekspor Q4_K_M gagal di WSL karena quantizer prebuilt llama.cpp tidak dapat dijalankan dan installer otomatis gagal. Sebagai fallback, converter resmi llama.cpp menghasilkan GGUF F16 dalam dua shard: `model-f16-00001-of-00002.gguf` (3.967.111.840 byte) dan `model-f16-00002-of-00002.gguf` (2.466.576.928 byte). Keduanya lolos pembacaan GGUFReader: format v3 dan 255 tensor total. Q4_K_M gagal karena quantizer prebuilt tidak dapat dijalankan di WSL. Unggah langsung ke Drive ditolak karena batas connector 100 MiB per file, sehingga handoff belum tuntas; jangan lanjutkan deployment sebelum kedua shard tersedia bagi Anggota 3. F16 jauh lebih besar daripada Q4_K_M dan belum diuji dengan Ollama. Model dan checkpoint tidak dimasukkan Git.
### 3.3 Parameter eksperimen pertama

Semua nilai ada di `configs/train.yaml`.

| Parameter | Nilai | Fungsi |
|---|---:|---|
| Kuantisasi saat training | 4-bit | Mengurangi VRAM untuk QLoRA |
| LoRA `r` / `alpha` | 16 / 16 | Kapasitas dan skala adapter |
| Target modules | q/k/v/o dan gate/up/down projection | Titik sisip adapter pada blok transformer |
| Learning rate | 2e-4 (v1); 1e-4 (v2) | Laju pembaruan adapter; hanya LR berbeda pada v2 |
| Epoch | 2 | Putaran atas dataset train |
| Batch / akumulasi | 1 / 16 | Batch efektif 16; setelan dipakai saat uji lokal VRAM 6 GB |
| Max sequence length | 256 token | Batas panjang prompt dan jawaban |
| Optimizer | AdamW 8-bit | Mengurangi memori optimizer |
| Seed | 3407 | Membantu replikasi eksperimen |

### 3.4 Uji model dan serah terima

Output 3 tema dan 2 sampiran untuk kedua adapter dicatat di JSONL evaluasi. V1 dipilih sementara (val loss epoch akhir 2.351; 1/5 valid), v2 (LR 1e-4) memperoleh val loss 2.375 dan 0/5 valid. Sampel sangat kecil dan keduanya belum memenuhi target; jangan menyimpulkan kualitas populasi dari lima prompt.

Serahkan folder GGUF melalui Drive kepada Anggota 3 dengan nama eksperimen `llama32-3b-r16-v1` dan keluarga template `llama3` (Unsloth memakai template `llama-3.1`). Jangan commit adapter, checkpoint, atau `.gguf` ke Git.

### 3.5 Kendala yang perlu ditangani

Training selesai dijalankan di WSL dengan RTX 4050 6 GB. GGUF F16 dua shard sudah diekspor dan divalidasi; 63 potongannya sudah diunggah ke Drive, akses reader privat seluruh file sudah diberikan kepada Anggota 3 dan notifikasi Gmail sudah terkirim (12 Desember 2026). Untuk replikasi lokal, ikuti `docs/06_VSCODE.md`, jalankan Python dari VS Code/WSL dan catat versi runtime aktual. Jika muncul CUDA out-of-memory, turunkan batch per perangkat dan sesuaikan akumulasi gradien di `configs/train.yaml`, lalu catat sebagai eksperimen baru. Jika versi TRL menolak nama argumen, skrip menyaring opsi berdasarkan signature versi terpasang; simpan output error dan versi paket untuk catatan troubleshooting.

## 4. Deployment Lokal dengan Ollama
*Pemilik: Anggota 3*
- 4.1 Instalasi Ollama
- 4.2 Membuat Modelfile (penjelasan tiap baris)
- 4.3 `ollama create` dan `ollama run`
- 4.4 Menjalankan UI Gradio

TODO

## 5. Demo: Sebelum vs Sesudah
*Pemilik: Anggota 3*
- Screenshot UI berdampingan untuk 3 tema dan 2 sampiran
- Spesifikasi laptop uji dan waktu respons

TODO

## 6. Evaluasi
*Pemilik: Anggota 4*

Jalankan kedua model dengan set prompt dan parameter yang sama:

```bash
python -m pantun.eval.generate --tag base
python -m pantun.eval.generate --tag ft
python -m pantun.eval.score
```

`prompts_uji.jsonl` berisi 100 kasus tetap: 50 tema (termasuk tema di luar data) dan 50 sampiran dari test set. `generate.py` membentuk pesan melalui `build_messages()` di `src/pantun/prompts.py`; parameter temperatur, top-p, batas token, seed, dan timeout diambil dari `configs/eval.yaml`. Output mentah berada di `reports/eval/output_{base,ft}.jsonl`.

`score.py` memakai aturan bersama di `src/pantun/rules.py`: format, empat baris, rima ABAB, suku kata 8–12, validitas gabungan, dan orisinalitas terhadap jawaban mode tema di train. Untuk mode sampiran, dua baris masukan digabung dengan dua baris jawaban. Latensi diukur dari panggilan Ollama. Sebelum skor, skrip memastikan seluruh ID dan prompt cocok dengan sumber, output tidak kosong, serta model/tag/latensi tersedia. Ringkasan dan rincian ditulis ke `reports/metrics/eval_{tag}.json` dan `perbandingan.md`.

| Metrik | Base | Fine-tuned |
|---|---:|---:|
| format_patuh (%) | menunggu keluaran final | menunggu keluaran final |
| empat_baris (%) | menunggu keluaran final | menunggu keluaran final |
| rima_abab (%) | menunggu keluaran final | menunggu keluaran final |
| suku_kata_ok (%) | menunggu keluaran final | menunggu keluaran final |
| valid (%) | menunggu keluaran final | menunggu keluaran final |
| orisinal (%) | menunggu keluaran final | menunggu keluaran final |
| latensi rata-rata (detik) | menunggu keluaran final | menunggu keluaran final |

Setelah kedua output 100 kasus lolos validasi, `score.py` membuat `reports/eval/penilaian_manual.csv` dengan empat slot kosong per ID (400 baris), dan base/ft dipasangkan berdasarkan ID. Tiap anggota memakai satu slot per kasus, memasukkan nama sendiri, dan menilai tema serta makna secara terpisah untuk base dan ft. Rubrik: **1** tidak sesuai/tidak masuk akal, **2** banyak masalah, **3** sebagian sesuai atau cukup masuk akal, **4** sesuai dengan masalah kecil, **5** sangat sesuai dan koheren. Isi catatan bila memberi nilai 1–2 atau bila ada perbedaan tafsir. Rata-rata hanya dihitung dari nilai yang benar-benar diisi; jangan memberi nilai atas nama anggota lain. Sepuluh skor eksploratif Fajri dari draft AI tetap dicatat sebagai eksploratif dan tidak dipindahkan ke kasus final.

Hasil harus dibaca per metrik dan per mode; fine-tuning tidak diasumsikan lebih baik. Skor struktur bukan ukuran estetika atau ketepatan makna. Label tema berbasis kata kunci tercatat 68% benar pada lembar uji buta, dan `umum` sebesar 26%, sehingga kepatuhan tema dipengaruhi label yang keliru. Audit sebelumnya menemukan 21 sampiran beririsan train–val dan 31 train–test; skor sampiran tidak boleh disebut bebas kebocoran. Rima dihitung dari ejaan dan jumlah suku kata hanya perkiraan. Orisinalitas menguji kecocokan teks persis setelah normalisasi, bukan kemiripan parafrasa. Penilaian manusia tetap diperlukan untuk tema, makna, dan mutu bahasa.

**Status hasil saat tutorial diperbarui:** belum ada tabel angka, contoh keluaran, atau rata-rata penilaian manusia yang dapat dilaporkan. Ollama tidak terpasang pada lingkungan QA sesi ini dan handoff menyatakan penerima belum mengonfirmasi unduhan atau uji Ollama. Isi bagian hasil setelah keluaran final tersedia, bukan dengan skor eksploratif.

## 7. Troubleshooting
*Pemilik: Anggota 4, isi dari semua anggota*

| # | Tahap | Gejala / pesan error | Penyebab | Solusi |
|---|---|---|---|---|
| 1 | Data | Pantun yang sama muncul di data latih dan data validasi | Pembanding duplikat masih membedakan spasi ("sibunga" / "si bunga") | Bandingkan hurufnya saja (fungsi `kunci` di `clean.py`), lalu jalankan ulang pipeline mulai dari `clean` |
| 2 | Data | `No module named pytest` padahal sudah `pip install -r requirements.txt` | Perintah `python` mengarah ke Python di luar venv (laptop punya beberapa versi Python) | Aktifkan venv, atau panggil `.venv\Scripts\python.exe -m ...` langsung. Jangan lupa `pip install -e .` |
| 3 | Data | Kata rusak setelah pembersihan: "cincin" → "cin-cin", "pegangan" → "pegan-gan" | Perbaikan kata ulang menganggap pengulangan huruf sebagai kata ulang | Kata ulang berimbuhan hanya diperbaiki jika kata dasarnya ≥ 4 huruf. Kata ulang palsu dimasukkan ke `kata_ulang_kecuali` di `configs/data.yaml` |
| 4 | Data | Banyak pantun berisi "setiap" berlabel persahabatan | Kata kunci dicocokkan sebagai awalan bebas (`setia` cocok "setiap") | Cocokkan kata dasar + imbuhan (`label_tema.py`), lalu jalankan ulang mulai dari `label_tema` |
| 5 | Training | `CUDA out of memory` | VRAM tak cukup untuk model atau batch yang dimuat | turunkan `per_device_batch_size`, naikkan `gradient_accumulation_steps`, lalu catat konfigurasi/runtime |
| 6 | Evaluasi | `No module named pantun` | Paket belum dipasang editable atau Python menunjuk ke environment lain | Dari root repo jalankan `python -m pip install -e .`, lalu pakai interpreter yang sama untuk modul |
| 7 | Deploy | Output berisi token `<|eot_id|>` | template Modelfile tidak sesuai | lihat `deploy/README.md` |
| 8 | Deploy | `model 'pantun-llama32' not found` | Model belum dibuat atau nama di config berbeda | Ikuti handoff, buat Modelfile dan `ollama create`; samakan nama di `configs/eval.yaml` |
| 9 | Evaluasi | Koneksi Ollama ditolak | Ollama belum berjalan atau alamat host/port salah | Jalankan Ollama, cek `OLLAMA_HOST` dan pastikan model tampil pada `ollama list` |
| 10 | Evaluasi | Skor menolak ID/jumlah output | Generasi parsial, kasus berubah, atau keluaran tertukar | Jalankan ulang kedua tag terhadap prompt uji committed; jangan mengubah ID agar validasi lolos |
| 11 | Evaluasi | Output kosong atau bukan format pantun | Model berhenti terlalu awal atau menambah penjelasan | Periksa output mentah dan parameter config; catat sebagai kegagalan format, jangan sunting prompt bersama untuk menaikkan skor |

## 8. Pembagian Peran

| Anggota | Peran | Kontribusi utama | Bab yang ditulis |
|---|---|---|---|
| Taura Muhammad Sanubari (103012330280) | Data Engineer | Pipeline data (unduh, pembersihan, label tema, JSONL), audit & cek manual kualitas data, analisis data | 2 |
| Muhammad Fajri (103012300062) | Fine-Tuning Engineer | Dua eksperimen QLoRA, log dan kurva loss, ekspor serta handoff GGUF F16 | 3 |
| Muchammad Izza Haikal Rochman (103012300092) | Deployment Specialist | Penerima GGUF; deployment Ollama dan demo Gradio menunggu verifikasi runtime | 4, 5 |
| Muhammad Alif Italiano Syaiza (103012400321) | QA & Technical Writer | Evaluasi base/ft, metrik dan koordinasi penilaian manual; QA suite; tutorial dan troubleshooting | 0, 1, 6, 7, 8 |

## 9. Referensi
- Siallagan, E. A., & Alfina, I. (2023). Poetry Generation for Indonesian Pantun: Comparison Between SeqGAN and GPT-2. *JIKI*, 16(1), 59–67. https://doi.org/10.21609/jiki.v16i1.1113
- Dataset Sampiran: https://github.com/ir-nlp-csui/sampiran
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- TODO: tambahkan referensi lain
