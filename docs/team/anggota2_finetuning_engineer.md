# Anggota 2 — ML / Fine-Tuning Engineer

**Nama:** Muhammad Fajri (103012300062) · **Bobot rubrik terkait:** Proses Fine-Tuning & Teknis AI (25%)

## Tanggung jawab
Melatih model dengan QLoRA (Unsloth) di Colab, memantau loss, memilih hyperparameter dengan alasan yang jelas,
dan menghasilkan file GGUF untuk Anggota 3.

## File yang kamu miliki
| File | Isi |
|---|---|
| `configs/train.yaml` | model dasar, LoRA, hyperparameter |
| `src/pantun/train/*.py` | train_unsloth, plot_loss, coba_lora, export_gguf |
| `notebooks/finetune_colab.ipynb` | pemanggil di Colab (tanpa logika) |
| `requirements-train.txt` | dependensi GPU |
| `reports/training_logs/`, `reports/figures/kurva_loss.png` | bukti training |

## Kontrak serah terima
- **Dari Anggota 1:** `data/processed/train.jsonl`, `val.jsonl`.
- **Ke Anggota 3:** file `models/gguf/<eksperimen>/*.gguf` (via folder Google Drive bersama) + nama `chat_template` yang dipakai.
- **Ke Anggota 4:** `log_history.json`, `kurva_loss.png`, tabel eksperimen di `docs/03_DECISIONS.md`.

## Checklist
**Minggu 1**
- [ ] Notebook Colab jalan: clone → install → `train_unsloth --maks-langkah 30` tanpa error
- [ ] Catat versi unsloth/trl/transformers yang terpasang (`pip list | grep -E "unsloth|trl|transformers"`)

**Minggu 2**
- [ ] Training penuh eksperimen #1 (config default), simpan ke Drive
- [ ] `plot_loss` → pastikan loss turun wajar dan val loss tidak naik di akhir
- [ ] `coba_lora` untuk 3 tema + 2 sampiran, simpan output untuk perbandingan
- [ ] Isi tabel eksperimen di `docs/03_DECISIONS.md`

**Minggu 3**
- [ ] Eksperimen #2 (ubah SATU variabel: r=32, atau lr=1e-4, atau epoch=3). Bandingkan val loss dan % rima valid
- [ ] (Opsional) Eksperimen pembanding dengan model lain (Gemma 2 9B / Qwen 2.5 7B); ingat ganti `chat_template` + penanda
- [ ] Pilih model terbaik dan jelaskan alasannya → `export_gguf` → serahkan ke Anggota 3
- [ ] Tulis bab **3. Fine-Tuning** di tutorial

## Panduan hyperparameter (titik awal)
| Parameter | Nilai | Alasan |
|---|---|---|
| r / alpha | 16 / 16 | Tugas sempit (gaya & format), rank kecil sudah cukup |
| learning_rate | 2e-4 | Standar QLoRA; turunkan ke 1e-4 jika loss naik-turun tajam |
| epochs | 2 | ~8K contoh; lebih banyak epoch berisiko menghafal (cek metrik `orisinal`) |
| max_seq_length | 256 | Pantun + prompt < 150 token |
| batch efektif | 8 × 2 = 16 | Muat di T4 |

Tanda bahaya: val loss naik sementara train loss terus turun (overfitting), atau loss di bawah ~0.5 (kemungkinan menghafal).

## Isi wajib bab tutorial kamu
- Kenapa memilih QLoRA dan model ini (VRAM, kecepatan)
- Langkah Colab dengan screenshot (pilih GPU, instalasi, output training)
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
> Ini output error/log dari Colab: [tempel]. Bantu aku memperbaikinya."
