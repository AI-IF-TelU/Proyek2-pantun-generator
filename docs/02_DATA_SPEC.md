# 02 — Spesifikasi Data

Semua file JSONL: satu objek JSON per baris, UTF-8, `ensure_ascii=False`.

## Cadangan adapter dan uji lintas model (Anggota 2)

`reports/training_logs/backup_<eksperimen>.json` memakai `files` dan `shards` dengan
nama, ukuran byte dan SHA-256 seperti manifest GGUF, tetapi shard adalah arsip tar.gz
berisi `adapter/` dan `checkpoint/` akhir. Metadata mencatat `kandidat`, `config`,
`global_step`, `epoch`, `status_training`, `config_sha256`, `log_sha256`, `train_sha256`,
`val_sha256`. URL Drive dan hasil verifikasi unggah
ditambahkan setelah unggah selesai. Arsip/potongan tetap berada di models/ (di-ignore).
Ukuran potongan diatur `configs/backup.yaml`.

`configs/adapter_suite.yaml` berisi kasus tema/sampiran dan parameter generasi bersama,
tanpa teks prompt instruksi. `pantun.train.uji_adapter` menggunakan build_messages dari
prompts.py dan menulis `adapter_<eksperimen>.jsonl`: mode, input, raw, pantun, checks,
latensi_detik, seed, eksperimen, generasi, model_dasar. Uji lima kasus tetap eksploratif.

`reports/eval/draft_penilaian_adapter_fajri.csv` memisahkan usulan skor AI dari persetujuan
Fajri. Kolom `asal_penilaian`, `disetujui_fajri`, `penilai`, `tanggal_persetujuan`
mencatat tinjauan eksplisit Fajri. Asal draft AI wajib disebut walau sudah disetujui.
File ini bukan lembar penilaian manual final base/ft.

## deploy/GGUF_HANDOFF.json (manifest serah terima bobot)

`kandidat`, `model_dasar`, `chat_template_unsloth`, `keluarga_template_ollama`, `format`,
`jumlah_tensor`, `total_byte` menjelaskan model. `shards` berisi `nama`, `jumlah_bagian`,
`byte`, `sha256`; `files` berisi `nama`, URL Drive privat, `byte`, `sha256` per potongan
dan README. `penerima_github`, `izin`, `sumber_kontak` mencatat bukti handoff tanpa token.
`pantun.deploy.restore_gguf` memeriksa manifest, ukuran dan hash sebelum menyimpan shard.

## reports/training_logs/runtime_*.json (lingkungan notebook)

Dibuat oleh `python -m pantun.train.runtime_info --output <path>`.
Kolom: `python` (versi interpreter), `platform` (OS), `paket` (peta nama ke versi,
atau null bila tidak terpasang), `gpu` (hasil nvidia-smi atau null).
Laporan ini mencatat lingkungan aktual, bukan bukti training berhasil.
`requirements-wsl-vscode.txt` adalah snapshot `pip freeze --exclude-editable`
dari lingkungan WSL; wheel CUDA memerlukan indeks PyTorch yang sesuai pada instalasi ulang.

## data/raw/sampiran.txt (sumber, jangan diubah)

```
<BOS> baris1 <CLS> baris2 <CONTENT> baris3 <CLS> baris4 <EOS>
```
Huruf kecil, tanpa tanda baca, kata ulang tanpa tanda hubung ("hatihati"). 7.880 baris.

## data/interim/pantun_bersih.jsonl (output clean.py)

```json
{"id": "smp-00012", "baris": ["Lebah sembunyi di dalam sarang,", "...", "...", "..."],
 "rima": ["ang", "a", "ang", "a"], "suku_kata": [10, 9, 11, 10]}
```
- `id` = `smp-` + nomor baris di file raw (bisa ditelusuri balik).
- `baris` sudah diformat: huruf kapital di awal, `,` di akhir baris 1–3, `.` di baris 4.

## data/interim/pantun_bertema.jsonl (output label_tema.py)

Sama seperti di atas, ditambah:
```json
{"tema": "cinta", "tema_sumber": "kata_kunci"}
```
Tema yang valid = kunci `label_tema.kata_kunci` di `configs/data.yaml` + `umum`.
Lembar uji label buta: `reports/eval/cek_label_tema.csv` (kolom `no, id, baris_1..4, tema_seharusnya, catatan`).
Akurasi terhadap kedua lembar ditulis `audit.py` ke `audit_data.json` → `akurasi_label`.

## data/processed/{train,val,test}.jsonl (output build_jsonl.py, input training)

