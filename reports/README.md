# reports/ — Bahan laporan & bukti

| Folder | Isi | Dibuat oleh |
|---|---|---|
| `figures/` | grafik PNG (distribusi tema, suku kata, rima, kurva loss) | `pantun.data.analyze`, `pantun.train.plot_loss` |
| `metrics/` | `laporan_pembersihan.json`, `statistik_data.json`, `eval_*.json`, `perbandingan.md` | data & eval |
| `training_logs/` | `log_history.json` per eksperimen (ganti nama file jika menyimpan beberapa) | `pantun.train.train_unsloth` |
| `eval/` | `output_*.jsonl` (di-ignore), `penilaian_manual.csv` (di-commit setelah diisi) | `pantun.eval.*` |

Semua gambar di tutorial sebaiknya berasal dari folder ini, supaya bisa dibuat ulang dengan satu perintah.
