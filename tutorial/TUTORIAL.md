# Tutorial: Membuat Generator Pantun dengan Fine-Tuning Local LLM

> Dari dataset mentah sampai model pantun yang jalan di laptop sendiri.

**Kelompok:** [nama kelompok] · **Anggota:** Taura Muhammad Sanubari (103012330280), Muhammad Fajri (103012300062), Muhammad Alif Italiano Syaiza (103012400321), Muchammad Izza Haikal Rochman (103012300092)
**Repo:** [link GitHub] · **Video demo:** [link, jika ada]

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
TODO (Anggota 4): satu screenshot UI + satu contoh pantun sebelum vs sesudah + tabel metrik singkat.
Tujuannya agar pembaca langsung tahu apa yang akan mereka buat.

## 1. Pendahuluan & Arsitektur
*Pemilik: Anggota 4*
- 1.1 Apa itu pantun dan aturannya (4 baris, a-b-a-b, sampiran–isi, 8–12 suku kata)
- 1.2 Kenapa LLM biasa kesulitan membuat pantun → tampilkan contoh output model dasar
- 1.3 Apa itu fine-tuning, LoRA, QLoRA (penjelasan singkat + diagram)
- 1.4 Arsitektur sistem → diagram dari `docs/01_ARCHITECTURE.md`
- 1.5 Kebutuhan: akun Google (Colab), laptop dengan RAM ≥ 8 GB, Python 3.10+, Git, Ollama

TODO

## 2. Persiapan Dataset
*Pemilik: Anggota 1*
- 2.1 Instalasi lingkungan lokal (venv, `pip install`, `pytest`)
- 2.2 Mengunduh dataset Sampiran + lisensi
- 2.3 Pembersihan: kata ulang, tanda baca, filter rima & suku kata, deduplikasi → tabel jumlah per tahap
- 2.4 Pelabelan tema → metode + akurasi cek manual
- 2.5 Format JSONL chat + split train/val/test
- 2.6 Analisis data → grafik dari `reports/figures/`

**Catatan deduplikasi (bahan 2.3):** dua pantun bisa sama persis tetapi beda spasi, misalnya "sibunga" dan
"si bunga". Karena itu duplikat dibandingkan dari hurufnya saja. Tanpa langkah ini, pantun yang sama bisa
masuk ke data latih sekaligus data uji.

**Catatan cek manual (bahan 2.3 dan 2.4):** `python -m pantun.data.audit` menghitung masalah yang tersisa
sesudah pembersihan dan mengambil 50 sampel acak untuk dibaca manusia. Hasil baseline: rima dan suku kata
hampir selalu benar, tetapi masih ada nama diri huruf kecil (8,2%), kata ulang berimbuhan tanpa tanda hubung
(6,0%), dan kata depan tergabung seperti "kemana" (2,6%). Label tema kata kunci baru benar 28 dari 50 (56%).
Rincian: `reports/metrics/cek_manual_data.md`.

**Perbaikan (bahan 2.3):** `clean.py` sekarang juga memperbaiki kata ulang berimbuhan ("berlarilari" →
"berlari-lari"), mengganti singkatan ("jgn" → "jangan"), memisah kata depan ("kemana" → "ke mana"), dan
mengkapitalkan nama diri ("allah" → "Allah"). Pelajaran yang didapat: kata ulang dengan kata dasar 3 huruf
menghasilkan salah ubah ("pegangan" → "pegan-gan"), jadi batasnya dinaikkan ke 4 huruf. Hasil setiap perbaikan
harus dicek, bukan hanya dihitung.

**Pelabelan tema (bahan 2.4):** kata kunci dicocokkan sebagai kata dasar + imbuhan, sehingga `rindu` cocok dengan
"merindukanmu" tetapi `setia` tidak cocok dengan "setiap". Akurasi diukur di 50 pantun **baru** yang dilabel
manual tanpa melihat label mesin, karena 50 pantun pertama sudah dipakai untuk menyetel kata kunci.
Hasilnya: 50% → 66%, dan porsi `umum` 35% → 25%.

TODO

## 3. Fine-Tuning dengan QLoRA
*Pemilik: Anggota 2*
- 3.1 Menyiapkan Google Colab (GPU T4) → screenshot
- 3.2 Menjalankan notebook langkah demi langkah
- 3.3 Penjelasan hyperparameter (`configs/train.yaml`)
- 3.4 Kurva loss dan cara membacanya → `reports/figures/kurva_loss.png`
- 3.5 Eksperimen dan perbandingan → tabel dari `docs/03_DECISIONS.md`
- 3.6 Mencoba model di Colab
- 3.7 Ekspor ke GGUF (ukuran file sebelum vs sesudah kuantisasi)

TODO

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
- 6.1 Metode: 100 prompt uji, metrik otomatis (`rules.py`), penilaian manual 4 anggota
- 6.2 Hasil: tabel dari `reports/metrics/perbandingan.md`
- 6.3 Penilaian manual: rata-rata skor tema & makna
- 6.4 Contoh terbaik dan contoh gagal, beserta analisisnya
- 6.5 Perbandingan dengan penelitian sebelumnya
- 6.6 Keterbatasan (rima berbasis ejaan, bahasa gaul di data, label tema)

TODO

## 7. Troubleshooting
*Pemilik: Anggota 4, isi dari semua anggota*

| # | Tahap | Gejala / pesan error | Penyebab | Solusi |
|---|---|---|---|---|
| 1 | Data | Pantun yang sama muncul di data latih dan data validasi | Pembanding duplikat masih membedakan spasi ("sibunga" / "si bunga") | Bandingkan hurufnya saja (fungsi `kunci` di `clean.py`), lalu jalankan ulang pipeline mulai dari `clean` |
| 2 | Training | `CUDA out of memory` | TODO | turunkan `per_device_batch_size`, naikkan `gradient_accumulation_steps` |
| 3 | Training | TODO | | |
| 4 | Deploy | Output berisi token `<|eot_id|>` | template Modelfile tidak sesuai | lihat `deploy/README.md` |
| 5 | Deploy | TODO | | |
| 6 | Evaluasi | TODO | | |
| 7 | | | | |
| 8 | | | | |

## 8. Pembagian Peran

| Anggota | Peran | Kontribusi utama | Bab yang ditulis |
|---|---|---|---|
| Taura Muhammad Sanubari (103012330280) | Data Engineer | TODO | 2 |
| Muhammad Fajri (103012300062) | Fine-Tuning Engineer | TODO | 3 |
| Muhammad Alif Italiano Syaiza (103012400321) | Deployment Specialist | TODO | 4, 5 |
| Muchammad Izza Haikal Rochman (103012300092) | QA & Technical Writer | TODO | 0, 1, 6, 7, 8 |

## 9. Referensi
- Siallagan, E. A., & Alfina, I. (2023). Poetry Generation for Indonesian Pantun: Comparison Between SeqGAN and GPT-2. *JIKI*, 16(1), 59–67. https://doi.org/10.21609/jiki.v16i1.1113
- Dataset Sampiran: https://github.com/ir-nlp-csui/sampiran
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- TODO: tambahkan referensi lain
