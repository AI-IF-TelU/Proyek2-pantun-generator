# Anggota 2 — ML / Fine-Tuning Engineer

**Nama:** Muhammad Fajri (103012300062) · **Bobot rubrik terkait:** Proses Fine-Tuning & Teknis AI (25%)

## Tanggung jawab
Melatih model dengan QLoRA (Unsloth) di VS Code/WSL Linux GPU, memantau loss, memilih hyperparameter dengan alasan yang jelas,
dan menghasilkan file GGUF untuk Anggota 3.

## File yang kamu miliki
| File | Isi |
|---|---|
| `configs/train.yaml` | model dasar, LoRA, hyperparameter |
| `src/pantun/train/*.py` | train_unsloth, plot_loss, coba_lora, export_gguf |
| `notebooks/finetune_vscode.ipynb`, `.vscode/launch.json` | pemanggil Python lokal bersama (tanpa logika training) |
| `requirements-train.txt` | dependensi GPU |
| `reports/training_logs/`, `reports/figures/kurva_loss.png` | bukti training |

## Kontrak serah terima
- **Dari Anggota 1:** `data/processed/train.jsonl`, `val.jsonl`.
- **Ke Anggota 3:** file `models/gguf/<eksperimen>/*.gguf` (via folder Google Drive bersama) + nama `chat_template` yang dipakai.
- **Ke Anggota 4:** `log_history.json`, `kurva_loss.png`, tabel eksperimen di `docs/03_DECISIONS.md`.

## Checklist
**Minggu 1**
- [x] Notebook VS Code/WSL: perintah smoke 30 langkah berhasil (455 detik); log_history_smoke.json; Colab alternatif.
- [x] Catat versi runtime VS Code/WSL aktual: `reports/training_logs/runtime_wsl_vscode.json` dan snapshot paket; issue #6

**Minggu 2**
- [x] Training penuh eksperimen #1 (config default) selesai di WSL; log tersimpan di `reports/training_logs/log_history.json`
- [x] Cadangkan adapter/checkpoint penuh run replikasi konfigurasi #1 (894 langkah/2 epoch) ke Drive privat tim; checksum dan restore 19 file terverifikasi. Manifest `reports/training_logs/backup_llama32-3b-r16-replikasi.json`. Checkpoint historis #1 belum ditemukan; cadangan ini run baru, bukan bobot asli GGUF lama.
- [x] `plot_loss` → simpan kurva v1 (`reports/figures/kurva_loss_v1.png`)
- [x] `coba_lora` untuk 3 tema + 2 sampiran; output tersimpan untuk perbandingan di `reports/eval/`
- [x] Isi tabel eksperimen di `docs/03_DECISIONS.md`

**Minggu 3**
- [x] Eksperimen #2 (mengubah satu variabel: LR 1e-4); bandingkan val loss dan validitas pada 5 prompt eksploratif
- [x] (Opsional) Pembanding Qwen2.5 0.5B agar muat GPU 6 GB: 894 langkah/2 epoch, template dan penanda sesuai Qwen, lima prompt bersama, tabel/kurva dan cadangan terverifikasi. Lihat `reports/metrics/perbandingan_adapter_fajri.md` (#28).
- [x] Pilih kandidat sementara v1 dan catat alasan/perbandingannya di `docs/03_DECISIONS.md`
- [x] Ekspor dan validasi GGUF F16 v1 (dua shard; Q4_K_M gagal di WSL)
- [x] Serahkan GGUF kepada Anggota 3: 64 file mendapat akses reader privat, checksum potongan/shard cocok, Gmail terkirim; deploy/HANDOFF_ANGGOTA3.md (#29).
- [x] Tulis bab **3. Fine-Tuning** di tutorial (hasil WSL dan status Colab dibedakan)
- [x] Review balik handoff Haikal (16 Desember): sinkronkan deployment terbaru, koreksi parsing sampiran bersama tanpa mengubah prompt training, uji regresi dan replay output demo. Lihat `reports/eval/REVIEW_HANDOFF_FAJRI.md`.
- [x] Review silang tambahan Bab 6 Alif, selain Bab 2 (24 Desember): pemeriksaan ulang metrik 200 pantun, template 400 slot penilai dan koreksi status hasil tutorial; `reports/eval/REVIEW_BAB6_FAJRI.md`.
- [ ] Penilaian resmi Fajri atas 100 pasangan: draf AI selesai, menunggu tinjauan/persetujuan manusia untuk #37; `reports/eval/draft_penilaian_resmi_fajri.md`.

## Panduan hyperparameter (titik awal)
| Parameter | Nilai | Alasan |
|---|---|---|
| r / alpha | 16 / 16 | Tugas sempit (gaya & format), rank kecil sudah cukup |
| learning_rate | 2e-4 | Standar QLoRA; turunkan ke 1e-4 jika loss naik-turun tajam |
| epochs | 2 | ~8K contoh; lebih banyak epoch berisiko menghafal (cek metrik `orisinal`) |
| max_seq_length | 256 | Pantun + prompt < 150 token |
| batch efektif | 1 × 16 = 16 (Llama); 4 × 4 = 16 (Qwen pembanding) | Setelan aktual GPU lokal 6 GB; lihat config tiap eksperimen |

Tanda bahaya: val loss naik sementara train loss terus turun (overfitting), atau loss di bawah ~0.5 (kemungkinan menghafal).

## Isi wajib bab tutorial kamu
- Kenapa memilih QLoRA dan model ini (VRAM, kecepatan)
- Langkah VS Code/WSL dengan screenshot (pilih interpreter GPU, instalasi, output training)
- Penjelasan setiap hyperparameter di `train.yaml`
- **Kurva loss** dan interpretasinya
- Tabel perbandingan eksperimen
- Proses ekspor GGUF dan ukuran file sebelum/sesudah kuantisasi
- Error yang ditemui (OOM, versi library, sesi Colab putus) beserta solusinya

## Pertanyaan yang harus bisa kamu jawab saat presentasi
- Apa beda LoRA dan QLoRA? Apa arti r dan alpha?
- Kenapa loss hanya dihitung pada jawaban (`train_on_responses_only`)?
- Bagaimana kamu tahu model tidak overfitting?

## Prompt awal untuk AI agent
> "Aku Anggota 2 (Fine-Tuning Engineer). Baca AGENTS.md, configs/train.yaml, dan docs/team/anggota2_finetuning_engineer.md.
> Ini output error/log dari VS Code/WSL: [tempel]. Bantu aku memperbaikinya."