```json
{"messages": [
   {"role": "system", "content": "<SYSTEM_PROMPT>"},
   {"role": "user", "content": "Buatkan satu pantun bertema cinta."},
   {"role": "assistant", "content": "baris1\nbaris2\nbaris3\nbaris4"}],
 "meta": {"id": "smp-00012", "tema": "cinta", "mode": "tema"}}
```
Mode `sampiran`: user = instruksi + 2 baris sampiran, assistant = 2 baris isi.
Setiap pantun menghasilkan 1 contoh per mode. Khusus **train**, contoh mode tema diseimbangkan (`dataset.seimbang_tema`). Tema besar dibatasi dan tema kecil diulang, jadi satu `meta.id` bisa muncul hingga 3 kali di mode tema. Ini disengaja. Split dilakukan per `id`, jadi satu pantun tidak muncul di dua split.
Duplikat dibandingkan dari hurufnya saja (spasi, tanda hubung, dan tanda baca diabaikan), baik untuk pantun utuh
maupun baris isi. Sampiran yang sama dengan isi berbeda **masih dipertahankan**, jadi bisa muncul di lebih dari satu split.

## data/eval/prompts_uji.jsonl (input evaluasi)

```json
{"id": "uji-tema-007", "mode": "tema", "tema": "lingkungan", "tema_di_luar_data": true}
{"id": "uji-smp-003", "mode": "sampiran", "sampiran": ["...", "..."], "referensi_isi": ["...", "..."], "sumber_id": "smp-01234"}
```
50 prompt tema (termasuk tema di luar data untuk uji generalisasi) + 50 prompt sampiran dari test set.

## reports/eval/cek_manual_data.csv (output audit.py, diisi manusia)

Kolom: `no, id, tema_label, baris_1..baris_4, rima, suku_kata, temuan_otomatis, masalah_manual, tema_seharusnya`.
Dua kolom terakhir diisi tangan. Encoding UTF-8 dengan BOM supaya terbaca benar di Excel. `audit.py` tidak
menimpa file ini jika sudah ada (pakai `--timpa`). Ringkasan temuan: `reports/metrics/cek_manual_data.md`.

## reports/metrics/audit_data.json (output audit.py)

```json
{"jumlah_pantun": 5089,
 "masalah": {"kata_gaul": {"pantun": 224, "persen": 4.4, "contoh_terbanyak": {"udah": 52}}}}
```
Jenis masalah: `nama_diri_huruf_kecil`, `kata_ulang_tanpa_hubung`, `kata_gaul`, `kata_depan_digabung`, `singkatan`
(daftar kata ada di `configs/data.yaml` → `audit`).

## reports/eval/output_{base,ft}.jsonl dan manifest (output generate.py)

`draft_penilaian_resmi_fajri.csv` memakai 11 kolom lembar manual ditambah
`asal_penilaian`, `disetujui_fajri`, dan `tanggal_persetujuan`. Ini draf bantuan AI
atas 100 pasangan pantun pada laporan metrik resmi; tidak dihitung sebagai penilai
manusia selesai sebelum persetujuan Fajri tercatat. Tema pada mode sampiran kosong
(N/A), bukan nol, karena prompt tidak menetapkan tema. Metadata sumber/hash LF dan
status tinjauan ada di `penilaian_resmi_fajri_provenance.json`. Lembar draf ini
terpisah dari CSV bersama supaya skor anggota lain tidak tertimpa.

Setiap baris keluaran memuat prompt sumber (ID/mode/tema atau sampiran), `tag`,
`model`, `output`, `latensi_detik`, dan objek `generasi` yang disalin dari
`configs/eval.yaml`. Batch resmi wajib berisi 100 prompt (50 tema, 50 sampiran).
`score.py` mencocokkan jumlah, ID, urutan dan field prompt ke sumber, serta
memvalidasi tag/model/config generasi, keluaran nonkosong, dan latensi finite
nonnegatif sebelum menghitung metrik.

`reports/eval/manifest_{base,ft}.json` mencatat waktu UTC, nama dan detail model
Ollama, versi Ollama/Python, platform, konfigurasi generasi, jumlah prompt, nama
file output, serta SHA-256 prompt dan output. Score memeriksa nilai dan checksum
manifest; file output mentah tetap di-ignore Git. Simpan output bersama manifest
di penyimpanan tim, lalu bagikan checksum manifest yang committed agar penerima
dapat memeriksa berkas sebelum `score`. Jangan commit output mentah besar atau
mengklaim hasil hanya dari manifest.

