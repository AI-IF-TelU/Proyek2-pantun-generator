# Tutorial: Membuat Generator Pantun dengan Fine-Tuning Local LLM

> Dari dataset mentah sampai model pantun yang jalan di laptop sendiri.

**Kelompok:** Kelompok 2 · **Anggota:** Taura Muhammad Sanubari (103012330280), Muhammad Fajri (103012300062), Muchammad Izza Haikal Rochman (103012300092), Muhammad Alif Italiano Syaiza (103012400321)
**Repo:** [AI-IF-TelU/Proyek2-pantun-generator](https://github.com/AI-IF-TelU/Proyek2-pantun-generator) · **Video demo:** [rekaman demo (Google Drive)](https://drive.google.com/file/d/1hXlkX6CcUzMDJQVe1xUS9VCadBQi_8rk/view?usp=sharing) · **Slide deployment:** [presentasi Haikal (Google Slides)](https://docs.google.com/presentation/d/1n0i5Hdmfkg2NVKP9dhH8XGtd0bU4pLxZ/edit?usp=sharing)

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
Proyek menghasilkan aplikasi lokal yang membandingkan `llama3.2:3b` (base) dengan
`pantun-llama32` (fine-tuned). Demo Gradio mendukung tema dan kelanjutan sampiran;
contoh layar tersedia pada [Bab 5](#5-demo-sebelum-vs-sesudah). Dari 28 kandidat
demo yang dipilih untuk ilustrasi, model fine-tuned memenuhi aturan otomatis pada
6 kandidat dan model base pada 0 kandidat setelah koreksi parser. Ini hasil demo,
bukan evaluasi resmi 100 prompt. Evaluasi terkontrol dan penilaian manusia belum
dapat dilaporkan sebelum layanan/model Ollama tersedia pada lingkungan QA.

Deck presentasi gabungan tersedia di
[tutorial/Presentasi_Utama_Pantun.pptx](Presentasi_Utama_Pantun.pptx). Untuk membuat
ulang (Windows/macOS/Linux dengan Python): `python -m pip install python-pptx`,
lalu `python tutorial/build_presentation.py`. Skrip mengambil slide deployment
Haikal dari tautan Drive publik dan menambahkan materi data, training, evaluasi,
serta keterbatasannya.

Model base menggunakan `llama3.2:3b` Q4_K_M, sedangkan model fine-tuned memakai
GGUF F16. Kuantisasi dan ukuran model berbeda, sehingga selisih demo tidak boleh
dianggap akibat fine-tuning saja.

## 1. Pendahuluan & Arsitektur
*Pemilik: Anggota 4*

Pantun terdiri dari empat baris: dua baris sampiran diikuti dua baris isi. Proyek
ini memeriksa rima silang a-b-a-b dan perkiraan 8?12 suku kata per baris. Model
bahasa umum dapat menulis kalimat yang padu, tetapi tidak otomatis menjaga jumlah
baris, rima, struktur sampiran-isi, dan tema sekaligus. Contoh keluaran nyata ada
di [Bab 5](#5-demo-sebelum-vs-sesudah); itu contoh demo, bukan evaluasi 100 prompt.

Fine-tuning melatih model untuk pola tugas tertentu. LoRA menyimpan perubahan
sebagai adapter kecil, sedangkan QLoRA memuat bobot dasar terkuantisasi saat
training untuk menekan kebutuhan VRAM. Adapter terpilih diekspor ke GGUF F16 dan
dijalankan dengan Ollama. Lihat [diagram arsitektur](../docs/01_ARCHITECTURE.md).

Pengolahan data, tes, dan demo membutuhkan Git, Python 3.10+, dependensi proyek,
dan Ollama. Training utama memakai VS Code di Linux/WSL2 dengan GPU NVIDIA;
ikuti [docs/06_VSCODE.md](../docs/06_VSCODE.md). Langkah clone/instalasi ada di
Bab 2.1 dan Bab 4.1.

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
git clone https://github.com/AI-IF-TelU/Proyek2-pantun-generator.git
cd Proyek2-pantun-generator
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux       : source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
python -m pytest -q
```

Output yang diharapkan di baris terakhir:

```
78 passed
```

Jumlah tes dapat bertambah seiring pengembangan. Verifikasi CPU Anggota 4 pada 17 Desember 2026 menghasilkan `78 passed`.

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
- **Sampiran yang sama dengan isi berbeda** masih tersebar di split yang berbeda (57 sampiran unik). Isinya berbeda,
  jadi ini bukan duplikat. Namun 3 dari 50 prompt uji sampiran (`uji-smp-020`, `032`, `049`) sudah pernah dilihat
  model saat training. Split tidak kami ubah karena model harus dilatih ulang. Skor valid sampiran model fine-tuned
  adalah 24,0% dengan ketiga prompt itu dan 21,3% tanpanya. Untuk proyek baru, lakukan split per kelompok sampiran sejak awal.
- **Tema di luar label tidak dikuasai model.** Pada output resmi, kelima tema yang tidak ada di label (lingkungan,
  teknologi, olahraga, kesehatan, kemerdekaan) dijawab dengan isi yang tidak sesuai. Kegagalan rima dan suku kata
  bukan karena contoh latih yang salah, sebab semua pantun di train lolos `rules.py`. Rinciannya ada di
  `reports/metrics/analisis_gagal_data.md`, dan angkanya bisa dihitung ulang dengan
  `python -m pantun.data.analisis_gagal`.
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

> Training dan smoke test dijalankan secara lokal di VS Code/WSL dengan RTX 4050 6 GB. Kode, konfigurasi, log dan kurva berada di repo; bobot disimpan terpisah. Bukti smoke test terbaru: 30 langkah, status selesai, 455 detik. Colab tidak menjadi syarat eksekusi.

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
melalui repo; Docker dan Colab tidak diperlukan untuk jalur lokal ini.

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

Uji eksploratif dengan seed 3407 pada 3 tema dan 2 sampiran menghasilkan 1/5 pantun valid untuk v1 dan 0/5 untuk v2 menurut `rules.py`. Kandidat sementara adalah v1, tetapi hasil ini belum memenuhi sasaran dan lima prompt tidak cukup untuk klaim kualitas umum. Hasil lengkap ada di `reports/eval/adapter_llama32-3b-r16-v1.jsonl` dan `adapter_llama32-3b-r16-lr1e4-v2.jsonl`. Kurva loss v1 ditampilkan di bawah; loss validasi relatif datar dari epoch 1 ke 2. Rima dicek dari ejaan dan merupakan perkiraan. Irisan sampiran lintas split diukur ulang pada 17 Desember: 21 train-val, 32 train-test, dan 6 val-test; 3 dari 50 prompt sampiran resmi juga muncul pada train. Lihat `reports/metrics/irisan_sampiran_lintas_split.md`. Split tidak diubah dan dataset tidak disebut bebas kebocoran.

Ekspor Q4_K_M sebelumnya gagal karena quantizer prebuilt llama.cpp tidak berjalan di WSL. Converter resmi menghasilkan dua shard GGUF F16: model-f16-00001-of-00002.gguf (3.967.111.840 byte) dan model-f16-00002-of-00002.gguf (2.466.576.928 byte), tervalidasi GGUFReader v3 dengan 255 tensor total. Batas unggah connector 100 MiB diatasi dengan 63 potongan. Handoff ke Haikal (Anggota 3) sudah selesai dari sisi pengirim: akses reader privat terverifikasi, checksum tiap potongan dan penyatuan cocok, serta Gmail terkirim. Panduan dan manifest ada di deploy/HANDOFF_ANGGOTA3.md. Model F16 belum diklaim lolos Ollama; pengujian deployment dilanjutkan Haikal. Adapter, checkpoint, dan GGUF tidak dimasukkan Git.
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

### 3.6 Cadangan penuh dan eksperimen pembanding tambahan

Pada 13 Desember 2026 Fajri menjalankan ulang konfigurasi v1 dengan nama terpisah
`llama32-3b-r16-replikasi`, karena adapter/checkpoint historis tidak ditemukan.
Run baru selesai 894 langkah/2 epoch. Pembanding Qwen2.5 0.5B juga selesai penuh
dengan batch efektif 16, template dan penanda chat sesuai keluarga Qwen.

![Kurva replikasi Llama](../reports/figures/kurva_loss_replikasi.png)
![Kurva pembanding Qwen](../reports/figures/kurva_loss_qwen05b.png)

Lihat [tabel hasil dan keluaran aktual](../reports/metrics/perbandingan_adapter_fajri.md).
Keduanya 0/5 valid pada lima prompt eksploratif yang sama. Loss validasi Llama
naik tipis pada epoch kedua; loss Qwen turun, tetapi loss lintas tokenizer tidak
dibandingkan langsung. Hasil ini tidak mendukung penggantian kandidat deployment
historis atau klaim peningkatan kualitas umum.

Cadangan adapter dan checkpoint akhir kedua run sudah diunggah privat ke Drive,
checksum cocok, reader Haikal/Alif/Taura terverifikasi. Uji restore dan pemeriksaan
19 file setiap arsip berhasil. Manifest ber-URL: [Llama](../reports/training_logs/backup_llama32-3b-r16-replikasi.json)
dan [Qwen](../reports/training_logs/backup_qwen25-05b-r16-pembanding.json).
Perintah training, uji adapter, backup dan pemulihan ada di [panduan VS Code](../docs/06_VSCODE.md).
Bobot replikasi baru berbeda artefak dari GGUF historis yang telah diserahkan.

Sepuluh catatan/skor eksploratif dari draft AI sudah ditinjau dan disetujui Fajri;
[provenance dan persetujuannya dicatat](../reports/eval/CATATAN_FAJRI.md). Penilaian
final base/ft issue #37 tetap memakai bahan bersama dari Alif setelah tersedia.

## 4. Deployment Lokal dengan Ollama
*Pemilik: Anggota 3*
- 4.1 Instalasi Ollama
- 4.2 Membuat Modelfile (penjelasan tiap baris)
- 4.3 `ollama create` dan `ollama run`
- 4.4 Menjalankan UI Gradio

Semua langkah di bab ini dijalankan Anggota 3 pada 15–16 Desember 2026 di laptop uji berikut:
Windows 11 Pro 10.0.26100, Intel Core i5-12400F (6 core/12 thread), RAM 15,8 GB, NVIDIA GeForce RTX 5060 8 GB
(driver 616.92), Python 3.12.10, Ollama 0.40.22, Gradio 6.33.1. Ringkasan perintah juga ada di `deploy/README.md`.

### 4.0 Menerima GGUF dari Anggota 2

Bobot yang dipakai adalah kandidat historis `llama32-3b-r16-v1` (GGUF F16, dua shard), bukan adapter replikasi
atau model pembanding lain. File ini dibagikan lewat Drive sebagai 63 potongan. Ukuran dan SHA-256 setiap potongan
tercatat di `deploy/GGUF_HANDOFF.json`.

1. Buka drive.google.com → **Dibagikan kepada saya** dengan akun penerima, pilih semua potongan `model-f16-*`,
   lalu **Download**. Drive mengirim empat zip (±1,6 GB per zip).
2. Ekstrak semua potongan ke `models/handoff_parts/` (folder `models/` di-ignore Git).
3. Satukan dan verifikasi:

```bash
python -m pantun.deploy.restore_gguf --bagian models/handoff_parts
```

Pada laptop uji, ke-64 file (63 potongan + README) lengkap dengan ukuran sesuai manifest. Penyatuan memakan waktu
±2 menit, dan kedua shard dilaporkan `SHA-256 cocok`: `model-f16-00001-of-00002.gguf` (3.967.111.840 B) dan
`model-f16-00002-of-00002.gguf` (2.466.576.928 B).

Jalur unduh lain yang dicoba gagal, dan kegagalan itu dicatat di Bab 7: tautan unduh langsung menghasilkan
`403`, dan rclone ditolak Google dengan `Error 403: rate_limit_exceeded`. Siapkan ±20 GB ruang kosong.

### 4.1 Instalasi Ollama

- **Windows:** unduh installer dari https://ollama.com/download atau jalankan `winget install Ollama.Ollama`.
- **macOS:** unduh aplikasi dari halaman yang sama.
- **Linux:** `curl -fsSL https://ollama.com/install.sh | sh`.

Langkah Windows di atas sudah diuji. Langkah macOS dan Linux belum diuji tim.

Sesudah instalasi, buka **terminal baru**. Terminal yang sudah terbuka sebelumnya belum membaca PATH baru, sehingga
muncul error `ollama : The term 'ollama' is not recognized`:

![Error PATH tepat setelah instalasi](../reports/figures/deploy_error_ollama_path.png)

Drive C: laptop uji hanya punya ±15 GB ruang kosong, jadi lokasi model Ollama dipindahkan **sebelum** mengunduh model:

```powershell
[Environment]::SetEnvironmentVariable('OLLAMA_MODELS','D:\OllamaModels','User')
# keluar dari Ollama (ikon tray → Quit), lalu buka lagi
```

Ambil model dasar dan coba minta pantun. Ini adalah bukti "sebelum fine-tuning":

```bash
ollama pull llama3.2:3b
ollama run --verbose llama3.2:3b "Buatkan satu pantun bertema persahabatan."
```

![Model dasar di Ollama](../reports/figures/deploy_ollama_base_run.png)

Model dasar berjalan 100% di GPU dengan kecepatan ±135 token/detik. Namun jawabannya 12 baris dan bukan pantun
4 baris. Panggilan pertama memakan 1 menit 35 detik total, 46 detik di antaranya untuk memuat model.

### 4.2 Membuat Modelfile

Modelfile tidak ditulis tangan. File ini dibuat dari config dan `prompts.py` supaya sama dengan saat training:

```bash
python -m pantun.deploy.make_modelfile
# [ok] D:\Project GEN AI\deploy\Modelfile
# Langkah berikutnya:
#   ollama create pantun-llama32 -f deploy/Modelfile
```

Isi `deploy/Modelfile` (dipersingkat):

```
FROM ../models/gguf/llama32-3b-r16-v1
TEMPLATE """{{ if .System }}<|start_header_id|>system<|end_header_id|> ... <|eot_id|>"""
SYSTEM """Kamu adalah penyair pantun Indonesia. Pantun terdiri dari 4 baris ..."""
PARAMETER stop "<|eot_id|>"
PARAMETER stop "<|start_header_id|>"
PARAMETER stop "<|end_header_id|>"
PARAMETER temperature 0.8
PARAMETER top_p 0.9
PARAMETER num_ctx 512
```

| Baris | Arti | Sumber |
|---|---|---|
| `FROM` | Bobot model. Untuk GGUF terpecah, isinya **folder** yang memuat semua shard (lihat di bawah). | hasil `restore_gguf` |
| `TEMPLATE` | Cara pesan system/user/assistant dirangkai menjadi teks. Formatnya harus sama dengan template saat training; kalau berbeda, model menerima format yang belum pernah dilihatnya, sehingga muncul token aneh atau jawaban yang tidak berhenti. | `configs/eval.yaml: modelfile.template` = `llama3` |
| `SYSTEM` | Instruksi tetap untuk setiap percakapan. | `SYSTEM_PROMPT` di `src/pantun/prompts.py` (sama dengan training) |
| `PARAMETER stop` | Token penanda akhir giliran keluarga Llama 3, supaya model berhenti setelah menjawab. | dipasangkan dengan template |
| `PARAMETER temperature/top_p/num_ctx` | Pengaturan bawaan sampling dan panjang konteks. | `configs/eval.yaml: modelfile.parameter` |

**Temuan 1: GGUF terpecah harus dirujuk sebagai folder.** Percobaan pertama memakai
`FROM .../model-f16-00001-of-00002.gguf` dan gagal dengan pesan berikut:

```
Error: invalid split GGUF: split GGUF "model-f16-00001-of-00002.gguf" has 1 shards, expected 2
```

Penyebabnya, Ollama 0.40.22 hanya menyalin file yang disebut di `FROM`. Masalah ini selesai setelah `FROM` diganti
menjadi folder yang berisi kedua shard. Perbaikan itu kini dilakukan otomatis oleh `make_modelfile`, yang juga
menolak shard yang hilang dan folder yang berisi GGUF lain (diuji di `tests/test_deploy_app.py`).

**Temuan 2: Ollama memakai template yang tertanam di GGUF.** GGUF hasil ekspor Unsloth membawa chat template sendiri.
Karena itu `ollama show pantun-llama32` melaporkan `template source gguf_chat_template`, dan Ollama memakai template
Jinja `llama-3.1` dari Unsloth (template yang sama dengan saat training) alih-alih `TEMPLATE` di Modelfile.
`SYSTEM` dan `PARAMETER` tetap dipakai. Hasilnya bisa diperiksa dengan:

```bash
ollama show pantun-llama32 --template
ollama show pantun-llama32 --system
ollama show pantun-llama32 --parameters
```

### 4.3 `ollama create` dan `ollama run`

```bash
ollama create pantun-llama32 -f deploy/Modelfile   # ±3 menit: menyalin 6,4 GB
ollama run --verbose pantun-llama32 "Buatkan satu pantun bertema persahabatan."
```

![Model hasil fine-tuning di Ollama](../reports/figures/deploy_ollama_ft_run.png)

Model `pantun-llama32` (F16, 6,4 GB) berhasil dibuat. Hash kedua layer GGUF di Ollama sama dengan SHA-256 shard
di manifest handoff. Pada contoh di atas model menjawab dalam 4 baris dengan kecepatan ±32 token/detik:

```
Hari panas mengenakan kain,
Ambil papan dan jahitlah,
Meski kau pergi jajan,
Semua tetap tetap sahabat tua.
```

Bentuknya sudah 4 baris, tetapi rima dan maknanya belum sempurna. Kualitas model dinilai di Bab 6, bukan dari
satu contoh ini.

**Ukuran vs VRAM.** Model F16 3B berukuran 6,4 GB, dan bersama KV cache tidak muat penuh di GPU 8 GB. Hasil
`ollama ps` menunjukkan `16%/84% CPU/GPU`. Konsekuensinya, model dasar dan model fine-tuning tidak bisa berada di
VRAM bersamaan; setiap kali UI berganti model, Ollama memuat ulang bobotnya. Hasil pengukuran alternatif
kuantisasi ada di 4.5.

### 4.4 Menjalankan UI Gradio

```bash
python -m pantun.app.gradio_app              # http://127.0.0.1:7860
python -m pantun.app.gradio_app --port 7861  # jika port 7860 dipakai
python -m pantun.app.gradio_app --share      # link publik sementara untuk presentasi
```

Rancangan UI (`src/pantun/app/gradio_app.py`):

- Prompt dibuat dengan `build_messages` dari `prompts.py`. Pemisahan baris dilakukan dengan `parse_output`, dan
  pemeriksaan pantun dengan `cek_pantun` dari `rules.py`. UI tidak menyalin logika keduanya.
- **Perbandingan yang adil:** kedua model menerima prompt yang sama dan parameter generasi yang sama dari
  `configs/eval.yaml: generasi` (temperature 0,8, top_p 0,9, num_predict 120, seed 42), yaitu pengaturan yang juga
  dipakai `eval/generate.py`. Slider suhu boleh diubah saat demo, tetapi nilainya selalu sama untuk kedua kolom.
  Kedua model dipanggil bergantian, bukan paralel, supaya keduanya tidak berebut GPU dan waktu responsnya bisa
  dibandingkan.
- Untuk mode `sampiran`, kedua baris dari pengguna digabung dengan 2 baris isi dari model sebelum diperiksa.
- Lencana: jumlah baris, rima a-b-a-b (dengan akhiran setiap baris), suku kata per baris, status valid, dan
  waktu respons. Output mentah tetap bisa dibuka untuk diperiksa.
- Pesan error yang jelas: Ollama tidak berjalan, *timeout*, dan model belum ada (dengan perintah
  `ollama create`/`ollama pull` yang perlu dijalankan).
- Contoh input yang bisa langsung diklik diambil dari `data/eval/prompts_uji.jsonl`, ditambah satu tema di luar data.
- Status bertahap: selama menunggu, kolom yang sedang diproses menampilkan **"⏳ Sedang memuat model …"**, sedangkan
  kolom berikutnya menampilkan "⏸️ Menunggu giliran". Dengan begitu, jeda ±1 menit saat model berganti tidak terlihat
  seperti UI macet.

### 4.5 Waktu respons

Diukur dengan `python -m pantun.deploy.ukur_latensi --model <nama> [--cpu]`. Setiap pengukuran memakai
10 prompt uji (5 tema dan 5 sampiran), dan panggilan pemanasan (memuat model) tidak dihitung. Hasil lengkap ada
di `reports/metrics/latensi_*.json`.

| Model | Perangkat (`ollama ps`) | Pemanasan | Rata-rata | Median | Rentang |
|---|---|---|---|---|---|
| `llama3.2:3b` (Q4_K_M, 2,0 GB) | 100% GPU | 7,5 dtk | 3,1 dtk | 2,3 dtk | 2,2–10,4 dtk |
| `llama3.2:3b` | 100% CPU (`num_gpu: 0`) | 30,4 dtk | 5,2 dtk | 5,5 dtk | 4,1–7,0 dtk |
| `pantun-llama32` (F16, 6,4 GB) | 16%/84% CPU/GPU | 49,7 dtk | 3,7 dtk | 3,1 dtk | 2,7–5,6 dtk |

Waktu respons bergantung pada panjang jawaban. Model dasar sering menulis lebih dari 4 baris, sedangkan batas
120 token membatasi kedua model. Karena itu angka di atas mengukur pengalaman demo, bukan kecepatan per token.
Sampelnya hanya 10 prompt di satu laptop. Saat UI berganti model, ada tambahan waktu muat ulang (contoh di Bab 5).

**Alternatif kuantisasi belum tersedia.** Q4_K_M akan membuat model ft (±2 GB) muat penuh di GPU bersama model dasar.
Namun `ollama create pantun-llama32-q4 -q q4_K_M -f deploy/Modelfile` ditolak Ollama 0.40.22 dengan pesan
`Error: create-time quantization is only supported for safetensors imports; quantize GGUF models before importing`.
Upaya Q4_K_M saat ekspor oleh Anggota 2 juga gagal (Bab 3). Kuantisasi harus dilakukan dengan `llama-quantize` dari
llama.cpp sebelum impor, lalu dievaluasi ulang karena kualitasnya bisa berbeda dari F16. Demo dan evaluasi resmi
memakai F16.

### 4.6 Alternatif: LM Studio (opsional)

GGUF yang sama juga bisa dijalankan di [LM Studio](https://lmstudio.ai) tanpa mengubah bobot. Langkah ini diuji
pada 16 Desember 2026 di laptop yang sama dengan LM Studio 0.4.31 (`winget install ElementLabs.LMStudio`).
CLI `lms` ada di folder instalasi (`resources\app\.webpack\lms.exe`). Buka aplikasinya sekali agar folder
`~/.lmstudio` terbentuk.

1. **Folder model.** Bawaan LM Studio adalah `~/.lmstudio/models` di drive C:. Karena C: sempit, `downloadsFolder` di
   `~/.lmstudio/settings.json` diganti ke `D:\LMStudioModels` saat aplikasi ditutup (atau lewat menu My Models di
   aplikasi).
2. **Impor tanpa menyalin.** Kedua shard di-*hard link* ke folder model, sehingga tidak ada salinan 6,4 GB tambahan.
   Hard link hanya bisa dibuat di drive yang sama.

```powershell
lms import -y -L --user-repo pantun/llama32-3b-r16-v1 models\gguf\llama32-3b-r16-v1\model-f16-00001-of-00002.gguf
lms import -y -L --user-repo pantun/llama32-3b-r16-v1 models\gguf\llama32-3b-r16-v1\model-f16-00002-of-00002.gguf
lms load llama32-3b-r16-v1 --context-length 512 --gpu max -y   # "Model loaded successfully in 56.00s. (5.99 GiB)"
lms server start                                               # API kompatibel OpenAI di port 1234
python -m pantun.deploy.uji_lmstudio --model "llama32-3b-r16-v1:2"   # identifier dari `lms ps`
```

`uji_lmstudio` menjalankan 6 prompt skenario demo final (Bab 5.1) dengan prompt dari `prompts.py`, parameter
generasi dari `configs/eval.yaml`, dan pengecekan yang sama dengan UI. Hasilnya disimpan di
`reports/eval/lmstudio_uji.jsonl`.

![Model ft di LM Studio](../reports/figures/deploy_lmstudio_run.png)

Hasil: **2/6 valid** (jenaka, kesehatan). Output bersih tanpa token `<|eot_id|>` dan berbentuk pantun empat baris
atau dua baris isi. Artinya, LM Studio juga memakai chat template yang tertanam di GGUF. Teks yang dihasilkan
**berbeda** dari Ollama walaupun seed dan parameternya sama, karena implementasi sampler dan versi llama.cpp kedua
aplikasi berbeda. Satu prompt dengan seed tetap hanya bisa diulang di runtime yang sama. Demo dan evaluasi resmi tetap
memakai Ollama, sesuai kontrak `pantun-llama32`.

**Kendala yang ditemui:** pemuatan pertama tertahan lebih dari 5 menit di baris `load_model: loading model …`.
Saat itu proses `llama-server` memakai runtime lama `llama.cpp-win-x86_64-nvidia-cuda-avx2@2.86.1` (CPU sibuk, VRAM
tidak bertambah), padahal runtime terpilih sudah `nvidia-cuda12-avx2@2.87.0` hasil pembaruan otomatis. Setelah proses
itu dihentikan dan model dimuat ulang dengan runtime `cuda12`, pemuatan selesai dalam 56 detik. Cek runtime dengan
`lms runtime ls`, dan pilih dengan `lms runtime select`. Penyebab pastinya belum diketahui; kemungkinan runtime lama
belum memiliki kernel untuk GPU RTX 50-series.

## 5. Demo: Sebelum vs Sesudah
*Pemilik: Anggota 3*
- Screenshot UI berdampingan untuk 3 tema dan 2 sampiran
- Spesifikasi laptop uji dan waktu respons

Laptop uji dan versi runtime sama dengan Bab 4. Semua screenshot di bab ini diambil dari UI yang benar-benar
berjalan (`python -m pantun.app.gradio_app`) dengan model `llama3.2:3b` (kiri) dan `pantun-llama32` (kanan), memakai
parameter generasi dari `configs/eval.yaml` dengan seed 42.

### 5.1 Memilih skenario demo dengan jujur

Contoh demo tidak dipilih dengan mencoba berulang kali sampai hasilnya bagus. Kandidat dijalankan sekali untuk
kedua model, dan semua hasilnya disimpan apa adanya:

```bash
python -m pantun.deploy.skenario_demo --tema 8 --sampiran 5
# [ok] base: 1/13 valid
# [ok] ft: 3/13 valid
```

Hasil lengkap ada di `reports/eval/skenario_demo.md` dan `reports/eval/skenario_demo.jsonl`. Ringkasannya:

| Prompt | Sebelum (`llama3.2:3b`) | Sesudah (`pantun-llama32`) |
|---|---|---|
| tema pendidikan | rima a-a-i-a, suku [13,11,11,9] ❌ | **valid**: a-i-a-i, [8,10,8,9] |
| tema jenaka | rima i-it-ah-a, suku [9,8,9,7] ❌ | **valid**: u-a-u-a, [8,8,10,10] |
| tema ramadan_lebaran | bukan pola sampiran-isi ❌ | struktur sampiran-isi, rima a-ur-a-ar, baris 3 kelebihan suku kata ❌ |
| sampiran "Kucing bermain mengejar tali, / Kera terbelalak melihat setan," | rima i-an-i-a ❌ | **valid**: i-an-i-an |
| sampiran "Siapa orang melukis batik, / Kainnya bagus dari pekalongan," | rima ik-an-ik-an, baris 3 kurang suku kata ❌ | rima ik-an-at-an ❌ |
| tema nasihat (contoh gagal) | rima a-a-u-i ❌ | kata tidak bermakna ("sekitang", "sembari sembari") ❌ |

Dari 13 kandidat, model ft valid 3 kali dan model dasar 1 kali. Satu-satunya "valid" milik model dasar ternyata
salah hitung, dijelaskan di 5.3. Pada skenario ini, model ft lebih sering menulis struktur sampiran-isi bergaya
pantun, sedangkan model dasar menulis puisi bebas. Meski begitu, sebagian besar output ft masih melanggar rima atau
jumlah suku kata, dan maknanya kadang janggal. Sampel 13 prompt ini hanya untuk memilih contoh demo, bukan
evaluasi; angka resmi dari 100 prompt uji ada di Bab 6.

Catatan koreksi parser: setelah perbaikan parser sampiran (5.3), replay output batch pertama menghasilkan
**base 0/13** dan ft 3/13. Angka 1/13 di atas adalah hasil historis sebelum koreksi.

**Batch kedua (16 Desember 2026).** Batch pertama hanya menghasilkan 2 tema dan 1 sampiran yang valid, padahal
skenario demo membutuhkan 3 tema dan 2 sampiran. Karena itu, kandidat **berikutnya** dari `prompts_uji.jsonl`
dijalankan sekali dengan cara yang sama: 5 tema unik sisanya dan 10 sampiran berikutnya. Prompt yang sudah
dicoba tidak diulang. File batch pertama tidak ditimpa:

```bash
python -m pantun.deploy.skenario_demo --lewati-tema 8 --tema 5 --lewati-sampiran 5 --sampiran 10 --nama skenario_demo_2
# [ok] base: 0/15 valid
# [ok] ft: 3/15 valid
```

Hasil lengkapnya ada di `reports/eval/skenario_demo_2.md`. Di batch ini setiap model dijalankan untuk semua prompt
sekaligus, sehingga angka detik adalah waktu model yang sudah termuat, kecuali panggilan pertama.

**Skenario demo final.** Total 28 kandidat dari dua batch, dengan model ft valid 6/28 dan base 0/28 (setelah koreksi parser).

| # | Prompt | Sesudah (`pantun-llama32`) | Sebelum (`llama3.2:3b`) | Catatan jujur |
|---|---|---|---|---|
| 1 | tema pendidikan | valid, a-i-a-i | ❌ a-a-i-a | isi tentang ilmu, sesuai tema |
| 2 | tema jenaka | valid, u-a-u-a | ❌ i-it-ah-a | sesuai tema |
| 3 | tema kesehatan | valid, i-a-i-a, [8,9,8,9] | ❌ suku kata 15 | **lolos aturan, tetapi isinya tentang anak pandai, bukan kesehatan** |
| 4 | sampiran "Kucing bermain mengejar tali, / Kera terbelalak melihat setan," | valid, i-an-i-an | ❌ i-an-i-a | makna isi janggal ("sanggupun") |
| 5 | sampiran "Makan bakso tambah cuka, / Tumpah airnya jadi basah," | valid, a-ah-a-ah | ❌ a-ah-am-a | rima rapi, tetapi "bau asam sekolah" tidak bermakna |
| 6 | tema nasihat (**contoh gagal**) | ❌ suku kata 14, "sekitang" | ❌ a-a-u-i | kedua model gagal |

Sampiran "Pohon selasih tumbuh melata, / Tumbuh perdu jauh di sana," juga valid (rima a-a-a-a). Contoh ini
dijadikan cadangan karena pola a-b-a-b-nya kurang terlihat. "Valid" di tabel berarti lolos aturan otomatis
`rules.py` (4 baris, rima akhir, suku kata), **bukan** jaminan makna atau kesesuaian tema. Hal itu dinilai manual
di Bab 6.

### 5.2 Screenshot sebelum vs sesudah

**Mode tema** ("jenaka"): model dasar menulis 4 baris tanpa rima a-b-a-b, sedangkan model ft menulis pantun dengan
sampiran buah-buahan dan rima u-a-u-a.

![Demo mode tema](../reports/figures/demo_tema_jenaka.png)

**Mode sampiran**: kedua model melanjutkan sampiran yang sama. Model ft menjaga rima i-an-i-an, sedangkan baris
ke-4 model dasar berakhiran "a".

![Demo mode sampiran](../reports/figures/demo_sampiran_kucing.png)

Tampilan saat model ft belum dibuat (kolom kanan memberi petunjuk perintah `ollama create`):

![UI sebelum model ft tersedia](../reports/figures/demo_base_tema_ft_belum_ada.png)

### 5.3 Contoh kegagalan

**Tema "nasihat":** kedua model gagal. Model ft tetap memakai bentuk pantun, tetapi baris ke-3 berisi 14 suku kata
dan muncul kata yang tidak ada artinya ("sekitang"). Fine-tuning dengan 2 epoch pada model 3B belum menjamin
makna yang baik.

![Contoh gagal mode tema](../reports/figures/demo_gagal_tema_nasihat.png)

**Sampiran "Gemuruh tubuh bukan kepalang, / Diasah lembing berkilat-kilat,":** model dasar menulis ulang sampiran
dengan label "Sampiran:" dan "Isi:". `parse_output` (`prompts.py`) membuang label, lalu mengambil dua baris
pertama, yaitu sampiran yang diulang, sebagai isi. Akibatnya `cek_pantun` menyatakan "valid" untuk pantun yang
isinya hanya salinan sampiran. UI kini menampilkan peringatan **"Model mengulang sampiran sebagai isi"** (fungsi
`mengulang_sampiran`, diuji di `tests/test_deploy_app.py`). `parse_output` sendiri tidak diubah karena juga dipakai
evaluasi; temuan ini diteruskan ke Anggota 4 agar skor sampiran dari evaluasi otomatis tidak terlalu tinggi.

**Koreksi Fajri, 16 Desember 2026:** penjelasan di atas dan screenshot di bawah adalah
bukti historis sebelum perbaikan. Parser sekarang menerima sampiran input, membuang
salinannya dari awal output, lalu mengambil isi setelahnya. Jika model hanya menyalin
sampiran, tidak ada isi dan hasil bukan pantun empat baris. UI tetap memperingatkan
pengulangan; parser yang sama dipakai score dan uji adapter. Prompt training/inferensi
tidak berubah. Replay output demo lama menghasilkan base **0/13**, ft tetap **3/13**
valid; tidak ada generasi baru atau perubahan output mentah. Lihat
[bukti dan cara memeriksa](../reports/eval/REVIEW_HANDOFF_FAJRI.md).

![Contoh gagal mode sampiran](../reports/figures/demo_gagal_sampiran_diulang.png)

**Uji ulang di UI setelah perbaikan (Haikal, 16 Desember 2026):** branch deploy di-fast-forward ke commit Fajri
`9f1dd81`, lalu `pytest` lolos 65 tes. Prompt yang sama dijalankan lagi di UI sungguhan dengan kedua model.
Ini generasi baru, bukan replay. Dengan seed 42, model dasar kembali menulis ulang sampiran berlabel
"Sampiran:/Isi:". Bedanya, parser kini membuang salinan itu dan mengambil isi aslinya ("Bunyi pedih mengguncang
jiwa, / Mata memandang sang pemenang."). Hasilnya: rima ang-at-a-ang ❌, status **belum memenuhi aturan pantun**,
peringatan "Model mengulang sampiran" tampil, dan format bersih ⚠️. Kolom model ft tidak berubah (rima ang-at-i-a ❌).

![Sampiran diulang setelah perbaikan parser](../reports/figures/demo_sampiran_diulang_setelah_fix.png)

### 5.4 Waktu respons saat demo

Angka ⏱️ di UI adalah waktu satu panggilan, **termasuk** waktu memuat model. Model F16 tidak muat di VRAM bersama
model dasar (Bab 4.3), sehingga Ollama memuat ulang bobot setiap kali UI berganti kolom. Di skenario demo, satu
panggilan ft memakan 48–88 detik dan satu panggilan model dasar 21–44 detik, jauh di atas angka model yang sudah
dimuat di Bab 4.5 (rata-rata 3,7 dan 3,1 detik). Untuk presentasi, jalankan satu prompt pemanasan sebelum
mulai, dan sampaikan bahwa jeda itu berasal dari pemuatan model, bukan dari proses generasi. UI menampilkan status memuat selama jeda tersebut:

![Status memuat model di UI](../reports/figures/demo_status_memuat.png)

### 5.5 Keterbatasan demo

- Rima dan suku kata diperiksa berdasarkan ejaan (`rules.py`), jadi hasilnya perkiraan.
- Seed tetap membuat demo bisa diulang, tetapi satu prompt bukan ukuran kualitas.
- Hanya diuji di satu laptop Windows dengan GPU NVIDIA 8 GB. Laptop tanpa GPU akan lebih lambat (lihat baris CPU
  di Bab 4.5).
- Video demo cadangan direkam Anggota 3 (16 Desember 2026) dengan alur 5.2–5.3: [tonton di Google Drive](https://drive.google.com/file/d/1hXlkX6CcUzMDJQVe1xUS9VCadBQi_8rk/view?usp=sharing).

## 6. Evaluasi
*Pemilik: Anggota 4*

### 6.1 Metode dan provenance

Evaluasi resmi memakai `data/eval/prompts_uji.jsonl`: 100 prompt tetap, terdiri
dari 50 tema dan 50 sampiran. Kedua model menerima prompt dan parameter yang sama
(`temperature=0.8`, `top_p=0.9`, `num_predict=120`, `seed=42` dari
`configs/eval.yaml`). `generate` memakai `build_messages` di `prompts.py`; parser
sampiran meneruskan konteks input agar pengulangan sampiran tidak dinilai sebagai
isi. Model base `llama3.2:3b` memakai Q4_K_M; model fine-tuned `pantun-llama32`
memakai F16. Ini perbandingan pengalaman model yang diterapkan, bukan eksperimen
terkontrol yang mengisolasi efek fine-tuning dari kuantisasi/runtime.

Perintah resmi dijalankan satu kali per tag, lalu skor hanya dihitung jika 100 ID,
urutannya, metadata prompt, tag, model, konfigurasi generasi dan output cocok.
Output kosong, latensi negatif/non-finite, checksum tidak cocok, atau metadata
runtime yang hilang ditolak. Keluaran mentah `reports/eval/output_{base,ft}.jsonl`
masuk `.gitignore`; `manifest_{base,ft}.json` menyimpan SHA-256, identitas model,
konfigurasi, versi Ollama/Python, platform dan jumlah prompt. Simpan pasangan raw
+ manifest pada ruang penyimpanan tim yang dapat diakses penilai; jangan menganggap
manifest sendiri sebagai bukti keluaran.

### 6.2 Metrik otomatis

`score.py` menggunakan `rules.py` untuk mengukur persentase berikut pada semua
prompt dan per mode (`tema`/`sampiran`):

| Metrik | Definisi |
|---|---|
| `format_patuh` | Parser memperoleh format/jumlah baris jawaban yang diharapkan tanpa teks tambahan |
| `empat_baris` | Pantun gabungan memiliki tepat empat baris; mode sampiran menggabungkan dua baris input dengan jawaban |
| `rima_abab` | Akhiran baris 1=3 dan 2=4 cocok menurut aturan ejaan proyek |
| `suku_kata_ok` | Setiap baris terhitung 8?12 suku kata |
| `valid` | Empat baris, rima ABAB, dan hitungan suku kata semuanya lolos |
| `orisinal` | Pantun valid tidak sama persis dengan contoh tema train setelah normalisasi; bukan detektor parafrasa |
| `latensi_rata_detik` | Rata-rata waktu panggilan Ollama pada prompt dalam subset; bukan benchmark lintas laptop |

Hasil valid hanya berarti lolos aturan otomatis. Pengecek rima berbasis ejaan dan
hitung suku kata hanyalah perkiraan; keduanya tidak menilai kesesuaian tema,
koherensi, tata bahasa, atau keindahan pantun.

### 6.3 Status hasil dan contoh keluaran

**Belum ada hasil evaluasi resmi untuk dilaporkan.** Pemeriksaan host QA pada
17 Desember 2026 menemukan Python 3.10, tetapi tidak menemukan executable Ollama,
layanan `localhost:11434`, `pytest` sebelum instalasi, maupun output evaluasi.
Data committed berisi 100 prompt, tetapi tidak ada model/runtime yang dapat
dijalankan di host ini. Karena itu perintah `generate` belum menghasilkan 100
keluaran per tag, `score.py` belum dapat menghitung tabel, dan 20 output base belum
bisa dibaca untuk analisis pola kesalahan.

| Metrik | Base | Fine-tuned |
|---|---:|---:|
| format_patuh (%) | menunggu output resmi | menunggu output resmi |
| empat_baris (%) | menunggu output resmi | menunggu output resmi |
| rima_abab (%) | menunggu output resmi | menunggu output resmi |
| suku_kata_ok (%) | menunggu output resmi | menunggu output resmi |
| valid (%) | menunggu output resmi | menunggu output resmi |
| orisinal (%) | menunggu output resmi | menunggu output resmi |
| latensi rata-rata (detik) | menunggu output resmi | menunggu output resmi |

Jangan mengisi tabel ini dari 28 kandidat demo, 5 kasus adapter, atau 6 kasus LM
Studio. Itu sampel eksploratif dari jalur/runtime berbeda. Setelah raw output final
tersedia, baca sekurangnya 20 base output dan pilih tiga contoh terbaik serta dua
kegagalan dengan ID dan teks mentah untuk menafsirkan hasil aktual. Base Q4_K_M dan
fine-tuned F16 juga berbeda ukuran/kuantisasi; waktu dari laptop yang berbeda bukan
benchmark setara.

### 6.4 Penilaian manusia

Setelah kedua batch resmi lolos validasi, `score.py` membuat 400 baris di
`reports/eval/penilaian_manual.csv`: empat slot per ID bernama Taura, Fajri, Haikal,
dan Alif. Skor awal tema dan makna kosong. Rubrik untuk tiap aspek: **1** tidak
sesuai/tidak masuk akal, **2** banyak masalah, **3** sebagian sesuai/cukup masuk
akal, **4** sesuai dengan masalah kecil, **5** sangat sesuai dan koheren. Penilai
mengisi hanya slotnya sendiri; beri catatan untuk skor rendah atau perbedaan tafsir.
Score mempertahankan skor yang sudah ada saat dijalankan ulang. Rata-rata harus
dihitung hanya dari nilai yang benar-benar masuk. Sepuluh skor eksploratif Fajri
berasal dari sampel berbeda dan tidak dipindahkan ke lembar final.

### 6.5 Irisan data dan batas kesimpulan

Audit ulang committed split menemukan 21 pasangan sampiran train?val, 32 train?test,
dan 6 val?test; 3 dari 50 prompt sampiran resmi juga muncul pada train. Rincian
metode ada di `reports/metrics/irisan_sampiran_lintas_split.md`. Skor sampiran
berpotensi terbantu oleh konteks yang pernah dilihat, tetapi audit ini tidak
mengukur besarnya pengaruh pada skor. Jangan ubah split atau menyatakan data bebas
kebocoran tanpa keputusan Anggota 1 dan training ulang yang sesuai.

Label tema kata kunci pada audit manual tercatat 68% benar dan tema `umum` 26%,
sehingga skor kesesuaian tema juga dibatasi mutu label. Secara keseluruhan, skor
otomatis tidak mewakili mutu makna. Perbandingan penelitian terdahulu hanya
bermakna jika definisi data, runtime, dan metriknya sebanding.

## 7. Troubleshooting
*Pemilik: Anggota 4, isi dari semua anggota*

| # | Tahap | Gejala / pesan error | Penyebab | Solusi |
|---|---|---|---|---|
| 1 | Data | Pantun yang sama muncul di data latih dan data validasi | Pembanding duplikat masih membedakan spasi ("sibunga" / "si bunga") | Bandingkan hurufnya saja (fungsi `kunci` di `clean.py`), lalu jalankan ulang pipeline mulai dari `clean` |
| 2 | Data | `No module named pytest` padahal sudah `pip install -r requirements.txt` | Perintah `python` mengarah ke Python di luar venv (laptop punya beberapa versi Python) | Aktifkan venv, atau panggil `.venv\Scripts\python.exe -m ...` langsung. Jangan lupa `pip install -e .` |
| 3 | Data | Kata rusak setelah pembersihan: "cincin" → "cin-cin", "pegangan" → "pegan-gan" | Perbaikan kata ulang menganggap pengulangan huruf sebagai kata ulang | Kata ulang berimbuhan hanya diperbaiki jika kata dasarnya ≥ 4 huruf. Kata ulang palsu dimasukkan ke `kata_ulang_kecuali` di `configs/data.yaml` |
| 4 | Data | Banyak pantun berisi "setiap" berlabel persahabatan | Kata kunci dicocokkan sebagai awalan bebas (`setia` cocok "setiap") | Cocokkan kata dasar + imbuhan (`label_tema.py`), lalu jalankan ulang mulai dari `label_tema` |
| 5 | Training | GPU lokal hanya 6 GB | Batch awal terlalu besar untuk VRAM yang tersedia | Batch per perangkat 1, akumulasi 16 (batch efektif 16), dicatat di configs/train.yaml; gunakan WSL GPU |
| 6 | Training | xformers tidak cocok dengan build torch | Versi binary tidak kompatibel | Runtime yang terukur memakai attention PyTorch; simpan versi aktual dan jangan mengklaim xformers aktif |
| 7 | Deploy | Output berisi token `<|eot_id|>` | template Modelfile tidak sesuai | lihat `deploy/README.md` |
| 8 | Deploy | `ollama : The term 'ollama' is not recognized` tepat setelah instalasi | Terminal yang sudah terbuka belum membaca PATH baru dari installer | Buka terminal baru, atau muat ulang `$env:Path` dari registry (Bab 4.1) |
| 8a | Deploy | `Error: invalid split GGUF: split GGUF "model-f16-00001-of-00002.gguf" has 1 shards, expected 2` | `FROM` menunjuk shard pertama; Ollama 0.40.22 hanya menyalin file itu | `FROM` diisi folder yang berisi semua shard; `make_modelfile` melakukannya otomatis (Bab 4.2) |
| 8b | Deploy | Unduh GGUF dari Drive: `403 … tidak memiliki akses` (tautan langsung) atau rclone `Error 403: rate_limit_exceeded` | Tautan langsung tidak memakai sesi akun penerima; klien OAuth bersama rclone dibatasi Google | Unduh dari **Dibagikan kepada saya** di browser yang login dengan akun penerima, lalu `restore_gguf` (Bab 4.0) |
| 8c | Deploy | Model ft lambat dimuat; `ollama ps` menunjukkan `16%/84% CPU/GPU` | GGUF F16 6,4 GB + KV cache tidak muat penuh di VRAM 8 GB; model dasar dan ft bergantian dimuat ulang | Wajar untuk F16. Hitung waktu pemanasan sebelum demo, atau lihat alternatif kuantisasi di Bab 4.5 |
| 8d | Deploy | LM Studio: `lms load` tertahan >5 menit di `load_model: loading model …`, VRAM tidak bertambah | Proses `llama-server` memakai runtime lama `cuda-avx2@2.86.1` walaupun `cuda12-avx2@2.87.0` sudah terpilih | Hentikan proses lama, pastikan runtime dengan `lms runtime ls`, lalu `lms load` ulang (56 dtk) (Bab 4.6) |
| 9 | Evaluasi | `output_base.jsonl` atau `output_ft.jsonl` kurang dari 100 baris/ID duplikat | Proses terhenti atau file berasal dari batch lain | Jalankan ulang tag terkait dengan Ollama tersedia; generasi lengkap akan mengganti output tag. Simpan salinan jika ingin mempertahankan batch lama; jalankan `score` hanya setelah kedua output tepat cocok dengan 100 prompt sumber |
| 10 | Evaluasi | Skor menolak model, prompt, mode, tema, atau sampiran | Keluaran berasal dari model/config atau prompt yang berbeda | Periksa tag dan model di `configs/eval.yaml`; jangan mengedit ID/metadata untuk meloloskan pemeriksaan; hasil yang salah harus digenerasi ulang |
| 11 | Evaluasi | Lembar penilaian manual kembali kosong setelah `score` | File lama pernah ditimpa ketika lembar dibuat ulang | Versi score saat ini mempertahankan skor yang ada berdasarkan pasangan ID dan nama penilai. Simpan salinan kerja bersama dan jangan mengubah kolom identitas |
| 12 | QA | `pytest 9.2.0` berhenti sebelum koleksi dengan `AttributeError: NodeId ... _str_cache` | Internal error pytest pada Python 3.10 host QA, bukan kegagalan tes proyek | Dependensi membatasi pytest ke `>=8,<9`; pytest 8.4.2 menjalankan seluruh suite dengan sukses |
| 13 | Instalasi | `pip install -e .` menolak `pyproject.toml` dan meminta `setup.py` | pip 21.2.3 bawaan venv Python 3.10 belum mendukung editable build backend yang dipakai proyek | Setelah mengaktifkan venv, jalankan `python -m pip install --upgrade pip`, lalu pasang requirements dan paket editable |

## 8. Pembagian Peran

| Anggota | Peran | Kontribusi utama | Bab yang ditulis |
|---|---|---|---|
| Taura Muhammad Sanubari (103012330280) | Data Engineer | Pipeline data (unduh, pembersihan, label tema, JSONL), audit & cek manual kualitas data, analisis data | 2 |
| Muhammad Fajri (103012300062) | Fine-Tuning Engineer | Konfigurasi dan runner QLoRA, eksperimen, log/kurva, uji adapter, ekspor/validasi GGUF dan handoff privat; notebook serta Python lokal VS Code | 3 |
| Muchammad Izza Haikal Rochman (103012300092) | Deployment Specialist | Handoff GGUF di sisi penerima, Modelfile/Ollama, UI Gradio, latensi, demo, screenshot, video dan slide deployment | 4, 5 |
| Muhammad Alif Italiano Syaiza (103012400321) | QA & Technical Writer | Validasi evaluasi base/ft, metrik, lembar koordinasi penilai, QA dan penyuntingan tutorial | 0, 1, 6, 7, 8 |

## 9. Referensi
- Siallagan, E. A., & Alfina, I. (2023). Poetry Generation for Indonesian Pantun: Comparison Between SeqGAN and GPT-2. *JIKI*, 16(1), 59–67. https://doi.org/10.21609/jiki.v16i1.1113
- Dataset Sampiran: https://github.com/ir-nlp-csui/sampiran
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
