# 04 — Progres Proyek

Diperbarui setiap kali tugas selesai. AI agent membaca file ini untuk tahu harus melanjutkan dari mana.
Format: `- [x] tugas — siapa — tanggal — catatan/link commit`.

**Perubahan lingkup (2026-12-12):** jalur utama kini VS Code/WSL lokal tanpa Docker. Versi runtime baru dicatat dan issue #6 Done. Smoke test WSL baru selesai 30 langkah (455 detik), train loss 2,9415 dan val loss 2,7640; log `log_history_smoke.json`. Issue #5/#6 selesai dalam lingkup VS Code/WSL yang disepakati. Catatan Colab pada status historis di bawah tidak lagi menjadi syarat wajib.

**Status historis Anggota 2 (2026-12-11):** Bab 3, dua eksperimen QLoRA, pemilihan kandidat sementara v1, dan ekspor/validasi GGUF F16 selesai. Smoke test 30 langkah dan versi paket yang tersedia berasal dari WSL/RTX 4050 6 GB, bukan Colab; issue #5/#6 tetap terbuka sampai runtime Colab T4 dijalankan dan versinya dicatat. GGUF F16 dua shard lolos validasi GGUFReader (v3, 255 tensor); 63 potongannya sudah terunggah ke My Drive, tetapi folder belum dibagikan kepada Anggota 3 karena alamat Google penerima belum ditemukan. Issue #29 tetap terbuka sampai akses handoff terverifikasi. Q4_K_M dan uji Ollama belum berhasil dilakukan. Eksperimen penuh v1 dan v2 masing-masing 894 langkah/2 epoch; loss akhir v1: train 2.152, validation 2.351; v2 (LR 1e-4): train 2.284, validation 2.375. Evaluasi eksploratif 5 prompt: v1 1/5 valid, v2 0/5; angka kecil ini bukan klaim kualitas umum. Runtime WSL: Python 3.12.3, torch 2.14.1+cu132, Unsloth 2026.12.3, Transformers 5.17.0, TRL 1.15.0, bitsandbytes 0.50.2, Triton 3.8.0. Runner kini menulis status `berjalan` sebelum proses, menolak ekspor dari log yang belum `selesai`, dan memvalidasi batas langkah; `pytest` terakhir 37 passed. Audit data menemukan 21 sampiran train-val dan 31 train-test beririsan; issue #25 perlu ditangani pemilik data sebelum skor final.
**Tenggat:** 17 Desember 2026 · **Presentasi:** belum dikonfirmasi

