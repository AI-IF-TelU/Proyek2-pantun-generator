# 04 — Progres Proyek

Diperbarui setiap kali tugas selesai. AI agent membaca file ini untuk tahu harus melanjutkan dari mana.
Format: `- [x] tugas — siapa — tanggal — catatan/link commit`.

**Perubahan lingkup (2026-12-12):** jalur utama kini VS Code/WSL lokal tanpa Docker. Versi runtime baru dicatat dan issue #6 Done. Smoke test WSL baru selesai 30 langkah (455 detik), train loss 2,9415 dan val loss 2,7640; log `log_history_smoke.json`. Issue #5/#6 selesai dalam lingkup VS Code/WSL yang disepakati. Catatan Colab pada status historis di bawah tidak lagi menjadi syarat wajib.

**Status historis Anggota 2 (2026-12-11):** Bab 3, dua eksperimen QLoRA, pemilihan kandidat sementara v1, dan ekspor/validasi GGUF F16 selesai. Smoke test 30 langkah dan versi paket yang tersedia berasal dari WSL/RTX 4050 6 GB, bukan Colab; issue #5/#6 tetap terbuka sampai runtime Colab T4 dijalankan dan versinya dicatat. GGUF F16 dua shard lolos validasi GGUFReader (v3, 255 tensor); 63 potongannya sudah terunggah ke My Drive, tetapi folder belum dibagikan kepada Anggota 3 karena alamat Google penerima belum ditemukan. Issue #29 tetap terbuka sampai akses handoff terverifikasi. Q4_K_M dan uji Ollama belum berhasil dilakukan. Eksperimen penuh v1 dan v2 masing-masing 894 langkah/2 epoch; loss akhir v1: train 2.152, validation 2.351; v2 (LR 1e-4): train 2.284, validation 2.375. Evaluasi eksploratif 5 prompt: v1 1/5 valid, v2 0/5; angka kecil ini bukan klaim kualitas umum. Runtime WSL: Python 3.12.3, torch 2.14.1+cu132, Unsloth 2026.12.3, Transformers 5.17.0, TRL 1.15.0, bitsandbytes 0.50.2, Triton 3.8.0. Runner kini menulis status `berjalan` sebelum proses, menolak ekspor dari log yang belum `selesai`, dan memvalidasi batas langkah; `pytest` terakhir 37 passed. Audit data menemukan 21 sampiran train-val dan 31 train-test beririsan; issue #25 perlu ditangani pemilik data sebelum skor final.
**Tenggat:** 17 Desember 2026 · **Presentasi:** belum dikonfirmasi

## QA Anggota 4 — tindak lanjut 2026-12-17

