# AGENTS.md — Panduan untuk AI Agent

File ini dibaca oleh AI coding agent (Claude Code, Codex, Cursor, Copilot, dll.)
sebelum membantu proyek ini. Manusia juga boleh membacanya; isinya adalah aturan main repo.

## Proyek ini apa?

Tugas kelompok mata kuliah: **fine-tuning Local LLM untuk membuat pantun Indonesia**
(4 baris, rima a-b-a-b, 8–12 suku kata per baris). Model dilatih dengan QLoRA (Unsloth)
di Colab, diekspor ke GGUF, dijalankan lokal dengan Ollama, lalu didemokan dengan Gradio
dalam tampilan **sebelum vs sesudah fine-tuning**. Hasil akhirnya adalah **tutorial yang bisa direplikasi**.

Dua mode:
- `tema`: "Buatkan satu pantun bertema X" → 4 baris pantun.
- `sampiran`: 2 baris sampiran dari pengguna → model menulis 2 baris isi.

## Urutan baca di awal sesi

1. File ini.
2. `docs/00_PROJECT_BRIEF.md`: tugas dan rubrik penilaian (apa yang dinilai dosen).
3. `docs/04_PROGRESS.md`: posisi proyek sekarang dan apa yang belum selesai.
4. Jika kamu membantu anggota tertentu: `docs/team/anggotaN_*.md` milik anggota itu.
5. Sesuai kebutuhan: `docs/01_ARCHITECTURE.md`, `docs/02_DATA_SPEC.md`, `docs/03_DECISIONS.md`.

Kalau pengguna tidak menyebut dirinya anggota ke berapa, tanyakan sebelum mengubah file milik orang lain.

## Peta repo

```
configs/            Semua angka & pengaturan (YAML). Ubah di sini, bukan di kode.
  data.yaml         sumber data, aturan pembersihan, kata kunci tema, rasio split
  train.yaml        model dasar, LoRA, hyperparameter training
  eval.yaml         nama model Ollama, parameter generasi, Modelfile
src/pantun/         Paket Python (semua logika ada di sini)
  rules.py          ★ pengecek pantun (rima, suku kata, 4 baris). Dipakai di semua tahap.
  prompts.py        ★ SATU-SATUNYA sumber format prompt (training = inferensi = demo)
  paths.py          lokasi folder + load_config + baca/tulis jsonl
  data/             download → clean → label_tema → build_jsonl → analyze
  train/            train_unsloth → plot_loss → coba_lora → export_gguf   (butuh GPU)
  eval/             ollama_client, generate (base/ft) → score
  deploy/           make_modelfile (GGUF + SYSTEM prompt → deploy/Modelfile)
  app/              gradio_app (demo berdampingan)
notebooks/          finetune_colab.ipynb: hanya memanggil modul src/, tanpa logika
tests/              pytest, tanpa GPU dan tanpa internet
data/               raw/ & interim/ (di-ignore), processed/ & eval/ (di-commit)
models/             adapter LoRA & GGUF (di-ignore, terlalu besar untuk Git)
reports/            figures/, metrics/, training_logs/, eval/  → bahan laporan
deploy/             Modelfile (hasil generate) + README cara deploy
tutorial/           TUTORIAL.md = deliverable utama untuk dosen
docs/               brief, arsitektur, spesifikasi data, log keputusan, progres, jobdesc
```

## Kontrak antar tahap (jangan dilanggar)

| Tahap | Input | Output | Pemilik |
|---|---|---|---|
| clean | `data/raw/sampiran.txt` | `data/interim/pantun_bersih.jsonl` | Anggota 1 |
| label_tema | `pantun_bersih.jsonl` | `data/interim/pantun_bertema.jsonl` | Anggota 1 |
| build_jsonl | `pantun_bertema.jsonl` | `data/processed/{train,val,test}.jsonl`, `data/eval/prompts_uji.jsonl` | Anggota 1 |
| train | `data/processed/train.jsonl`, `val.jsonl` | `models/lora/<eksperimen>/`, `reports/training_logs/log_history.json` | Anggota 2 |
| export | `models/lora/<eksperimen>/` | `models/gguf/<eksperimen>/*.gguf` | Anggota 2 |
| deploy | `*.gguf` | `deploy/Modelfile`, model Ollama `pantun-llama32` | Anggota 3 |
| eval | `prompts_uji.jsonl` + model Ollama | `reports/eval/output_{base,ft}.jsonl`, `reports/metrics/*` | Anggota 4 |

