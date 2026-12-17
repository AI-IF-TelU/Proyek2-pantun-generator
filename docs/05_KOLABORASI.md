# 05 — Cara Kerja Tim (Git)

Riwayat commit adalah bukti kontribusi (10% nilai). **Setiap anggota commit dari akunnya sendiri.**

## Branch

```
main                      selalu bisa dijalankan; hanya lewat Pull Request
data/<topik>              Anggota 1   mis. data/label-llm
train/<topik>             Anggota 2   mis. train/eksperimen-r32
deploy/<topik>            Anggota 3   mis. deploy/gradio-ui
docs/<topik>              Anggota 4   mis. docs/bab-troubleshooting
```

## Pesan commit

```
<area>: <apa yang berubah>

data: tambah kata kunci tema jenaka
train: eksperimen r=32 lr=1e-4, val loss 1.21
deploy: tombol contoh sampiran di UI
eval: lembar penilaian manual
docs: bab 5 deployment + screenshot
fix: rima tidak terdeteksi untuk kata berakhiran -ia
```

## Pull Request

1. `python -m pytest -q` lolos.
2. Minta review minimal **1 anggota lain**. Reviewer mencoba menjalankan perubahannya, bukan hanya membaca.
3. Perbarui `docs/04_PROGRESS.md` di PR yang sama.

## File besar

Jangan commit `.gguf`, adapter LoRA, atau checkpoint. Simpan di penyimpanan tim
yang akses penerimanya sudah diverifikasi, atau di Hugging Face Hub; catat tautan
dan status aksesnya di `deploy/README.md` tanpa menaruh token/credential.

## Meminta bantuan AI agent

Awali percakapan dengan:
> "Aku Anggota N. Baca AGENTS.md, docs/04_PROGRESS.md, dan docs/team/anggotaN_*.md. Bantu aku dengan: ..."

Periksa perubahan dari agent sebelum commit; kamu yang bertanggung jawab atas kodenya dan harus bisa menjelaskannya saat tanya jawab.
