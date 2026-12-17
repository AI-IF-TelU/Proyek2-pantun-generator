# Anggota 1 — Data Engineer & Prep Specialist

**Nama:** Taura Muhammad Sanubari (103012330280) · **Bobot rubrik terkait:** Persiapan & Preprocessing Dataset (20%)

## Tanggung jawab
Menyediakan dataset pantun yang bersih, berlabel tema, dan berformat chat JSONL, beserta analisis datanya.

## File yang kamu miliki
| File | Isi |
|---|---|
| `configs/data.yaml` | aturan pembersihan, kata kunci tema, rasio split |
| `src/pantun/data/*.py` | download, clean, label_tema, build_jsonl, analyze |
| `tests/test_data.py` | tes pipeline data |
| `data/README.md` | sumber & lisensi data |
| `docs/02_DATA_SPEC.md` | skema file (wajib diperbarui jika skema berubah) |

Perubahan pada `rules.py` atau `prompts.py` (milik bersama) harus disetujui Anggota 2 dan 4.

## Kontrak serah terima
- **Ke Anggota 2:** `data/processed/train.jsonl` dan `val.jsonl` (skema di `docs/02_DATA_SPEC.md`), di-commit ke `main`.
- **Ke Anggota 4:** `data/eval/prompts_uji.jsonl` (100 prompt) dan `reports/metrics/statistik_data.json` + grafik.

## Checklist
**Minggu 1**
- [x] Jalankan pipeline baseline (`download → clean → label_tema → build_jsonl → analyze`), commit `data/processed/` dan `data/eval/`
- [x] Baca 50 pantun acak dari `pantun_bersih.jsonl`: catat masalah yang masih ada (typo, bahasa gaul, rima yang lolos padahal salah) → `reports/metrics/cek_manual_data.md`

**Minggu 2**
- [x] Perbaiki pelabelan tema. Saat ini ±35% jatuh ke "umum". Pilih salah satu: → kata kunci v2 (umum 25%)
  - perluas `kata_kunci` di `configs/data.yaml`, atau
  - `python -m pantun.data.label_tema --metode llm` (butuh Ollama + `qwen2.5:7b`; bisa memakan beberapa jam, hasil di-cache)
- [x] Ambil 50 sampel acak, cek label secara manual, hitung akurasinya → masukkan ke tutorial (uji buta: 50% → 66%)
- [x] (Opsional) Seimbangkan tema: batasi jumlah per tema atau tambah data untuk tema kecil → batasi + gandakan di train
- [x] Jalankan ulang `build_jsonl` + `analyze`, commit hasil final, catat di `docs/03_DECISIONS.md`

**Minggu 3–4**
- [x] Tulis bab **2. Persiapan Dataset** di `tutorial/TUTORIAL.md` (lihat isi wajib di bawah)
- [ ] Bantu Anggota 4 menganalisis output model yang gagal: apakah penyebabnya data?
  → analisis awal dari output demo selesai (`reports/metrics/analisis_gagal_data.md`); ulangi saat output resmi tersedia

## Isi wajib bab tutorial kamu
- Sumber data, lisensi, dan contoh format mentah
- Tabel jumlah data di setiap tahap pembersihan (`laporan_pembersihan.json`) dan alasan tiap filter
- Contoh sebelum/sesudah pembersihan (kata ulang, tanda baca)
- Grafik: distribusi tema, sebaran suku kata, rima terbanyak
- Contoh satu baris JSONL final dan penjelasan tiap field
- Error yang kamu temui beserta solusinya (untuk bab Troubleshooting)

## Pertanyaan yang harus bisa kamu jawab saat presentasi
- Kenapa data perlu dideduplikasi, dan berapa banyak yang dibuang?
- Kenapa split dilakukan per pantun, bukan per contoh?
- Apa kelemahan pengecek rima berbasis ejaan?

## Prompt awal untuk AI agent
> "Aku Anggota 1 (Data Engineer). Baca AGENTS.md, docs/02_DATA_SPEC.md, dan docs/team/anggota1_data_engineer.md.
> Bantu aku menyelesaikan checklist berikutnya yang belum dicentang. Jangan ubah file di luar kepemilikanku tanpa bertanya."
