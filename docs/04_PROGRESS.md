# 04 — Progres Proyek

Diperbarui setiap kali tugas selesai. AI agent membaca file ini untuk tahu harus melanjutkan dari mana.
Format: `- [x] tugas — siapa — tanggal — catatan/link commit`.

**Status sekarang:** Minggu 1, kerangka repo siap dan pipeline data baseline sudah teruji.
**Tenggat:** `[isi tanggal pengumpulan]` · **Presentasi:** `[isi tanggal]`

## Minggu 1 — Fondasi
- [x] Kerangka repo, config, tes dasar — tim — 2026-12-01
- [x] Pipeline data baseline teruji (5.162 pantun lolos) — tim — 2026-12-01
- [ ] Semua anggota clone repo, `pytest` lolos di laptop masing-masing — semua
- [x] Jalankan pipeline data baseline dan commit `data/processed/` + `data/eval/` agar Anggota 2 & 4 bisa mulai — Anggota 1 — 2026-12-01 — 5.089 pantun, branch `data/dedup-spasi`
- [x] Isi nama anggota di README.md dan tutorial — Anggota 4 — 2026-12-01 — dikerjakan Anggota 1
- [x] Cek manual 50 pantun acak + audit otomatis seluruh data — Anggota 1 — 2026-12-02 — `reports/metrics/cek_manual_data.md`; label tema benar 28/50 (56%)
- [ ] Notebook Colab jalan sampai uji coba 30 langkah — Anggota 2
- [ ] Ollama terpasang, `llama3.2:3b` bisa dijalankan — Anggota 3
- [ ] Baseline evaluasi model dasar (`generate --tag base`) — Anggota 4

## Minggu 2 — Data final & training pertama
- [ ] Perbaikan label tema (LLM atau kata kunci diperluas) + cek manual 50 sampel — Anggota 1
- [ ] Analisis data + grafik final, commit `data/processed/` — Anggota 1
- [ ] Training penuh eksperimen #1 + kurva loss — Anggota 2
- [ ] UI Gradio jalan dengan model dasar — Anggota 3
- [ ] Draf bab 1–3 tutorial — Anggota 4

## Minggu 3 — Iterasi & deploy
- [ ] Eksperimen #2 (mis. r=32 atau epoch berbeda), pilih model terbaik — Anggota 2
- [ ] Ekspor GGUF, `ollama create pantun-llama32`, UI memakai model ft — Anggota 3
- [ ] Evaluasi ft + `score` + penilaian manual (semua anggota menilai) — Anggota 4
- [ ] Draf bab 4–7 tutorial — semua (sesuai bagian masing-masing)

## Minggu 4 — Finalisasi
- [ ] Bab Troubleshooting (kumpulkan error dari semua anggota) — Anggota 4
- [ ] Rekam video demo / siapkan slide — Anggota 3 & 4
- [ ] Review silang tutorial: setiap anggota mencoba mengikuti bab milik anggota lain — semua
- [ ] Pengumpulan — Anggota 4

## Masalah terbuka
- Kata ulang berimbuhan belum diberi tanda hubung ("berlarilari", "rajinrajinlah"), 304 pantun (6,0%) — Anggota 1
- Ejaan lain hasil audit: nama diri huruf kecil (8,2%), kata depan tergabung "kemana/disini" (2,6%), singkatan "yg/jgn" (0,6%) — Anggota 1
- Sampiran yang sama dengan isi berbeda masih tersebar lintas split (53 kelompok) — Anggota 1 & 4
- Label tema kata kunci baru benar 56% (cek manual 50 sampel): `hati` memicu cinta, `setia` cocok dengan "setiap", 12/19 label `umum` sebenarnya bertema — Anggota 1