`reports/eval/penilaian_manual.csv` memiliki empat baris slot per ID (`Taura`,
`Fajri`, `Haikal`, `Alif`). Skor tema/makna dimulai kosong. Score mempertahankan
nilai yang telah diisi berdasarkan pasangan ID dan nama penilai saat lembar dibuat
ulang.

`configs/eval.yaml:prompt_resmi` adalah sumber jumlah total prompt final dan
jumlah per mode. Generator dan score memeriksa keduanya, serta ID unik dan bentuk
field tema/sampiran sebelum memanggil model atau menghitung metrik.

Parsing mode sampiran harus meneruskan dua baris `sampiran` input ke
`parse_output(output, mode, sampiran=...)`. Salinan pasangan sampiran di awal output
tidak dihitung sebagai isi; jika tidak tersisa isi, pantun gabungan kurang dari empat
baris. Output mentah tidak berubah. Pengulangan membuat `format_patuh=False` meskipun
dua isi sesudahnya dapat diambil. Metrik struktur dan kepatuhan format tetap terpisah.

`reports/eval/review_sampiran_fajri.json` adalah replay keluaran demo historis:
`tanggal`, `jenis`, `sumber`, hash byte/LF sumber, `commit_deploy_direview`,
`prompt_training_tetap`, `ringkasan` per tag dan `detail` per pasangan ID/tag.
Detail memuat pantun/cek sebelum-sesudah dan `berubah`. Bukan output generasi baru
atau lembar penilaian manusia final.

## Angka data v3 (2026-12-02, penyeimbangan tema)

Sama dengan v2 di bawah, kecuali hal-hal berikut:
- Contoh train menjadi 7.150 (mode tema 3.077 + mode sampiran 4.073).
- Perpisahan tinggal 32 pantun (0,6%) karena kata kuncinya dipersempit, dan `umum` menjadi 26%.
- Akurasi label pada lembar uji buta naik menjadi 68%.

Rincian per tema ada di `reports/metrics/seimbang_tema.json`:
```json
{"pengaturan": {"aktif": true, "split": ["train"], "maks_per_tema": 500, "min_per_tema": 150, "maks_pengulangan": 3},
 "per_split": {"train": {"umum": {"sebelum": 1026, "sesudah": 500}, "perpisahan": {"sebelum": 26, "sesudah": 78}}}}
```

## Angka data v2 (2026-12-02, perbaikan ejaan + label kata kunci v2)

| Tahap | Jumlah |
|---|---|
| Baris raw | 7.880 |
| Baris diperbaiki: kata ulang / singkatan / kata depan / nama diri | 1.570 / 58 / 299 / 434 |
| Dibuang: duplikat persis | 1.591 |
| Dibuang: duplikat isi | 338 |
| Dibuang: suku kata di luar 8–12 | 626 |
| Dibuang: rima bukan a-b-a-b | 232 |
| Dibuang: gagal parse | 1 |
| **Lolos** | **5.092** |
| Contoh train / val / test | 8.146 / 1.018 / 1.020 |

Distribusi tema: umum 25%, cinta 17%, nasihat 17%, pendidikan 17%, agama 12%, persahabatan 5%, jenaka 3%,
ramadan_lebaran 2%, perpisahan 2%. Akurasi label pada lembar uji buta adalah 66% (`reports/metrics/audit_data.json`).

## Angka baseline (2026-12-01, label kata kunci)

| Tahap | Jumlah |
|---|---|
| Baris raw | 7.880 |
| Dibuang: duplikat persis | 1.590 |
| Dibuang: duplikat isi | 338 |
| Dibuang: suku kata di luar 8–12 | 630 |
| Dibuang: rima bukan a-b-a-b | 232 |
| Dibuang: gagal parse | 1 |
| **Lolos** | **5.089** |
| Contoh train / val / test | 8.142 / 1.016 / 1.020 |

Distribusi tema (kata kunci): umum 35%, cinta 22%, nasihat 16%, pendidikan 11%, persahabatan 6%, agama 5%,
jenaka 2%, ramadan_lebaran 1%, perpisahan 1%. Angka ini akan berubah setelah Anggota 1 memperbaiki pelabelan.

Checksum teks cadangan: `config/log/train/val_sha256` mencatat byte sumber run asli.
Git dapat mengubah LF/CRLF pada config/data; gunakan bidang `*_sha256_lf` untuk
memeriksa isi teks lintas checkout (ubah CRLF menjadi LF sebelum SHA-256).
Checksum arsip/potongan tetap atas byte persis, tanpa normalisasi.
