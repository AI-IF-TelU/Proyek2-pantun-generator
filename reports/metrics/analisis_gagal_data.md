# Analisis output gagal: apakah penyebabnya data?

**Penyusun:** Anggota 1 (Taura), dibantu AI · **Diperbarui:** 22 Desember 2026 · **Issue:** #41

Bahan: output resmi 100 prompt per model (17 Desember 2026, `reports/metrics/eval_{base,ft}.json`). Laporan ini
menggantikan analisis awal 17 Desember yang memakai 28 output demo. Angkanya dihitung oleh
`python -m pantun.data.analisis_gagal` dan tersimpan di `reports/metrics/analisis_gagal_data.json`. Bagian yang
berasal dari pembacaan, bukan hitungan, ditandai di teks.

## Kesimpulan

**Sebagian besar kegagalan bukan karena contoh latih yang salah.** Model fine-tuned gagal di 48 dari 63 output unik,
dan 44 di antaranya gagal di rima. Padahal seluruh 4.073 pantun di train lolos `rules.py`.

Data berperan jelas di satu hal: **tema yang tidak ada di label**. Kelima tema luar label dijawab dengan isi yang
tidak sesuai.

| Pola gagal (model fine-tuned, 63 output unik) | Jumlah | Penyebabnya data? | Bukti |
|---|---|---|---|
| Rima a-b-a-b salah | 44 | Bukan contoh yang salah; sebaran rima mungkin ikut berperan | Train 100% lolos. Rima konsonan jauh lebih sering meleset (bagian 2) |
| Ada baris lebih dari 12 suku kata | 11 | Tidak | Semua baris train 8–12 suku kata |
| Hanya 3 baris | 2 | Tidak | Semua jawaban di train berjumlah baris tepat |
| Ada kata yang tampak tidak bermakna (pembacaan) | 16 | Tidak | Kata-kata itu tidak ada di data |
| Isi tidak sesuai tema luar label (pembacaan) | 5 dari 5 tema | **Ya** | Tema itu tidak pernah menjadi label |

Satu output bisa masuk beberapa pola. Sembilan output gagal di rima sekaligus suku kata.

## 1. Lima puluh prompt tema hanya menghasilkan 13 pantun berbeda

Prompt tema hanya punya 13 variasi (8 tema label + 5 tema luar), dan `generate` memakai seed 42 untuk semuanya.
Prompt yang sama dengan seed yang sama memberi jawaban yang sama persis. Jadi 37 dari 50 output tema adalah
pengulangan, baik pada model dasar maupun fine-tuned.

| Valid | Base, resmi | Base, unik | Fine-tuned, resmi | Fine-tuned, unik |
|---|---:|---:|---:|---:|
| Tema | 4/50 (8,0%) | 1/13 (7,7%) | 11/50 (22,0%) | 3/13 (23,1%) |
| Sampiran | 1/50 (2,0%) | 1/50 (2,0%) | 12/50 (24,0%) | 12/50 (24,0%) |
| Semua | 5/100 (5,0%) | 2/63 (3,2%) | 23/100 (23,0%) | 15/63 (23,8%) |

Kesimpulan bahwa fine-tuning menaikkan skor tetap sama. Yang berubah adalah kekuatan buktinya: skor tema bertumpu
pada 13 pantun, bukan 50. Pola gagal di laporan ini dihitung dari output unik supaya satu pantun tidak terhitung
empat kali.

## 2. Rima: vokal sudah dikuasai, konsonan akhir belum

Tiap pantun punya dua pasangan rima (baris 1–3 dan 2–4). "Kebetulan" adalah perkiraan jumlah yang cocok kalau rima
baris 3 dan 4 dipilih acak menurut sebaran train.

| Akhiran yang harus diikuti | Fine-tuned | Kebetulan | Base | Kebetulan |
|---|---:|---:|---:|---:|
| Vokal, misalnya "raya"/"semua" | 43 dari 55 (78%) | 10,3 | 17 dari 54 (31%) | 9,7 |
| Konsonan, misalnya "sayur"/"lancar" | 18 dari 67 (27%) | 3,4 | 4 dari 72 (6%) | 3,6 |

- Fine-tuning memang mengajarkan rima: 61 dari 122 pasangan cocok, sedangkan model dasar 21 dari 126.
- Dari 61 pasangan yang meleset, 26 punya vokal akhir yang sama dan hanya bunyi sesudahnya yang berbeda, misalnya
  "bekal"/"besar".
- Baris 3 dan baris 4 sama seringnya meleset (31 dan 30). Dugaan di analisis awal bahwa baris 4 lebih lemah
  **tidak terbukti** di output resmi.

**Kaitannya dengan data.** Di train, 49% pasangan rima berakhiran satu vokal. Rima konsonan terbagi ke banyak jenis
(`an`, `ang`, `ah`, `at`, `ar`, dan lain-lain), jadi contoh per jenisnya lebih sedikit. Ini dugaan yang masuk akal,
tetapi belum terbukti: rima konsonan juga lebih sulit karena dua bunyi harus sama.