Skema lengkap tiap file ada di `docs/02_DATA_SPEC.md`. Jika skema berubah, perbarui dokumen
itu dan semua tahap sesudahnya di commit yang sama.

## Aturan emas

1. **Prompt hanya di `prompts.py`.** Jangan menulis teks prompt di file lain. Kalau prompt
   diubah setelah training, model harus di-training ulang; catat di `docs/03_DECISIONS.md`.
2. **Aturan pantun hanya di `rules.py`.** Evaluasi, pembersihan, dan UI memakai fungsi yang sama.
3. **Angka di `configs/*.yaml`**, bukan di kode. Path dari `pantun.paths`, bukan string hardcode.
4. **Logika di `src/`, bukan di notebook.** Notebook hanya memanggil `python -m pantun....`.
5. **Impor berat (unsloth, torch, trl, datasets) hanya di dalam `main()`** modul `train/`,
   supaya modul lain dan `pytest` tetap jalan di laptop tanpa GPU.
6. **Jangan ubah `data/raw/`.** Semua pembersihan lewat `clean.py`, agar bisa direplikasi.
7. **Jalankan `python -m pytest -q` sebelum commit.** Tambahkan tes untuk fungsi baru di `rules`, `prompts`, atau `data`.
8. **Jangan commit** `models/`, file `.gguf`, token, atau `.env`.
9. **Setiap keputusan penting** (ganti model, ubah hyperparameter, ubah aturan filter)
   → satu entri di `docs/03_DECISIONS.md`. Setiap tugas selesai → centang di `docs/04_PROGRESS.md`.
10. Bahasa: dokumentasi, komentar, nama fungsi, dan pesan CLI dalam **bahasa Indonesia**.

## Perintah

```bash
# Laptop (tanpa GPU)
pip install -r requirements.txt && pip install -e .
python -m pytest -q                         # tes
python -m pantun.data.download              # lalu clean, label_tema, build_jsonl, analyze
python -m pantun.deploy.make_modelfile      # setelah ada .gguf di models/gguf/
ollama create pantun-llama32 -f deploy/Modelfile
python -m pantun.eval.generate --tag base   # lalu --tag ft
python -m pantun.eval.score
python -m pantun.app.gradio_app

# Colab (GPU): lihat notebooks/finetune_colab.ipynb
python -m pantun.train.train_unsloth --maks-langkah 30   # uji coba
python -m pantun.train.train_unsloth
python -m pantun.train.plot_loss
python -m pantun.train.export_gguf
```
`make data`, `make test`, dll. tersedia di `Makefile` (pengguna Windows: jalankan perintahnya langsung).

## Lingkungan

- Laptop anggota: Windows/macOS/Linux, Python ≥ 3.10, Ollama. Umumnya **tidak ada GPU NVIDIA**.
- Training: Google Colab T4 (16 GB VRAM). Sesi bisa putus, jadi simpan hasil ke Google Drive.
- Agent **tidak bisa** menjalankan training atau Ollama di sandbox-nya sendiri. Untuk tahap itu,
  tulis kodenya, uji bagian yang bisa diuji, lalu minta pengguna menjalankan dan menempelkan outputnya.

## Definisi "selesai" untuk sebuah perubahan

- [ ] `pytest` lolos
- [ ] Config/skema baru terdokumentasi (`configs/*.yaml` diberi komentar, `docs/02_DATA_SPEC.md` diperbarui)
- [ ] Bagian tutorial terkait di `tutorial/TUTORIAL.md` diperbarui (perintah, screenshot, error yang ditemui)
- [ ] `docs/04_PROGRESS.md` diperbarui

## Hal yang sering salah (cek dulu kalau ada error)

- Template chat Unsloth (`train.yaml: chat_template`) dan template Ollama (`eval.yaml: modelfile.template`)
  harus dari keluarga model yang sama dengan `model.base`. Ganti model = ganti keduanya + `penanda_user/asisten`.
- Nama argumen TRL berubah antar versi; `train_unsloth.py` sudah menyaringnya otomatis. Jangan menghapus penyaring itu.
- Data Sampiran asli huruf kecil semua, tanpa tanda baca, dan kata ulang tanpa tanda hubung ("hatihati").
  `clean.py` sudah memperbaikinya; jangan diproses dua kali.
- `rules.py` menghitung rima dari ejaan, jadi hasilnya perkiraan. Keterbatasan ini harus disebut di laporan; jangan diklaim sempurna.
