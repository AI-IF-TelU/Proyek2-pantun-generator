# 00 — Brief Proyek & Rubrik

Ringkasan dari *Panduan Proyek 2 – Local LLM* (CAK4KBB3, 2026/1). Dokumen asli adalah acuan utama;
kalau ada perbedaan, ikuti dokumen asli.

## Yang harus dikumpulkan

1. **Tutorial langkah demi langkah** yang bisa direplikasi orang lain → `tutorial/TUTORIAL.md`
   (boleh juga ditambah slide, video, atau artikel blog).
   Wajib ada ilustrasi: diagram alur, screenshot, dan grafik.
2. **Kode/notebook** → `src/`, `notebooks/`
3. **Link repositori Git**

Ruang lingkup teknis: persiapan dataset → fine-tuning (LoRA/QLoRA) → kuantisasi → deployment lokal.
**Syarat demo:** model bisa dicoba langsung dan memperlihatkan perbedaan respons sebelum vs sesudah fine-tuning.

## Rubrik (total 100) dan cara proyek ini memenuhinya

| Kriteria | Bobot | Syarat "sangat baik" | Bukti di repo ini | PJ |
|---|---|---|---|---|
| Kualitas & struktur tutorial | 25% | Terstruktur, ada arsitektur, langkah instalasi–testing, screenshot, **penanganan error** | `tutorial/TUTORIAL.md` (bab Troubleshooting), `docs/01_ARCHITECTURE.md` | Anggota 4 |
| Persiapan & preprocessing dataset | 20% | Bersih, format benar (JSONL), jumlah cukup, **analisis singkat data** | `reports/metrics/laporan_pembersihan.json`, `statistik_data.json`, `reports/figures/*` | Anggota 1 |
| Fine-tuning & teknis AI | 25% | Loss turun wajar, rank/alpha LoRA tepat, **log/kurva training** | `reports/training_logs/log_history.json`, `reports/figures/kurva_loss.png`, `docs/03_DECISIONS.md` | Anggota 2 |
| Deployment & demo | 20% | Jalan lokal (Ollama/UI), responsif, beda output nyata | `deploy/Modelfile`, `src/pantun/app/gradio_app.py`, `reports/metrics/perbandingan.md` | Anggota 3 |
| Kontribusi kelompok | 10% | Peran 4 anggota jelas, semua aktif | Tabel peran di tutorial, riwayat commit per anggota, `docs/team/*` | Semua |

## Kesalahan yang menurunkan nilai ke "cukup"

- Tidak ada bagian penyelesaian error → catat **setiap** error yang ditemui beserta solusinya.
- Dataset banyak duplikat/noise → `clean.py` sudah menghapusnya; laporkan jumlahnya.
- Kurva loss tidak dipantau → `plot_loss.py` wajib dijalankan dan grafiknya dimasukkan ke tutorial.
- Interface bermasalah atau lambat → ukur latensi (`score.py` mencatat `latensi_rata_detik`).
- Kontribusi didominasi 1–2 orang → setiap anggota commit dari akunnya sendiri dan menulis bagian tutorialnya.

## Referensi yang bisa dikutip di laporan

- Siallagan, E. A., & Alfina, I. (2023). *Poetry Generation for Indonesian Pantun: Comparison Between SeqGAN and GPT-2*.
  Jurnal Ilmu Komputer dan Informasi, 16(1), 59–67. https://doi.org/10.21609/jiki.v16i1.1113
  (sumber dataset Sampiran dan metrik evaluasi struktur & rima)
- Penelitian lanjutan GPT-2 + post-processing yang melaporkan akurasi rima 89% (Recursive Journal of Informatics, UNNES)
  → pembanding hasil kita.
