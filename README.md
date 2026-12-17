# 🪶 Generator Pantun — Fine-Tuning Local LLM

Proyek Kelompok 2 · Fine-Tuning Local LLM · 2026/1

Model bahasa kecil (Llama 3.2 3B) di-*fine-tune* dengan QLoRA agar bisa membuat **pantun Indonesia**
yang benar: 4 baris, rima **a-b-a-b**, dan 8–12 suku kata per baris. Model dijalankan **lokal** dengan Ollama
dan didemokan dalam tampilan **sebelum vs sesudah fine-tuning**.

| Mode | Input | Output |
|---|---|---|
| `tema` | "persahabatan" | 4 baris pantun bertema persahabatan |
| `sampiran` | 2 baris sampiran | 2 baris isi yang berima dengan sampiran |

## Tim

| Anggota | Peran | Jobdesc |
|---|---|---|
| Taura Muhammad Sanubari (103012330280)  | Data Engineer & Prep Specialist | [docs/team/anggota1_data_engineer.md](docs/team/anggota1_data_engineer.md) |
| Muhammad Fajri (103012300062) | ML / Fine-Tuning Engineer | [docs/team/anggota2_finetuning_engineer.md](docs/team/anggota2_finetuning_engineer.md) |
| Muchammad Izza Haikal Rochman (103012300092) | Deployment & Integration Specialist | [docs/team/anggota3_deployment.md](docs/team/anggota3_deployment.md) |
| Muhammad Alif Italiano Syaiza (103012400321) | Technical Writer & QA Engineer | [docs/team/anggota4_qa_writer.md](docs/team/anggota4_qa_writer.md) |

## Alur singkat

```
Sampiran (7.880 pantun) → bersihkan & filter → label tema → JSONL chat
      → QLoRA di VS Code/WSL (Unsloth) → GGUF → Ollama → evaluasi & demo Gradio
```
Detail: [docs/01_ARCHITECTURE.md](docs/01_ARCHITECTURE.md)

## Mulai cepat (laptop)

```bash
git clone https://github.com/AI-IF-TelU/Proyek2-pantun-generator.git
cd Proyek2-pantun-generator
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt && pip install -e .
python -m pytest -q                                    # harus lolos semua

# Pipeline data (±10 detik)
python -m pantun.data.download
python -m pantun.data.clean
python -m pantun.data.label_tema
python -m pantun.data.build_jsonl
python -m pantun.data.analyze
```

Training dan pemeriksaan hasil bersama: buka `notebooks/finetune_vscode.ipynb` di VS Code.
Kode Python langsung tersedia di `src/pantun/train/`; pilih konfigurasi **Pantun** pada
panel **Run and Debug** untuk menjalankannya tanpa notebook.
Ikuti [panduan lingkungan tim](docs/06_VSCODE.md). Docker tidak diperlukan; training memakai Linux/WSL2 dengan GPU NVIDIA.
`notebooks/finetune_colab.ipynb` tersedia sebagai alternatif Colab.
Deploy & demo: lihat [deploy/README.md](deploy/README.md).

## Bekerja dengan AI agent

Repo ini disusun agar mudah dipahami AI coding agent:
- **`AGENTS.md`** berisi aturan repo, peta folder, kontrak antar tahap, dan perintah. Dibaca otomatis oleh Codex/Cursor/Copilot.
- **`CLAUDE.md`** mengimpor `AGENTS.md` untuk Claude Code.
- **`docs/team/anggotaN_*.md`** adalah jobdesc per anggota. Saat meminta bantuan agent, awali dengan:
  > "Aku Anggota 2. Baca AGENTS.md dan docs/team/anggota2_finetuning_engineer.md, lalu bantu aku mengerjakan tugas berikutnya di checklist."
- **`docs/04_PROGRESS.md`** menyimpan status terkini, jadi agent tahu harus melanjutkan dari mana.

## Struktur

Lihat bagian "Peta repo" di [AGENTS.md](AGENTS.md).

## Kredit data

Dataset **Sampiran** (7,8K pantun) oleh Siallagan & Alfina, Universitas Indonesia — lisensi AGPL-3.0.
Lihat [data/README.md](data/README.md).
