# Handoff kandidat Anggota 2

File model privat beserta tautan unduh dan checksum tersedia melalui
[petunjuk Anggota 3](HANDOFF_ANGGOTA3.md) dan [manifest](GGUF_HANDOFF.json).
Gunakan `python -m pantun.deploy.restore_gguf --bagian <folder-unduhan>` untuk
menyatukan potongan sebelum melanjutkan deployment berikutnya.

# deploy/ — Menjalankan model secara lokal

Pemilik: Anggota 3. File `Modelfile` di folder ini **dibuat otomatis**, jangan diedit manual.

## 1. Pasang Ollama
Unduh dari https://ollama.com/download, lalu cek di terminal:
```bash
ollama --version
```

## 2. Model dasar (pembanding "sebelum")
```bash
ollama pull llama3.2:3b
ollama run llama3.2:3b "Buatkan satu pantun bertema persahabatan."
```

## 3. Model hasil fine-tuning ("sesudah")
1. Unduh file `.gguf` dari Drive kelompok: `[link Drive]`
2. Taruh di `models/gguf/<nama_eksperimen>/` (contoh: `models/gguf/llama32-3b-r16-v1/unsloth.Q4_K_M.gguf`)
3. Buat Modelfile dan daftarkan ke Ollama:
```bash
python -m pantun.deploy.make_modelfile
ollama create pantun-llama32 -f deploy/Modelfile
ollama run pantun-llama32 "Buatkan satu pantun bertema persahabatan."
```

## 4. UI demo
```bash
python -m pantun.app.gradio_app          # http://127.0.0.1:7860
python -m pantun.app.gradio_app --share  # link publik sementara untuk presentasi
```

## Masalah umum
| Gejala | Penyebab & solusi |
|---|---|
| Output berisi token aneh (`<|eot_id|>`, `<|im_start|>`) atau tidak berhenti | `modelfile.template` di `configs/eval.yaml` tidak sesuai keluarga model. Llama → `llama3`, Gemma → `gemma2`, Qwen → `chatml` |
| `model 'pantun-llama32' not found` | Belum `ollama create`, atau nama di `configs/eval.yaml: models.ft` berbeda |
| `connection refused` ke port 11434 | Ollama belum berjalan: buka aplikasinya atau jalankan `ollama serve` |
| Respons sangat lambat | Laptop tanpa GPU: wajar 5–20 detik. Tutup aplikasi lain, atau pakai kuantisasi lebih kecil |
| Port 7860 dipakai | `python -m pantun.app.gradio_app --port 7861` |
