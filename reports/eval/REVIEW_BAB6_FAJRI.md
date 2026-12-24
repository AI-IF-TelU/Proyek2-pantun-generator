# Review silang Fajri — Bab 6 Alif, 24 Desember 2026

Bab yang dicoba adalah **Bab 6: Evaluasi**, bukan Bab 2. Sumber checkout main
`bc23d7ef`; pekerjaan terbaru Taura di PR #65 diperiksa sebagai konteks tetapi
tidak digabung atau disalin sebagai penilaian Fajri.

## Langkah yang dijalankan dan hasil

1. Baca Bab 6.1–6.5, configs/eval.yaml, manifest dan dua laporan metrik resmi.
2. Cocokkan urutan/keunikan 100 ID tiap model dengan prompts_uji.jsonl.
3. Periksa ulang 200 pantun hasil parsing memakai cek_pantun: empat baris, rima,
   suku kata dan valid semuanya cocok dengan hasil resmi. Orisinalitas dihitung
   ulang terhadap train ter-commit dan juga cocok.
4. Jalankan ringkas(detail) pada kedua model. Seluruh ringkasan persentase dan
   rata-rata cocok dengan reports/metrics/eval_{base,ft}.json.
5. Jalankan simpan_penilaian_manual pada folder sementara: 400 slot unik ID/penilai
   terbentuk, empat penilai per ID, seluruh skor awal kosong. File bersama milik
   anggota lain tidak ditimpa.
6. Siapkan draf terpisah Fajri untuk 100 pasangan dari pantun ter-parsing resmi:
   [CSV](draft_penilaian_resmi_fajri.csv) dan [versi baca](draft_penilaian_resmi_fajri.md).
   Semua skor masih **draf AI, belum ditinjau/disetujui Fajri**. Persetujuan sepuluh
   sampel eksploratif lama tidak berlaku untuk pasangan resmi ini.
7. Jalankan `python -m pytest -q`: **82 passed** pada Windows/Python 3.11.9.

Bukti terstruktur: [review_bab6_fajri.json](review_bab6_fajri.json).

## Temuan dan perbaikan

- Bab 6.3 masih menyatakan hasil resmi belum ada, padahal commit bc23d7ef sudah
  memuat hasil 100 prompt per model. Paragraf dan tabel dikoreksi dari sumber itu:
  valid base 5%, FT 23%; tema 8%/22%, sampiran 2%/24%.
- Raw output dan CSV bersama tidak tersedia di checkout. CLI score dari raw dan
  validasi ulang checksum raw **tidak diklaim sudah dijalankan**. Tim perlu mengambil
  ZIP asli Haikal bila ingin mengulang jalur tersebut. Pantun ter-parsing bukan
  rekonstruksi byte raw dan tidak digunakan untuk memalsukan manifest.
- `format_patuh` dan latensi berasal dari rekaman laporan; replay tidak mengukur
  ulang waktu atau melihat teks tambahan yang sudah dibuang parser.
- Prompt sampiran tidak meminta tema tertentu. Draf Fajri mengosongkan dua skor
  tema pada mode itu (N/A) dan menilai makna isi. Nilai kosong bukan skor nol.
- Lima puluh prompt tema memuat 13 pasangan teks/tema unik. Draf menampilkan semua
  100 ID di CSV dan 63 pasangan unik pada Markdown, dengan skor konsisten bagi
  pasangan yang sama. Ini tidak berarti ada 100 observasi independen.
- Status #37 belum dicentang sebelum tinjauan manusia Fajri terhadap draf resmi.
  Review Bab 6 ini sendiri sudah dilaksanakan; bukan klaim menjalankan ulang
  training, model Ollama, atau seluruh pipeline generasi pada laptop Fajri.

## Cara memeriksa ulang bagian metrik

Jalankan dari root repo, tanpa GPU atau Ollama:

```bash
python -m pytest -q
```

```python
import json
from pathlib import Path
from pantun.eval.score import ringkas
from pantun.rules import cek_pantun

for tag in ("base", "ft"):
    hasil = json.loads(Path(f"reports/metrics/eval_{tag}.json").read_text())
    assert len(hasil["detail"]) == 100
    assert ringkas(hasil["detail"]) == hasil["ringkasan"]
    for row in hasil["detail"]:
        assert cek_pantun(row["pantun"]).valid == row["valid"]
```