## 3. Panjang baris

Tidak ada baris yang terlalu pendek. Tiga belas baris terlalu panjang, dan sepuluh di antaranya baris 4. Rata-rata
baris 4 buatan model 11,1 suku kata, sedangkan di train 10,1. Jadi model melenceng dari pola data, bukan menirunya.

## 4. Kata yang tampak tidak bermakna

Skrip mendaftar kata buatan model yang tidak pernah ada di data (`kata_tidak_ada_di_data`). Daftar itu disaring lagi
dengan dibaca, karena kata yang tidak ada di data belum tentu salah ("terukur" misalnya kata biasa). Sisanya ada di
16 output: "kutunggak", "berusak", "jajin", "hat", "sanggupun", "maafan", "sahab", "jemurah", "berlaksana",
"menyalam", "khidmatan", "harar", "tamam", "dimampukan", "salingkan", "gurilah", "gaggi".

Karena tidak ada di data mentah maupun train, ini bukan typo sumber yang ditiru. **Lima dari 15 output valid memuat
kata seperti ini** (`uji-smp-003`, `004`, `016`, `026`, `028`), jadi lolos `rules.py` belum berarti pantunnya bagus.

Penyaringan ini belum dicocokkan dengan KBBI.

## 5. Tema

| Tema luar label | Isi yang dihasilkan |
|---|---|
| lingkungan | kota |
| teknologi | rajin di sekolah |
| olahraga | teman dan "berserikat" |
| kesehatan | menjaga diri dari maksiat (**lolos `rules.py`**, tetapi salah tema) |
| kemerdekaan | bertemu di surga |

Tema luar label dipakai di 18 dari 50 prompt tema. Skor valid otomatis tidak menangkap masalah ini: tema luar label
1 dari 5 valid, tema dalam label 2 dari 8. Selisih itu tidak berarti apa-apa pada jumlah sekecil ini.

Kesesuaian tema adalah hasil pembacaan. Nilai resminya menunggu penilaian manual empat anggota (#37).

## 6. Isi yang berulang

Model memusat pada beberapa isi, jauh lebih sering daripada di train:

| Isi mode sampiran | Fine-tuned (50 output) | Train (4.073 pantun) |
|---|---:|---:|
| Memuat kata berawalan "belajar" | 12 (24%) | 263 (6,5%) |
| Memuat kata berawalan "cinta" | 10 (20%) | 248 (6,1%) |
| Berlabel ramadan_lebaran | 4 (8%) | 81 (2,0%) |

Sepuluh dari 13 output tema juga dibuka dengan "Anak …". Porsi di train kecil, jadi ini bukan sekadar meniru
frekuensi data. Kemungkinan pengaruhnya dari seed yang sama untuk semua prompt dan pengaturan sampling. Itu belum
diuji; caranya adalah menjalankan ulang dengan seed berbeda.

## 7. Prompt yang sampirannya pernah dilihat model

Tiga prompt uji sampiran juga ada di train dengan isi berbeda (#25).

| Skor valid sampiran | Base | Fine-tuned |
|---|---:|---:|
| Semua 50 prompt | 1 (2,0%) | 12 (24,0%) |
| 47 prompt tanpa `uji-smp-020`, `032`, `049` | 1 (2,1%) | 10 (21,3%) |

Dua dari tiga prompt itu valid (`020` dan `049`). Isinya berbeda dari isi di train, jadi model tidak menyalin.
Tidak ada satu pun output fine-tuned yang isinya sama persis dengan pantun train. Kesimpulan utama tidak berubah
ketika ketiganya dikeluarkan.

## Saran

**Untuk Bab 6 dan laporan (Anggota 4), tanpa menjalankan apa pun lagi:**
1. Tulis bahwa skor tema berasal dari 13 pantun unik, dan cantumkan 15/63 (23,8%) di samping 23/100.
2. Cantumkan skor sampiran dengan dan tanpa 3 prompt yang beririsan (24,0% dan 21,3%).
3. Sebutkan bahwa sepertiga output valid memuat kata yang tampak tidak bermakna.

**Kalau evaluasi sempat diulang (Anggota 3 dan 4):** pakai seed berbeda per prompt, misalnya 42 + nomor prompt, dan
sama untuk kedua model. Ini mengubah keputusan seed 17 Desember, jadi putuskan bersama.

**Kalau model dilatih ulang (Anggota 1 dan 2):**
1. Tambah pantun untuk tema luar label, atau batasi tema yang ditawarkan di demo.
2. Tambah porsi contoh rima berakhiran konsonan.
3. Lakukan split per kelompok sampiran.

Menyaring rima atau suku kata lebih ketat tidak akan membantu, karena data sudah 100% lolos aturan itu.

## Batas analisis

- Rima dan suku kata dihitung dari ejaan (`rules.py`), jadi hasilnya perkiraan.
- Base memakai Q4_K_M dan fine-tuned memakai F16, jadi selisih keduanya bukan murni efek fine-tuning.
- Semua output berasal dari satu seed.
