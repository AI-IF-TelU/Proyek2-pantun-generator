# Serah terima kandidat v1 kepada Anggota 3

Kandidat: **llama32-3b-r16-v1**, dasar `unsloth/Llama-3.2-3B-Instruct`.
Template Unsloth `llama-3.1`, keluarga template Ollama **llama3**.
Alasan pemilihan dan keterbatasan kualitas: `docs/03_DECISIONS.md`.

## Akses unduh

Seluruh 63 potongan GGUF dan README sudah diberikan akses **reader privat** kepada
akun Google milik GitHub `haikal56` pada 12 Desember 2026. Kontak ditelusuri dari
commit publik akun itu pada proyek organisasi yang sama (rujukan ada di manifest).
Izin setiap file telah dibaca ulang; tidak ada izin publik/domain.
Notifikasi Gmail berisi seluruh tautan dan langkah lanjut berhasil dikirim kepada
Anggota 3 pada 12 Desember 2026 (status SENT). Konfirmasi unduhan belum diterima.

Daftar tautan langsung, ukuran dan checksum per potongan:
[GGUF_HANDOFF.json](GGUF_HANDOFF.json). Buka tautan `files[].url` menggunakan akun
Google penerima. Semua file tampil di **Shared with me**. Folder induk tetap privat
karena connector hanya mendukung berbagi file individual; gunakan tautan langsung.
Unduh 63 file `.partXX` dengan nama asli ke satu folder. README adalah petunjuk tambahan.
Jangan menggunakan unduh tanpa autentikasi untuk tautan privat.

## Satukan dan verifikasi di VS Code

Gunakan branch `train/runtime-attempt-notes` atau main setelah PR #59 digabung.
Dari root repo dengan paket proyek terpasang:

```bash
python -m pantun.deploy.restore_gguf --bagian "lokasi/folder/hasil-unduh"
```

Hasil default: `models/gguf/llama32-3b-r16-v1/`. Perintah memeriksa checksum setiap
potongan serta kedua shard dan menolak menimpa file yang sudah ada. File rusak atau
kurang menghasilkan error. Sisakan ruang sekitar 13 GB untuk potongan dan hasil gabungan.

| Shard | Bagian | Ukuran byte | SHA-256 |
|---|---:|---:|---|
| model-f16-00001-of-00002.gguf | 39 | 3967111840 | 24b8d8d3fa625f469826ddca45207eb5d44e29207dd38ac8787a792a1b719c82 |
| model-f16-00002-of-00002.gguf | 24 | 2466576928 | a6cd76e29dc483666030b9125b65900012fa3a7c4a2356e1bd552bfb8fea02a1 |

## Lanjutkan deployment

Ini **GGUF F16** dua shard (total 6.433.688.768 byte), format v3, 255 tensor.
Q4_K_M sebelumnya gagal; model F16 ini belum diklaim berjalan di Ollama.
Pertahankan kedua shard lengkap dalam folder yang sama. Ikuti `deploy/README.md` dan
jobdesc Anggota 3; periksa dukungan multi-shard dan kebutuhan RAM versi Ollama yang
digunakan sebelum membuat Modelfile. Jangan mengganti keluarga template.

Validasi pengirim: checksum Drive seluruh 63 potongan cocok dengan file lokal;
checksum urutan penyatuan kedua shard cocok dengan sumber. Akses reader terverifikasi.
Ini tidak menyatakan penerima sudah mengunduh atau model sudah lolos pengujian Ollama.
Log training, kurva, konfigurasi dan notebook/Python lokal tersedia di repo.

Koreksi pembagian peran dari pengguna: Haikal adalah Anggota 3 (deployment),
Alif adalah Anggota 4 (QA/penulis). Handoff sebelumnya ke Alif dikoreksi; akses
reader Haikal diverifikasi pada 64 file. Alif tetap memiliki akses untuk QA.
Notifikasi handoff kepada Haikal dan email koreksi kepada Alif berhasil dikirim (SENT).

## Konfirmasi penerima (Anggota 3, 16 Desember 2026)

Seluruh 64 file diunduh lewat "Dibagikan kepada saya" (4 zip), dengan ukuran setiap potongan sesuai manifest.
`python -m pantun.deploy.restore_gguf --bagian models/handoff_parts` melaporkan SHA-256 cocok untuk
`model-f16-00001-of-00002.gguf` (3.967.111.840 B) dan `model-f16-00002-of-00002.gguf` (2.466.576.928 B).
Model `pantun-llama32` dibuat dari folder kedua shard (Ollama 0.40.22). Hash layer di Ollama sama dengan SHA-256
shard. Langkah dan kendala unduh dicatat di `deploy/README.md` dan Bab 4 tutorial.
