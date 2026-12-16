# Anggota 3 — Deployment & Integration Specialist

**Nama:** Muchammad Izza Haikal Rochman (103012300092) · **Bobot rubrik terkait:** Deployment & Demo Sistem (20%)

## Tanggung jawab
Menjalankan model hasil fine-tuning secara lokal di Ollama, membangun UI demo Gradio yang menampilkan
sebelum vs sesudah fine-tuning, dan memimpin demo saat presentasi.

## File yang kamu miliki
| File | Isi |
|---|---|
| `src/pantun/deploy/make_modelfile.py` | GGUF + SYSTEM prompt → `deploy/Modelfile` |
| `deploy/` | Modelfile, README cara deploy, link unduh GGUF |
| `src/pantun/app/gradio_app.py` | UI demo |
| `configs/eval.yaml` → bagian `models` & `modelfile` | nama model Ollama, template |

## Kontrak serah terima
- **Dari Anggota 2:** file `.gguf` + nama keluarga template (llama3/gemma2/chatml).
- **Ke Anggota 4:** model Ollama `pantun-llama32` yang siap dipakai `generate --tag ft`, dan screenshot UI.

## Checklist
**Minggu 1**
- [x] Pasang Ollama, `ollama pull llama3.2:3b`, `ollama run llama3.2:3b` lalu minta pantun → screenshot (bukti "sebelum")
- [x] `pip install -r requirements.txt`, jalankan `python -m pantun.app.gradio_app` (kolom ft akan error, itu wajar)

**Minggu 2**
- [x] Rapikan UI: contoh input siap klik, tampilan rapi, pesan error yang jelas
- [x] Ukur waktu respons model dasar di laptop (CPU vs GPU, jika ada)

**Minggu 3**
- [x] Terima GGUF → taruh di `models/gguf/<eksperimen>/` → `python -m pantun.deploy.make_modelfile`
- [x] `ollama create pantun-llama32 -f deploy/Modelfile` → `ollama run pantun-llama32` → screenshot
- [x] UI menampilkan base vs ft dengan lencana rima
- [x] (Opsional) Coba juga di LM Studio sebagai alternatif, dokumentasikan — 2026-12-16, tutorial Bab 4.6; 2/6 valid, teks berbeda dari Ollama walau seed sama
- [x] Tulis bab **4. Deployment Lokal** dan **5. Demo** di tutorial

**Minggu 4**
- [x] Siapkan skenario demo: 3 tema + 2 sampiran yang hasilnya bagus DAN 1 contoh kegagalan (jujur lebih dihargai) — tutorial Bab 5.1–5.3; dua batch (28 kandidat): 3 tema + 2 sampiran lolos aturan otomatis (makna dicatat jujur) + contoh gagal tema nasihat
- [x] Rekam video demo (cadangan kalau demo langsung gagal) — 2026-12-16, [Google Drive](https://drive.google.com/file/d/1hXlkX6CcUzMDJQVe1xUS9VCadBQi_8rk/view?usp=sharing)
- [x] Slide bagian Deployment & Demo untuk presentasi — 2026-12-16, [Google Drive](https://docs.google.com/presentation/d/1n0i5Hdmfkg2NVKP9dhH8XGtd0bU4pLxZ/edit?usp=sharing); digabung Anggota 4 ke deck utama

## Isi wajib bab tutorial kamu
- Instalasi Ollama (Windows/macOS/Linux) dengan screenshot
- Penjelasan isi Modelfile (FROM, TEMPLATE, SYSTEM, PARAMETER)
- Perintah `ollama create` / `run` beserta outputnya
- Screenshot UI Gradio: sebelum vs sesudah
- Spesifikasi laptop uji dan waktu respons
- Error yang ditemui (template salah → output aneh, port bentrok, model tidak ditemukan) beserta solusinya

## Pertanyaan yang harus bisa kamu jawab saat presentasi
- Apa itu GGUF dan kuantisasi q4_k_m? Kenapa perlu?
- Kenapa TEMPLATE di Modelfile harus sama dengan template saat training?
- Bagaimana UI memastikan perbandingan base vs ft adil?

## Prompt awal untuk AI agent
> "Aku Anggota 3 (Deployment). Baca AGENTS.md, deploy/README.md, dan docs/team/anggota3_deployment.md.
> Bantu aku [menambah fitur UI / memperbaiki error Ollama: tempel error]."
