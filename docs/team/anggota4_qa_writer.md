# Anggota 4 — Technical Writer & QA Engineer

**Nama:** Muhammad Alif Italiano Syaiza (103012400321) · **Bobot rubrik terkait:** Kualitas & Struktur Tutorial (25%) + bukti untuk kriteria Demo

## Tanggung jawab
Mengukur kualitas model (sebelum vs sesudah) secara objektif dan menyusun tutorial akhir yang bisa
direplikasi. Kamu juga koordinator: menjaga `docs/04_PROGRESS.md` dan tenggat waktu.

## File yang kamu miliki
| File | Isi |
|---|---|
| `src/pantun/eval/*.py` | generate, score |
| `configs/eval.yaml` → bagian `generasi` | parameter evaluasi |
| `reports/metrics/`, `reports/eval/` | hasil evaluasi |
| `tutorial/TUTORIAL.md` | **deliverable utama** (bab 1, 6, 7, 8 milikmu; bab lain disunting) |
| `docs/04_PROGRESS.md` | status proyek |

## Kontrak serah terima
- **Dari Anggota 1:** `data/eval/prompts_uji.jsonl`, statistik & grafik data.
- **Dari Anggota 2:** kurva loss, tabel eksperimen.
- **Dari Anggota 3:** model Ollama `pantun-llama32`, screenshot UI.
- **Dari semua:** draf bab tutorial masing-masing + daftar error yang ditemui.

## Checklist
**Minggu 1**
- [ ] Isi nama anggota di README.md dan tutorial; isi tenggat di `docs/04_PROGRESS.md`
- [ ] Pasang Ollama + `llama3.2:3b`, jalankan `python -m pantun.eval.generate --tag base` → **baseline sebelum fine-tuning**
- [ ] Baca 20 output base, catat pola kesalahannya (basa-basi, rima salah, lebih dari 4 baris, bahasa Inggris)

**Minggu 2**
- [ ] Buat kerangka tutorial final, tentukan gaya screenshot (ukuran, penanda)
- [ ] Tulis bab **1. Pendahuluan & Arsitektur** (pakai diagram di `docs/01_ARCHITECTURE.md`)

**Minggu 3**
- [ ] `generate --tag ft` → `score` → masukkan `perbandingan.md` ke tutorial (menunggu Ollama + kedua model terverifikasi; jangan isi skor tanpa keluaran nyata)
- [ ] Bagikan `penilaian_manual.csv`: **keempat anggota** menilai, hitung rata-rata (menunggu keluaran final base/ft dan alamat Gmail terverifikasi)
- [ ] Pilih 3 contoh terbaik + 2 kegagalan untuk dibahas
- [ ] Tulis bab **6. Evaluasi**

**Minggu 4**
- [ ] Bab **7. Troubleshooting**: kumpulkan error dari semua anggota, minimal 8 kasus
- [ ] Bab **8. Pembagian Peran**
- [ ] **Uji replikasi:** ikuti tutorial dari nol di laptop/akun Colab lain, perbaiki langkah yang macet
- [ ] Ekspor ke PDF / siapkan media publikasi lain jika dipilih

## Metrik yang dilaporkan (dari `score.py`)
| Metrik | Arti |
|---|---|
| format_patuh | output hanya berisi baris pantun, tanpa basa-basi |
| empat_baris / rima_abab / suku_kata_ok | aturan struktur pantun |
| valid | ketiganya terpenuhi |
| orisinal | valid dan tidak sama persis dengan data train (bukan hafalan) |
| latensi_rata_detik | kecepatan respons |
| skor tema & makna (manual, 1–5) | kualitas yang tidak bisa diukur otomatis |

Bandingkan dengan literatur: GPT-2 (Siallagan & Alfina, 2023) ±50% rima benar; GPT-2 + post-processing (UNNES) 89%.

## Pertanyaan yang harus bisa kamu jawab saat presentasi
- Bagaimana evaluasi dibuat adil antara model dasar dan model fine-tuned?
- Apa keterbatasan metrik otomatis, dan kenapa tetap perlu penilaian manusia?
- Kenapa metrik orisinal penting?

## Prompt awal untuk AI agent
> "Aku Anggota 4 (QA & Technical Writer). Baca AGENTS.md, docs/00_PROJECT_BRIEF.md, docs/04_PROGRESS.md, dan tutorial/TUTORIAL.md.
> Bantu aku [menyusun bab X / menganalisis reports/metrics/eval_ft.json]. Gunakan bahasa santai tapi jelas."