- [x] Putuskan seed evaluasi sebelum generasi: tetap 42 untuk setiap prompt dan kedua model; sesuai `configs/eval.yaml`. Alasan dicatat di `docs/03_DECISIONS.md`.
- [ ] PR #64 belum direview: `gh` tidak tersedia di host ini dan akses GitHub web/API gagal, sehingga diff dan diskusi PR belum dapat diperiksa. Jangan beri review tanpa melihat perubahan.
- [ ] Tanggal presentasi (#9) tetap belum terkonfirmasi; repo hanya menyebut tenggat 17 Desember 2026. Tanggal/jam tidak direka.

- [x] Git: fetch berhasil; branch `docs/alif-eval` dilanjutkan dan `origin/main` (`9fac733`) digabung tanpa reset/force. Konflik tutorial diselesaikan dengan mempertahankan intro/evaluasi Alif serta konten deployment main. Commit lama `3a9f1e0` dan `c3840cd` tetap leluhur branch.
- [x] Validasi score: menolak prompt sumber ID duplikat/kosong, output parsial/tidak berurutan/duplikat, prompt/tag/model/config yang berubah, output kosong, dan latensi negatif/non-finite. Validasi kedua output+manifest selesai sebelum skor mana pun dihitung.
- [x] Provenance: generator menambahkan config generasi per keluaran dan manifest berisi identitas/detail model, Ollama/Python/platform, jumlah prompt, waktu UTC, checksum prompt/output. Manifest diwajibkan oleh score.
- [x] Parser sampiran diverifikasi pada UI, score, coba_lora, dan uji_adapter; semuanya mengirim konteks sampiran.
- [x] Lembar manual memakai empat slot bernama; skor yang ada dipertahankan berdasarkan pasangan ID/penilai. Tes regresi menguji perilaku ini.
- [x] Prompt uji committed: 100 baris, 100 ID unik; 50 tema dan 50 sampiran.
- [x] Audit ulang issue #25: sampiran unik yang beririsan 21 train–val, 32 train–test, 6 val–test; 3/50 prompt sampiran resmi juga muncul pada train. Metode dan dampak dibahas di `reports/metrics/irisan_sampiran_lintas_split.md`. Split tidak diubah; keputusan perubahan data/training ulang tetap bersama Taura.
- [x] Bab 0, 1, 6, 7, 8 ditulis/dirapikan. Langkah clone menggunakan URL repo/folder nyata; peran sesuai bukti; Bab 6 tidak mengarang hasil.
- [x] Deck utama dihasilkan dan dibuka ulang dengan `python-pptx`: 20 slide (11 slide deployment Haikal + 9 slide data/training/evaluasi); 4 grafik/gambar tertanam. Sumber dan generator: `tutorial/build_presentation.py`; PPTX: `tutorial/Presentasi_Utama_Pantun.pptx`. Tautan Drive publik memberi 303 lalu 200 OK; isi video tidak ditonton.
- [x] Checkout bersih dari remote pada folder temp baru: upgrade pip 21.2.3 ke 26.3.1, instal `requirements.txt`, `pip install -e .`, lalu **82 passed**. Langkah pertama gagal sebelum tutorial menambahkan upgrade pip; full demo/evaluasi tetap tidak bisa direplay tanpa Ollama dan model.
- [x] Host QA diperiksa: Python 3.10; paket proyek editable dan pytest 8.4.2 terpasang; dependensi dibatasi `<9` setelah pytest 9.2.0 gagal internal. `python -m pytest -q`: **82 passed**; `compileall` dan `git diff --check` lolos.
- [ ] Evaluasi base/ft belum berjalan: Ollama tidak terpasang pada lokasi standar, layanan localhost:11434 menolak koneksi, folder model Ollama dan `models/` tidak memiliki bobot. `wsl --list` dan akses CIM hardware ditolak sandbox. Kedua perintah `generate` gagal karena koneksi; `score` dengan benar menolak output base yang belum ada. Tidak ada 20 keluaran mentah yang bisa dianalisis, skor atau lembar manual final yang dapat dibuat.
- [ ] Raw output belum dapat disimpan ke penyimpanan tim: repo hanya mengabaikan output dan sesi tidak memiliki folder Drive/Gmail anggota yang bisa ditulis. Kode/dokumen sekarang mengatur manifest/checksum, tetapi lokasi bersama masih perlu diberikan/diakses setelah evaluasi nyata.
- [ ] Live GitHub REST: semua issue #3, #9–#11, #22–#23, #25, #36–#39, #43–#49 masih open. Status dan kriteria terkini dirangkum di `docs/team/anggota4_qa_writer.md`. Project #1 belum bisa dibaca/diubah: token GitHub pada host hanya memiliki scope `gist`, `repo`, `workflow`, tanpa `read:project`.
- [x] Verifikasi remote akhir: `docs/alif-eval` berada pada `df9e573` dan bersih; `main` tetap `9fac733`. PR #63 open, mergeable, dan review Fajri (`muhfajri24`) diminta; belum ada integrasi sebelum review.
- [x] Koreksi status PR dari API live 17 Desember: #61 dan #62 sudah merged ke main pada 16 Desember 2026 16:26 UTC. Catatan bagian QA 16 Desember yang menyebut keduanya masih open adalah snapshot sebelum merge, bukan status terbaru.
- [ ] Presentasi belum dikonfirmasi; #9 tetap terbuka. Replikasi lengkap checkout bersih, review semua anggota, penilaian manusia, dan pengumpulan #49 juga belum terbukti.

### Pemetaan backlog Alif

| Issue | Bukti saat ini | Status yang tepat |
|---|---|---|
| #3 | Alif 82 passed pada host; checkbox anggota lain belum lengkap | Terbuka, issue tim |
| #9 | Tenggat ada; jadwal presentasi belum diketahui | Terbuka |
| #10–11 | Host tidak memiliki Ollama/model; output base kosong | Terbuka/terblokir |
| #22–23 | Kerangka serta Bab 1 selesai di branch | Menunggu merge PR #63 |
| #25 | Audit overlap tercatat; butuh keputusan Taura | Terbuka bersama |
| #36, #38–39 | Belum ada output resmi 100+100 | Terbuka/terblokir |
| #37 | Slot penilai disiapkan oleh kode; belum ada output final atau rating manusia | Terbuka bersama |
| #43 | Video/slide tersedia dan deck utama dibuat; kontribusi Haikal tetap dihargai | Terbuka bersama sampai status integrasi disepakati |
| #44–45 | 11 kasus troubleshooting dan tabel kontribusi akurat | Menunggu merge PR #63 |
| #46–47 | Tes lokal bukan replay tutorial penuh; review tim belum lengkap | Terbuka |
| #48 | Deck PPTX 20 slide tersedia di branch | Menunggu merge PR #63 |
| #49 | Tidak ada bukti pengumpulan | Belum submitted |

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
- [x] Ollama terpasang, `llama3.2:3b` bisa dijalankan — Anggota 3 — 2026-12-15 — Ollama 0.40.22, RTX 5060; `reports/figures/deploy_ollama_base_run.png`
- [ ] Baseline evaluasi model dasar (`generate --tag base`) — Anggota 4

## Minggu 2 — Data final & training pertama
- [x] Perbaikan label tema (LLM atau kata kunci diperluas) + cek manual 50 sampel — Anggota 1 — 2026-12-02 — kata kunci v2, akurasi uji buta 50% → 66%
- [x] Analisis data + grafik final, commit `data/processed/` — Anggota 1 — 2026-12-02 — data v2, 5.092 pantun
- [x] (Opsional) Seimbangkan tema di train — Anggota 1 — 2026-12-02 — batas 500 / min 150 / ulang ≤3×; train 7.150 contoh
- [x] Audit label final v3 — Anggota 1 — 2026-12-02 — akurasi lembar uji buta 68%; sisa keterbatasan tema dicatat di Bab 2
- [x] Training penuh eksperimen #1 + kurva loss — Anggota 2 — 2026-12-06 — WSL RTX 4050; log `reports/training_logs/log_history.json`
- [x] UI Gradio jalan dengan model dasar — Anggota 3 — 2026-12-15 — dua mode diuji di browser; `reports/figures/demo_base_tema_ft_belum_ada.png`
- [ ] Draf bab 1–3 tutorial — Anggota 4

## Minggu 3 — Iterasi & deploy
- [x] Eksperimen #2 satu variabel (LR 1e-4), bandingkan — Anggota 2 — 2026-12-06 — `configs/train_exp2.yaml`, log `log_history_exp2.json`; v1 dipilih sementara
- [x] Ekspor dan validasi GGUF kandidat v1 — Anggota 2 — 2026-12-07 — F16 dua shard, 255 tensor tervalidasi; Q4_K_M gagal; 63 bagian sudah diunggah ke Drive; handoff reader privat dan notifikasi Gmail selesai 12 Desember 2026 (#29).
- [x] Deploy Ollama dan UI model ft — Anggota 3 — 2026-12-16 — `pantun-llama32` (F16 v1, SHA-256 cocok); branch `deploy/ollama-gradio-demo`
- [ ] Evaluasi ft + `score` + penilaian manual (semua anggota menilai) — Anggota 4
- [x] Bab 2 tutorial (Persiapan Dataset) + baris Troubleshooting data — Anggota 1 — 2026-12-02 — pipeline diuji ulang dari clone bersih, hasil identik
- [ ] Draf bab 4–7 tutorial — semua (sesuai bagian masing-masing)

- [x] Keputusan irisan sampiran lintas split (#25) — Anggota 1 — 2026-12-17 — `docs/03_DECISIONS.md`
- [x] Analisis awal output gagal dari 28 output demo (#41) — Anggota 1 — 2026-12-17 — `reports/metrics/analisis_gagal_data.md`
- [x] Ulangi analisis output gagal pada output resmi 100 prompt (#41) — Anggota 1 — 2026-12-22 — `python -m pantun.data.analisis_gagal`; 50 prompt tema hanya menghasilkan 13 pantun unik, rinciannya di `reports/metrics/analisis_gagal_data.md`
- [x] Penilaian manual bagian Taura (#37) — Anggota 1 — 2026-12-22 — draf AI yang ditinjau dan disetujui Taura; `reports/eval/draft_penilaian_ai_taura.csv`. Penilaian anggota lain dan rata-ratanya tetap menunggu.

## Minggu 4 — Finalisasi
- [ ] Bab Troubleshooting (kumpulkan error dari semua anggota) — Anggota 4
- [ ] Rekam video demo / siapkan slide — Anggota 3 & 4
- [ ] Review silang tutorial: setiap anggota mencoba mengikuti bab milik anggota lain — semua
- [ ] Pengumpulan — Anggota 4

## Masalah terbuka
- Sampiran yang sama dengan isi berbeda tersebar lintas split (57 sampiran unik). Diputuskan 2026-12-17: split tidak diubah, skor sampiran dilaporkan dengan dan tanpa 3 prompt yang beririsan (#25, `docs/03_DECISIONS.md`) — pelaporan skor: Anggota 4
- Label tema kata kunci benar 68% di lembar uji buta; `umum` masih 26%. Perpisahan hanya 32 pantun. Sisa kesalahan butuh pemahaman makna → opsi `--metode llm` jika ada GPU/waktu — Anggota 1
- Training dan handoff F16 selesai secara lokal. Q4_K_M serta uji Ollama belum berhasil; deployment dilanjutkan Anggota 3. Sampiran lintas split sudah diputuskan Anggota 1 pada 2026-12-17 (lihat butir pertama). Akses reader privat dan notifikasi Gmail #29 selesai 12 Desember 2026; lihat deploy/HANDOFF_ANGGOTA3.md.

## Crosscheck Anggota 2 (2026-12-12)
- [x] Tindak lanjut handoff Haikal — Fajri — 2026-12-16: branch terbaru deployment `359b7190` digabung ke branch Fajri, konflik keputusan diselesaikan tanpa membuang entri anggota lain. Baseline gabungan 59 tes lolos. Parser sampiran diperbaiki dan semua pemanggil terkait diselaraskan; 65 tes lolos di workspace dan checkout terpisah. Replay 26 output demo: base terkoreksi 1/13 menjadi 0/13, ft tetap 3/13; sepuluh hasil adapter Fajri tidak berubah. Bukti/petunjuk dan batas validasi UI: `reports/eval/REVIEW_HANDOFF_FAJRI.md`. Bagian teknis Fajri selesai; penilaian final #37 tetap menunggu bahan bersama Alif.
- [x] Verifikasi akhir tindak lanjut — Fajri — 2026-12-13: 43 tes lolos di workspace dan checkout Git terpisah; hash config/log/data ternormalisasi cocok lintas checkout. Manifest, suite, lima output tiap adapter, langkah akhir 894, serta seluruh 19 file tiap arsip diperiksa. Model/checkpoint tidak masuk Git. Issue final bersama #37 tetap menunggu bahan Alif; 10 skor eksploratif Fajri sudah disetujui.
- [x] Cadangan penuh baru — Fajri — 2026-12-13: replikasi konfigurasi v1 selesai 894 langkah/2 epoch. Arsip 229.302.807 byte dalam 3 potongan tersimpan di Drive; ukuran/SHA-256 dan reader privat Haikal, Alif, Taura terverifikasi. Restore lokal dan 19 file cocok sumber. Manifest: `reports/training_logs/backup_llama32-3b-r16-replikasi.json`. Adapter historis tetap belum ditemukan; ini cadangan run baru, bukan checkpoint asli v1.
- [x] Eksperimen pembanding #28 — Fajri — 2026-12-13: Qwen2.5 0.5B selesai 894 langkah/2 epoch, uji 3 tema + 2 sampiran dan kurva tersedia. Kedua adapter baru 0/5 valid; kandidat historis dipertahankan. Tabel: `reports/metrics/perbandingan_adapter_fajri.md`. Cadangan Qwen privat juga diverifikasi dan dipulihkan (19 file).
- [x] Catatan/skor 10 sampel eksploratif dari draft AI sudah ditinjau dan disetujui Fajri (13 Desember 2026); provenance dan persetujuan dicatat. Penilaian final base/ft #37 tetap menunggu bahan Alif.
- [x] Rapikan bagian Fajri di Bab 3: handoff ke Haikal selesai, Python/WSL menjadi jalur utama, kontribusi Fajri serta troubleshooting training ditulis berdasarkan bukti.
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
| #28 | Done, Qwen2.5 0.5B penuh + lima uji adapter + perbandingan replikasi Llama tersedia (13 Desember 2026) |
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

## Deployment & demo Anggota 3 (2026-12-16)

Bukti di branch `deploy/ollama-gradio-demo`. Rinciannya ada di tutorial Bab 4–5 dan `deploy/README.md`.
- [x] GGUF v1 dari handoff: 64/64 file lengkap; `restore_gguf` melaporkan SHA-256 kedua shard cocok.
- [x] `make_modelfile` mendukung GGUF terpecah (`FROM` = folder shard) dan diberi tes. Model `pantun-llama32` dibuat dan dijalankan; screenshot di `reports/figures/deploy_ollama_ft_run.png`.
- [x] UI Gradio sebelum vs sesudah: dua mode, lencana `rules.py`, prompt dari `prompts.py`, parameter generasi sama dengan `eval/generate.py`, pesan error jelas, peringatan jika model mengulang sampiran.
- [x] Waktu respons (`reports/metrics/latensi_*.json`, n=10, setelah satu panggilan pemanasan yang dikecualikan dari rata-rata): base GPU rata-rata 3,12 dtk, base CPU 5,23 dtk, ft F16 3,68 dtk (16%/84% CPU/GPU).
- [x] Skenario demo 8 tema + 5 sampiran (`reports/eval/skenario_demo.md`): ft 3/13 valid, base 1/13. Valid milik base ternyata false positive karena sampiran diulang. Ini sampel pemilihan demo, bukan evaluasi.
- [x] Bab 4–5 tutorial dan baris Troubleshooting 8–8c. `pytest`: 55 passed.
- [ ] Q4_K_M: `ollama create -q` ditolak untuk impor GGUF; belum dicoba dengan llama.cpp.
- [x] (Opsional) LM Studio 0.4.31: GGUF F16 yang sama diimpor dengan hard link, dimuat dalam 56 dtk (runtime cuda12), dan diuji lewat `pantun.deploy.uji_lmstudio` (6 prompt skenario, 2/6 valid). Tutorial Bab 4.6; `reports/eval/lmstudio_uji.jsonl` — Anggota 3 — 2026-12-16
- [x] Review silang #47 bagian Haikal: Bab 2 diikuti dari clone bersih di Windows (venv baru, 40 tes lolos di `main`). Output pipeline identik dengan data ter-commit (hash Git sama) dan semua angka Bab 2 cocok. Temuan untuk Anggota 1: perintah `git clone <url-repo>`/`cd pantun-generator` di Bab 2.1 dan README belum bisa diikuti apa adanya. Bab 3 tidak bisa diikuti karena WSL/GPU Linux tidak tersedia — Anggota 3 — 2026-12-16
- [x] Video demo cadangan direkam dan diunggah ke Google Drive: https://drive.google.com/file/d/1hXlkX6CcUzMDJQVe1xUS9VCadBQi_8rk/view?usp=sharing (#43; slide tetap bagian Anggota 4) — Anggota 3 — 2026-12-16
- [x] Slide bagian Deployment & Demo (11 slide, dengan catatan pembicara) diekspor ke PPTX dan diunggah ke Google Drive: https://docs.google.com/presentation/d/1n0i5Hdmfkg2NVKP9dhH8XGtd0bU4pLxZ/edit?usp=sharing. Siap digabung Anggota 4 ke deck utama (#43) — Anggota 3 — 2026-12-16
- Tindak lanjut Fajri 16 Desember: kasus parser tersebut sudah diperbaiki pada branch `train/tindaklanjut-fajri`; bukti replay terpisah di `reports/eval/review_sampiran_fajri.json`. Angka demo di atas adalah bukti historis sebelum koreksi. Untuk score final, Alif perlu memakai versi parser terkoreksi dan meneruskan sampiran input.
- [x] Perbaikan parser Fajri (`7b7109a`, `9f1dd81`) diambil ke branch deploy lewat fast-forward; `pytest` 65 passed. Uji ulang di UI sungguhan dengan sampiran `uji-smp-003` (generasi baru, seed 42): base kini tidak valid karena isi asli yang diambil dan peringatan tampil; ft tidak berubah. Screenshot: `reports/figures/demo_sampiran_diulang_setelah_fix.png` — Anggota 3 — 2026-12-16
- [x] Skenario demo #42 dilengkapi dengan batch kedua (`reports/eval/skenario_demo_2.md`: kandidat baru, dijalankan sekali; ft 3/15, base 0/15). Total ft 6/28 dan base 0/28 setelah koreksi parser. Skenario final: 3 tema + 2 sampiran yang lolos aturan otomatis, dengan catatan makna yang jujur, ditambah contoh gagal tema nasihat (tutorial Bab 5.1) — Anggota 3 — 2026-12-16
- [x] Evaluasi resmi 100 prompt (#10, #36) dijalankan di laptop Haikal atas permintaan grup — Haikal — 2026-12-17 — `main` `88685d7`, Ollama 0.40.22, seed 42; `generate --tag base` 252 dtk, `--tag ft` 363 dtk, lalu `score`. 100/100 per model, 0 kosong/error. Valid base 5% vs ft 23% (tema 8% vs 22%, sampiran 2% vs 24%); base Q4_K_M vs ft F16. Manifest dan metrik di-commit (`reports/eval/manifest_*.json`, `reports/metrics/eval_*.json`, `perbandingan.md`); output mentah + `penilaian_manual.csv` dikirim ke grup (zip). Bukti dan checksum: komentar #36. Status #10/#36 tetap milik Alif.
