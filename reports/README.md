# reports/ — Bahan laporan & bukti

| Folder | Isi | Dibuat oleh |
|---|---|---|
| `figures/` | grafik PNG (distribusi tema, suku kata, rima, kurva loss) | `pantun.data.analyze`, `pantun.train.plot_loss` |
| `metrics/` | `laporan_pembersihan.json`, `statistik_data.json`, `audit_data.json`, `cek_manual_data.md`, `seimbang_tema.json`, `eval_*.json`, `perbandingan.md` | data & eval |
| `training_logs/` | `log_history.json` per eksperimen (ganti nama file jika menyimpan beberapa) | `pantun.train.train_unsloth` |
| `eval/` | `output_*.jsonl` (di-ignore), `penilaian_manual.csv`, `cek_manual_data.csv` (di-commit setelah diisi) | `pantun.eval.*`, `pantun.data.audit` |

Semua gambar di tutorial sebaiknya berasal dari folder ini, supaya bisa dibuat ulang dengan satu perintah.
