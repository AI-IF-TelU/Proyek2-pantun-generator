# deploy/ — Menjalankan model secara lokal

Pemilik: Anggota 3. File `Modelfile` di folder ini **dibuat otomatis** oleh
`python -m pantun.deploy.make_modelfile`; jangan diedit manual.
Semua langkah di bawah sudah dijalankan pada 15–16 Desember 2026 di laptop uji (lihat bagian akhir).

## 0. Handoff bobot dari Anggota 2
Kandidat `llama32-3b-r16-v1` (GGUF F16, dua shard, 63 potongan) dibagikan privat lewat Drive.
Tautan, ukuran, dan SHA-256 ada di [GGUF_HANDOFF.json](GGUF_HANDOFF.json); riwayat serah terima di
[HANDOFF_ANGGOTA3.md](HANDOFF_ANGGOTA3.md).

1. Buka drive.google.com → **Dibagikan kepada saya** dengan akun penerima, cari `model-f16`,
   pilih semua potongan, **Download**. Drive mengirim beberapa zip (±1,6 GB per zip).
2. Ekstrak semua `model-f16-*.partXX` ke satu folder **di dalam `models/`** (di-ignore Git),
   mis. `models/handoff_parts/`. Jangan menaruh zip/potongan di root repo.
3. Satukan dan verifikasi (memeriksa SHA-256 setiap potongan dan kedua shard, ±2 menit):
```bash
python -m pantun.deploy.restore_gguf --bagian models/handoff_parts
# [ok] SHA-256 cocok: models/gguf/llama32-3b-r16-v1/model-f16-00001-of-00002.gguf
# [ok] SHA-256 cocok: models/gguf/llama32-3b-r16-v1/model-f16-00002-of-00002.gguf
```
Siapkan ±20 GB ruang kosong (zip 5 GB + potongan 6,4 GB + shard 6,4 GB + salinan Ollama 6,4 GB).
Setelah shard terverifikasi, zip dan potongan boleh dihapus.

## 1. Pasang Ollama
Unduh dari https://ollama.com/download (Windows: `winget install Ollama.Ollama`), lalu buka
**terminal baru** (PATH baru tidak terbaca di terminal lama) dan cek:
```bash
ollama --version        # diuji: 0.40.22
```
Jika drive C: sempit, pindahkan penyimpanan model **sebelum** mengunduh model:
```powershell
[Environment]::SetEnvironmentVariable('OLLAMA_MODELS','D:\OllamaModels','User')
# lalu keluar dari Ollama (ikon tray → Quit) dan buka lagi
```

## 2. Model dasar (pembanding "sebelum")
```bash
ollama pull llama3.2:3b
ollama run --verbose llama3.2:3b "Buatkan satu pantun bertema persahabatan."
```

## 3. Model hasil fine-tuning ("sesudah")
```bash
python -m pantun.deploy.make_modelfile          # FROM ../models/gguf/llama32-3b-r16-v1
ollama create pantun-llama32 -f deploy/Modelfile
ollama run --verbose pantun-llama32 "Buatkan satu pantun bertema persahabatan."
```
Isi Modelfile:
- `FROM` — untuk GGUF terpecah, **folder** berisi semua shard (lihat Masalah umum).
- `TEMPLATE` — format chat keluarga `llama3` dari `configs/eval.yaml: modelfile.template`.
- `SYSTEM` — `SYSTEM_PROMPT` dari `src/pantun/prompts.py`, sama dengan saat training.
- `PARAMETER` — token stop keluarga template + `modelfile.parameter` di `configs/eval.yaml`.

Catatan Ollama 0.40.22: karena GGUF hasil ekspor Unsloth membawa chat template sendiri,
`ollama show pantun-llama32` menulis `template source gguf_chat_template` dan memakai template
tertanam itu (Jinja `llama-3.1` dari Unsloth, sama dengan saat training) alih-alih `TEMPLATE` di
Modelfile. `SYSTEM` dan `PARAMETER` tetap dipakai. Periksa dengan
`ollama show pantun-llama32 --template` / `--system` / `--parameters`.

