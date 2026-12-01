# Anggota 3 — Deployment & Integration Specialist

**Nama:** Muhammad Alif Italiano Syaiza (103012400321) · **Bobot rubrik terkait:** Deployment & Demo Sistem (20%)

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
- [ ] Pasang Ollama, `ollama pull llama3.2:3b`, `ollama run llama3.2:3b` lalu minta pantun → screenshot (bukti "sebelum")
- [ ] `pip install -r requirements.txt`, jalankan `python -m pantun.app.gradio_app` (kolom ft akan error, itu wajar)

**Minggu 2**
- [ ] Rapikan UI: contoh input siap klik, tampilan rapi, pesan error yang jelas
- [ ] Ukur waktu respons model dasar di laptop (CPU vs GPU, jika ada)

**Minggu 3**
- [ ] Terima GGUF → taruh di `models/gguf/<eksperimen>/` → `python -m pantun.deploy.make_modelfile`
- [ ] `ollama create pantun-llama32 -f deploy/Modelfile` → `ollama run pantun-llama32` → screenshot
- [ ] UI menampilkan base vs ft dengan lencana rima
- [ ] (Opsional) Coba juga di LM Studio sebagai alternatif, dokumentasikan
- [ ] Tulis bab **4. Deployment Lokal** dan **5. Demo** di tutorial

**Minggu 4**
- [ ] Siapkan skenario demo: 3 tema + 2 sampiran yang hasilnya bagus DAN 1 contoh kegagalan (jujur lebih dihargai)
- [ ] Rekam video demo (cadangan kalau demo langsung gagal)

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
