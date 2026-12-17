# 01 — Arsitektur Sistem

## Gambaran besar

```mermaid
flowchart LR
    subgraph A1[Anggota 1 · Laptop]
        R[data/raw/sampiran.txt<br/>7.880 pantun] --> C[clean.py<br/>parse · kata ulang · filter · dedup]
        C --> L[label_tema.py<br/>kata kunci / LLM]
        L --> B[build_jsonl.py<br/>split 80/10/10 · 2 mode]
        B --> AN[analyze.py<br/>statistik & grafik]
    end
    subgraph A2[Anggota 2 - VS Code/WSL GPU]
        B -->|train/val.jsonl| T[train_unsloth.py<br/>QLoRA r=16]
        T --> PL[plot_loss.py]
        T --> E[export_gguf.py<br/>target q4_k_m; fallback F16]
    end
    subgraph A3[Anggota 3 · Laptop]
        E -->|.gguf| M[make_modelfile.py] --> O[(Ollama<br/>pantun-llama32)]
        O --> G[gradio_app.py<br/>base vs ft]
    end
    subgraph A4[Anggota 4 · Laptop]
        B -->|prompts_uji.jsonl| GE[generate.py<br/>base & ft]
        O --> GE --> S[score.py<br/>metrik + CSV manual]
    end
    RU[rules.py] -.dipakai.-> C & S & G
    PR[prompts.py] -.dipakai.-> B & GE & G & M
```

## Komponen bersama (paling penting)

| Modul | Fungsi | Kenapa dipusatkan |
|---|---|---|
| `prompts.py` | `SYSTEM_PROMPT`, `build_messages()`, `parse_output()` | Format prompt saat training **harus identik** dengan saat inferensi. Kalau berbeda, kualitas model turun. |
| `rules.py` | `cek_pantun()`, `rima()`, `suku_kata()` | Filter data, metrik evaluasi, dan lencana di UI memakai definisi "pantun benar" yang sama. |
| `paths.py` | lokasi folder, `load_config()` | Kode jalan sama persis di Windows, macOS, dan Colab. |

## Keputusan desain

- **Model dasar** Llama 3.2 3B Instruct: QLoRA dipakai untuk menyesuaikan kebutuhan memori;
  run lokal telah berjalan pada RTX 4050 6 GB. Durasi aktual dicatat pada log eksperimen.
  Peningkatan kualitas harus diuji terhadap model dasar; tidak diasumsikan dari loss saja.
- **Dua mode dalam satu model**: data yang sama dipakai dua kali (tema→pantun, sampiran→isi) tanpa menambah pengumpulan data.
- **Split per pantun sebelum dibuat contoh**: pantun di test set tidak pernah terlihat saat training dalam mode apa pun.
- **Model dasar diberi SYSTEM_PROMPT dan parameter generasi yang sama saat evaluasi.** Namun base memakai Q4_K_M dan fine-tuned memakai F16; hasil yang teramati tidak dapat diatribusikan semata-mata pada fine-tuning.
- **`train_on_responses_only`**: loss hanya dihitung pada jawaban, sehingga model tidak belajar mengulang prompt.

## Batasan yang diketahui

- Pengecek rima berbasis ejaan (bukan fonetik); hitungan suku kata adalah perkiraan.
- Label tema awal (kata kunci) kasar: ±35% pantun jatuh ke "umum". Bisa ditingkatkan dengan metode LLM.
- Data Sampiran banyak memakai bahasa gaul ("ayang", "banget"), sehingga gaya output model akan ikut santai.