## 4. UI demo
```bash
python -m pantun.app.gradio_app          # http://127.0.0.1:7860
python -m pantun.app.gradio_app --share  # link publik sementara untuk presentasi
```
UI memakai `prompts.py` untuk prompt dan `rules.py` untuk lencana, dengan parameter generasi
yang sama untuk kedua model (`configs/eval.yaml: generasi`). Model kiri/kanan bisa dipilih dari
daftar model Ollama; tombol **Periksa Ollama** menampilkan model yang tersedia.

## 5. Ukur waktu respons dan siapkan skenario demo
```bash
python -m pantun.deploy.ukur_latensi --model llama3.2:3b          # GPU (default Ollama)
python -m pantun.deploy.ukur_latensi --model llama3.2:3b --cpu    # paksa CPU
python -m pantun.deploy.ukur_latensi --model pantun-llama32
python -m pantun.deploy.skenario_demo --tema 8 --sampiran 5       # semua hasil disimpan apa adanya
python -m pantun.deploy.skenario_demo --lewati-tema 8 --tema 5 --lewati-sampiran 5 --sampiran 10 --nama skenario_demo_2
```
Hasil: `reports/metrics/latensi_*.json`, `reports/eval/skenario_demo{,_2}.{jsonl,md}`.

## Masalah umum (yang benar-benar ditemui ditandai ✔)
| Gejala | Penyebab & solusi |
|---|---|
| ✔ `ollama: The term 'ollama' is not recognized` tepat setelah instalasi | Terminal lama belum membaca PATH baru. Buka terminal baru (atau muat ulang `$env:Path`). |
| ✔ `Error: invalid split GGUF: split GGUF "model-f16-00001-of-00002.gguf" has 1 shards, expected 2` | `ollama create` hanya menyalin file yang disebut di `FROM`. Tulis `FROM` sebagai folder berisi kedua shard; `make_modelfile` melakukannya otomatis. |
| ✔ Drive: `403 … Anda tidak memiliki akses` pada tautan unduh langsung, atau rclone `Error 403: rate_limit_exceeded` | Tautan unduh langsung tidak memakai sesi akun penerima dan klien OAuth bersama rclone sedang dibatasi Google. Unduh dari **Dibagikan kepada saya** di browser yang login dengan akun penerima. |
| ✔ Model ft tidak muat penuh di GPU 8 GB (`ollama ps`: `16%/84% CPU/GPU`) | F16 3B = 6,4 GB bobot. Tetap berjalan, tetapi berganti model memicu muat ulang (UI: 48–88 dtk per panggilan ft). Lakukan satu prompt pemanasan sebelum demo. |
| ✔ `ollama create … -q q4_K_M`: `Error: create-time quantization is only supported for safetensors imports` | Ollama 0.40.22 tidak mengkuantisasi GGUF saat impor. Kuantisasi dengan `llama-quantize` (llama.cpp) sebelum impor, lalu evaluasi ulang; demo resmi tetap F16. |
| ✔ UI menandai "Model mengulang sampiran sebagai isi" | Model (umumnya model dasar) menulis ulang sampiran; `parse_output` mengambilnya sebagai isi sehingga status valid tidak bermakna. Lihat tutorial Bab 5.3. |
| Output berisi token aneh (`<|eot_id|>`, `<|im_start|>`) atau tidak berhenti | `modelfile.template` di `configs/eval.yaml` tidak sesuai keluarga model. Llama → `llama3`, Gemma → `gemma2`, Qwen → `chatml` |
| `model 'pantun-llama32' not found` (UI: "Model … belum ada di Ollama") | Belum `ollama create`, atau nama di `configs/eval.yaml: models.ft` berbeda |
| `connection refused` ke port 11434 (UI: "Ollama tidak bisa dihubungi") | Ollama belum berjalan: buka aplikasinya atau jalankan `ollama serve` |
| Port 7860 dipakai | `python -m pantun.app.gradio_app --port 7861` |

## Lingkungan uji (15–16 Desember 2026, Anggota 3)
Windows 11 Pro 10.0.26100 · Intel Core i5-12400F (6 core/12 thread) · RAM 15,8 GB ·
NVIDIA GeForce RTX 5060 8 GB (driver 616.92) · Ollama 0.40.22 · Python 3.12.10 · Gradio 6.33.1.
Angka latensi ada di `reports/metrics/latensi_*.json` dan Bab 4–5 tutorial.
