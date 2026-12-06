# 04 — Progres Proyek

Diperbarui setiap kali tugas selesai. AI agent membaca file ini untuk tahu harus melanjutkan dari mana.
Format: `- [x] tugas — siapa — tanggal — catatan/link commit`.

**Status sekarang:** Bab 3 awal dan runner sudah disiapkan; hardening runner/tests ada di PR #56. GPU RTX 4050 6 GB terdeteksi di host dan Docker CUDA via WSL. Model Llama dapat diakses, tetapi runtime Unsloth belum terpasang; pull image resmi Unsloth tidak menunjukkan kemajuan lebih dari 10 menit dan dihentikan. Akses Colab/Google Drive tidak tersedia pada sesi ini. Uji 30 langkah, training penuh, kurva aktual, eksperimen #2, dan GGUF belum dihasilkan. Audit lokal menemukan 21 sampiran train-val dan 31 train-test beririsan; issue data #25 perlu ditangani pemiliknya sebelum skor validasi/test dianggap final.
**Tenggat:** 17 Desember 2026 · **Presentasi:** belum dikonfirmasi

## Minggu 1 — Fondasi
- [x] Kerangka repo, config, tes dasar — tim — 2026-12-01
- [x] Pipeline data baseline teruji (5.162 pantun lolos) — tim — 2026-12-01
- [ ] Semua anggota clone repo, `pytest` lolos di laptop masing-masing — semua
- [x] Jalankan pipeline data baseline dan commit `data/processed/` + `data/eval/` agar Anggota 2 & 4 bisa mulai — Anggota 1 — 2026-12-01 — 5.089 pantun, branch `data/dedup-spasi`
- [x] Isi nama anggota di README.md dan tutorial — Anggota 4 — 2026-12-01 — dikerjakan Anggota 1
- [x] Cek manual 50 pantun acak + audit otomatis seluruh data — Anggota 1 — 2026-12-02 — `reports/metrics/cek_manual_data.md`; label tema benar 28/50 (56%)
- [ ] Notebook/runner jalan sampai uji coba 30 langkah — Anggota 2 (GPU lokal terdeteksi, instalasi Unsloth belum berhasil; Colab belum dapat diakses)
- [ ] Ollama terpasang, `llama3.2:3b` bisa dijalankan — Anggota 3
- [ ] Baseline evaluasi model dasar (`generate --tag base`) — Anggota 4

## Minggu 2 — Data final & training pertama
- [x] Perbaikan label tema (LLM atau kata kunci diperluas) + cek manual 50 sampel — Anggota 1 — 2026-12-02 — kata kunci v2, akurasi uji buta 50% → 66%
- [x] Analisis data + grafik final, commit `data/processed/` — Anggota 1 — 2026-12-02 — data v2, 5.092 pantun
- [x] (Opsional) Seimbangkan tema di train — Anggota 1 — 2026-12-02 — batas 500 / min 150 / ulang ≤3×; train 7.150 contoh
- [x] Audit label final v3 — Anggota 1 — 2026-12-02 — akurasi lembar uji buta 68%; sisa keterbatasan tema dicatat di Bab 2
- [ ] Training penuh eksperimen #1 + kurva loss — Anggota 2 (menunggu smoke test dan runtime training)
- [ ] UI Gradio jalan dengan model dasar — Anggota 3
- [ ] Draf bab 1–3 tutorial — Anggota 4

## Minggu 3 — Iterasi & deploy
- [ ] Eksperimen #2 (mis. r=32 atau epoch berbeda), pilih model terbaik — Anggota 2 (menunggu eksperimen #1)
- [ ] Ekspor GGUF, `ollama create pantun-llama32`, UI memakai model ft — Anggota 3 (menunggu artefak Anggota 2)
- [ ] Evaluasi ft + `score` + penilaian manual (semua anggota menilai) — Anggota 4
- [x] Bab 2 tutorial (Persiapan Dataset) + baris Troubleshooting data — Anggota 1 — 2026-12-02 — pipeline diuji ulang dari clone bersih, hasil identik
- [ ] Draf bab 4–7 tutorial — semua (sesuai bagian masing-masing)

## Minggu 4 — Finalisasi
- [ ] Bab Troubleshooting (kumpulkan error dari semua anggota) — Anggota 4
- [ ] Rekam video demo / siapkan slide — Anggota 3 & 4
- [ ] Review silang tutorial: setiap anggota mencoba mengikuti bab milik anggota lain — semua
- [ ] Pengumpulan — Anggota 4

## Masalah terbuka
- Sampiran yang sama dengan isi berbeda masih tersebar lintas split (53 kelompok) — Anggota 1 & 4
- Label tema kata kunci benar 68% di lembar uji buta; `umum` masih 26%. Perpisahan hanya 32 pantun. Sisa kesalahan butuh pemahaman makna → opsi `--metode llm` jika ada GPU/waktu — Anggota 1
- Training QLoRA, evaluasi loss, dan ekspor GGUF belum berjalan. Container CUDA via WSL berhasil mendeteksi RTX 4050 6 GB; instalasi Unsloth di Windows tersendat pada wheel bitsandbytes 39 MB, WSL memilih wheel Torch/CUDA yang besar, dan pull image Docker resmi Unsloth tak menunjukkan kemajuan lebih dari 10 menit. Model Llama dapat diakses tanpa autentikasi. Sampiran serupa tersebar lintas split (21 train-val, 31 train-test); masalah ini tercatat terbuka dan perlu penanganan pemilik data sebelum metrik final. Anggota 3 dapat memulai deploy setelah GGUF tersedia.