## QA Anggota 4 — pemeriksaan sesi 2026-12-16
- [x] Checkout diperiksa: bersih pada awal sesi, `main` di `84881b9`, remote `origin` menunjuk repo organisasi.
- [x] Fetch/status PR #61 dan backlog GitHub: fetch read-only berhasil setelah akses Git lokal ditingkatkan. PR #61 `train/tindaklanjut-fajri` masih open, belum tergabung, meminta review Haikal dan Alif. PR #62 deployment juga open. Issue #25 masih open (Taura + Alif); #37, #36, #39, #38, #46, #45, #44, #43, #49, #48, #23, #22, #11, #10, dan #9 masih open dan ditugaskan/berbagi tugas dengan Alif. Status GitHub diperiksa 2026-12-16.
- [x] PR Anggota 4 dibuat: [#63](https://github.com/AI-IF-TelU/Proyek2-pantun-generator/pull/63), commit `3a9f1e0` plus pembaruan tutorial Bab 0–1; status open, review diminta ke Fajri. Issue #37 dan #25 diberi komentar bukti; keduanya tetap open.
- [ ] Project board #1: status item tidak diperbarui, endpoint API Project mengembalikan 404 untuk token saat ini. Item yang belum memenuhi acceptance dibiarkan pada status sebelumnya.
- [x] Prompt uji tervalidasi lokal: 100 baris JSONL, 100 ID unik, 50 tema dan 50 sampiran.
- [x] `score.py` diperkuat agar menolak keluaran parsial, ID duplikat/tidak cocok/berurutan beda, prompt berubah, tag/model/output/latensi tak valid; lembar manual dipasangkan menurut ID.
- [x] Verifikasi handoff Haikal: branch `deploy/ollama-gradio-demo` di commit `cfaedf3` mencatat 64/64 file GGUF dipulihkan dengan checksum cocok, `pantun-llama32` (F16 v1) dibuat dan dijalankan, serta model dasar `llama3.2:3b` berjalan pada Ollama 0.40.22. Screenshot perintah base/ft tersedia. Ini bukti pada lingkungan Haikal dan branch deployment, bukan di mesin QA atau di `main`; PR #62 masih open.
- [x] QA CPU pada `.venv` lokal: `python -m pytest -q` → 46 passed; `compileall` dan `git diff --check` lolos. Tes baru mencakup ID hilang/duplikat/urutan beda, model yang salah, dan empat slot penilai kosong per sampel.
- [ ] Evaluasi 100 prompt: `generate --tag base` dan `--tag ft` dicoba dari checkout QA, namun localhost:11434 menolak koneksi. Tidak ada output mentah; `score` berhenti dengan "Belum ada output untuk dinilai". Bukti runtime Haikal pada branch deploy tidak memasok output final dari pipeline 100 prompt.
- [ ] Skor, grafik, dan lembar penilaian final: jangan dibuat sebelum keluaran lengkap kedua model tersedia. Penilaian eksploratif Fajri (10 skor draft) tetap terpisah dan bukan penilaian final.
- [ ] Penilaian empat anggota/email dan tutorial hasil aktual: menunggu output final 100 prompt, skor, dan alamat Gmail terverifikasi. Tidak ada alamat email di file repo; tidak tersedia konektor Gmail di sesi ini.

Hambatan lingkungan QA bukan bukti model gagal. Model dasar/ft terbukti berjalan pada laporan eksekusi Haikal, tetapi belum diuji pada mesin QA dan belum menjadi bagian `main`. PR #61 belum tergabung. Sampel demo deployment (base 0/28 dan ft 6/28 setelah koreksi parser, menurut skenario di branch deploy) bukan evaluasi 100 prompt dan bukan hasil `score.py`. Audit data menemukan irisan sampiran lintas split dan akurasi label tema 68%; jangan menyebut evaluasi bebas kebocoran.

## Minggu 1 — Fondasi
- [x] Kerangka repo, config, tes dasar — tim — 2026-12-01
- [x] Pipeline data baseline teruji (5.162 pantun lolos) — tim — 2026-12-01
- [ ] Semua anggota clone repo, `pytest` lolos di laptop masing-masing — semua
- [x] Jalankan pipeline data baseline dan commit `data/processed/` + `data/eval/` agar Anggota 2 & 4 bisa mulai — Anggota 1 — 2026-12-01 — 5.089 pantun, branch `data/dedup-spasi`
- [x] Isi nama anggota di README.md dan tutorial — Anggota 4 — 2026-12-01 — dikerjakan Anggota 1
- [x] Cek manual 50 pantun acak + audit otomatis seluruh data — Anggota 1 — 2026-12-02 — `reports/metrics/cek_manual_data.md`; label tema benar 28/50 (56%)
- [x] Smoke test runner 30 langkah — Anggota 2 — 2026-12-06 — lokal WSL/RTX 4050, bukan Colab
- [x] Smoke test VS Code/WSL 30 langkah selesai; log_history_smoke.json; issue #5 (scope lokal disepakati 12 Desember).
- [x] Catat versi aktual VS Code/WSL; runtime_wsl_vscode.json dan snapshot paket; issue #6.
- [ ] Ollama terpasang, `llama3.2:3b` bisa dijalankan — Anggota 3
- [ ] Baseline evaluasi model dasar (`generate --tag base`) — Anggota 4

## Minggu 2 — Data final & training pertama
- [x] Perbaikan label tema (LLM atau kata kunci diperluas) + cek manual 50 sampel — Anggota 1 — 2026-12-02 — kata kunci v2, akurasi uji buta 50% → 66%
- [x] Analisis data + grafik final, commit `data/processed/` — Anggota 1 — 2026-12-02 — data v2, 5.092 pantun
- [x] (Opsional) Seimbangkan tema di train — Anggota 1 — 2026-12-02 — batas 500 / min 150 / ulang ≤3×; train 7.150 contoh
- [x] Audit label final v3 — Anggota 1 — 2026-12-02 — akurasi lembar uji buta 68%; sisa keterbatasan tema dicatat di Bab 2
- [x] Training penuh eksperimen #1 + kurva loss — Anggota 2 — 2026-12-06 — WSL RTX 4050; log `reports/training_logs/log_history.json`
- [ ] UI Gradio jalan dengan model dasar — Anggota 3
- [ ] Draf bab 1–3 tutorial — Anggota 4

## Minggu 3 — Iterasi & deploy
- [x] Eksperimen #2 satu variabel (LR 1e-4), bandingkan — Anggota 2 — 2026-12-06 — `configs/train_exp2.yaml`, log `log_history_exp2.json`; v1 dipilih sementara
- [x] Ekspor dan validasi GGUF kandidat v1 — Anggota 2 — 2026-12-07 — F16 dua shard, 255 tensor tervalidasi; Q4_K_M gagal; 63 bagian sudah diunggah ke Drive; handoff reader privat dan notifikasi Gmail selesai 12 Desember 2026 (#29).
- [ ] Deploy Ollama dan UI model ft — Anggota 3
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
- Training dan handoff F16 selesai secara lokal. Q4_K_M serta uji Ollama belum berhasil; deployment dilanjutkan Anggota 3. Sampiran lintas split perlu ditangani Anggota 1 sebelum skor final. Akses reader privat dan notifikasi Gmail #29 selesai 12 Desember 2026; lihat deploy/HANDOFF_ANGGOTA3.md.

## Crosscheck Anggota 2 (2026-12-12)
- [x] Handoff #29 selesai: akses reader privat 64 file untuk Anggota 3 dibaca ulang; checksum Drive 63 potongan dan penyatuan dua shard cocok. Notifikasi Gmail berhasil terkirim (SENT). Panduan: deploy/HANDOFF_ANGGOTA3.md. Konfirmasi unduh/Ollama dilakukan Anggota 3.
- [x] Crosscheck lanjutan: tambahkan Run/Debug modul Python langsung pada `.vscode/launch.json`, perbarui alur utama README/tutorial/jobdesc ke VS Code/WSL; #5/#6 terverifikasi Done di Project #1.
- [x] Crosscheck dari checkout Git terpisah: 38 tes lolos, root menunjuk checkout tersebut, lima konfigurasi Run/Debug dan seluruh modul Python terikut Git. Format notebook, sintaks sel, pemisahan output smoke/penuh, serta status log GPU diperiksa. Tidak mengulang training penuh karena kode training tidak berubah.
- [x] Tambahkan notebook VS Code bersama, rekomendasi ekstensi, pencatat runtime dan config smoke terpisah; panduan `docs/06_VSCODE.md`. Docker/Matwona dikeluarkan dari lingkup.
- [x] Smoke test GPU dengan perintah notebook VS Code: 30 langkah, 455 detik, train loss 2,9415, val loss 2,7640; `reports/training_logs/log_history_smoke.json`.
- [x] Verifikasi pytest pada clone lokal: 37 tes lolos; bagian Fajri dicatat pada issue #3, checklist anggota lain tetap menunggu.
- [x] Review silang Bab 2 tutorial: menemukan keluaran pytest contoh yang usang (24 tes); diperbarui agar mencerminkan verifikasi 37 tes dan tidak mengunci jumlah tes. Bagian Fajri dicatat pada issue #47.
- [ ] Penilaian manual model oleh Fajri: belum dapat dinilai karena output evaluasi final base/ft dan lembar penilaian bersama dari Anggota 4 belum tersedia (issue #37).

## Audit backlog akun Fajri (2026-12-12)

| Issue | Status yang didukung bukti |
|---|---|
| #5, #6, #16, #17, #18, #19, #27, #30 | Done: notebook/Python lokal, versi, training dan laporan tersedia |
| #3 | Bagian Fajri selesai; issue tim menunggu tes anggota lain |
| #47 | Bagian review Fajri selesai; issue tim menunggu review anggota lain |
| #28 | Todo, eksperimen model lain opsional belum dijalankan |
| #29 | Done: v1 dipilih, GGUF F16 tervalidasi, 64 file dibagikan privat, checksum cocok, notifikasi Gmail terkirim |
| #37 | Todo: hasil evaluasi final dan lembar penilaian bersama belum tersedia |

PR #59 sudah digabung ke main. Pembagian penerima dikoreksi sesuai instruksi pengguna: Haikal Anggota 3, Alif Anggota 4.
Semua anggota dapat mengambil main untuk menjalankan Python lokal.


## Koreksi peran dari pengguna

- Haikal (`haikal56`) adalah Anggota 3, deployment dan penerima handoff GGUF.
- Alif (`alifitaliano`) adalah Anggota 4, QA dan penulis tutorial.
- Reader privat Haikal telah diverifikasi pada seluruh 64 file handoff.
- Penugasan issue terbuka diselaraskan; pekerjaan/kontribusi historis tetap dipertahankan.
- Notifikasi Gmail handoff ke Haikal dan koreksi peran ke Alif berhasil terkirim (SENT).
