# Notebook bersama di VS Code

Jalur utama tim sejak 12 Desember 2026 adalah `notebooks/finetune_vscode.ipynb`.
Notebook Colab tetap tersedia sebagai alternatif. Docker tidak diperlukan.

## Semua anggota memakai sumber yang sama

Clone repo resmi, lalu gunakan commit/branch hasil PR yang sama. Periksa `git rev-parse HEAD`.
Jangan menimpa perubahan lokal anggota lain dengan reset atau force push.

```powershell
git clone https://github.com/AI-IF-TelU/Proyek2-pantun-generator.git
cd Proyek2-pantun-generator
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-notebook.txt
.venv\Scripts\python -m pip install -e .
.venv\Scripts\python -m ipykernel install --user --name pantun --display-name "Pantun (.venv)"
```

Di VS Code pasang ekstensi rekomendasi Python/Jupyter, buka notebook, lalu pilih kernel
**Pantun (.venv)**. Jalankan bagian pemeriksaan repo, runtime, tes dan kurva loss.
Pada laptop Fajri kernel yang dipasang bernama **Pantun Windows** dan **Pantun WSL GPU**;
gunakan kernel WSL GPU untuk training. Lingkungan terukur dicatat dalam
`reports/training_logs/runtime_wsl_vscode.json` dan `requirements-wsl-vscode.txt`.
Data processed dan log dua eksperimen sudah di Git sehingga dapat diakses semua anggota.

## Menjalankan file Python langsung dari VS Code

Kode utama berada di `src/pantun/train/`: `train_unsloth.py`, `runtime_info.py`,
`plot_loss.py`, `coba_lora.py`, dan `export_gguf.py`. Semuanya masuk Git.
Notebook hanya pemanggil; anggota boleh memakai Python langsung tanpa membuka notebook.

Setelah instalasi paket editable, pilih **Python: Select Interpreter**, lalu buka
**Run and Debug**. Pilih konfigurasi `Pantun: catat versi runtime`, `Pantun: uji GPU
30 langkah`, `Pantun: training penuh`, `Pantun: kurva loss`, atau `Pantun: ekspor GGUF`.
Konfigurasi bersama ada di `.vscode/launch.json` dan memakai interpreter yang dipilih.
Gunakan **Run Without Debugging** (Ctrl+F5) untuk proses training biasa.
Training/ekspor harus dijalankan dari jendela Remote WSL/Linux dengan interpreter GPU;
Windows native dapat digunakan untuk runtime, tes dan kurva.

Perintah terminal yang setara dari root repo:

```bash
python -m pantun.train.runtime_info
python -m pantun.train.train_unsloth --config configs/train_smoke.yaml --maks-langkah 30
python -m pantun.train.train_unsloth
python -m pantun.train.plot_loss
python -m pantun.train.export_gguf
```

## Menyiapkan kernel dan interpreter GPU

Di Windows, buka repo lewat ekstensi WSL (`WSL: Reopen Folder in WSL`). Gunakan distro
yang sehat, misalnya Ubuntu-Pantun pada laptop Fajri. Jangan memilih distro proyek lain.
Virtualenv Windows tidak dapat dipakai sebagai kernel Linux; buat `.venv` di clone Linux
terpisah (disarankan di home Linux), kemudian:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-notebook.txt -r requirements-train.txt
.venv/bin/python -m pip install -e .
.venv/bin/python -m ipykernel install --user --name pantun --display-name 'Pantun (.venv)'
nvidia-smi
.venv/bin/python -m pip freeze > reports/training_logs/requirements-runtime.txt
```

Pilih kernel Linux tersebut di notebook lokal. Jalankan pencatatan versi, tes, smoke test
30 langkah, baru training penuh. Smoke test memakai `configs/train_smoke.yaml`, nama
adapter berbeda dan `log_history_smoke.json`; training penuh memakai `configs/train.yaml`.
Notebook menghentikan sel dengan error jika proses gagal. Jangan memakai Run All tanpa
meninjau langkah training penuh dan ekspor.

Semua anggota menggunakan config dan sumber yang sama; versi paket aktual dicatat oleh
`python -m pantun.train.runtime_info`. `requirements-train.txt` masih mengikuti dependensi
Unsloth, sehingga belum menjamin versi biner identik pada mesin berbeda. Simpan hasil
`pip freeze` dari runtime yang berhasil bersama log untuk membuat ulang lingkungan itu.
GPU dan driver tiap laptop juga harus dicatat; laptop tanpa GPU dapat membaca hasil,
menjalankan tes dan mengolah grafik, sedangkan training dilakukan anggota dengan GPU.

## Apa yang disimpan di repo

- Notebook, kode, config, data processed, laporan versi, log dan kurva: commit melalui PR.
- Virtualenv, cache model, adapter, GGUF dan token: tidak masuk Git.
- Bobot besar: simpan di penyimpanan model tim dan cantumkan URL, izin akses serta SHA-256.
  Notebook di Git saja tidak otomatis memberikan akses bobot kepada anggota lain.

Perubahan sumber dilakukan melalui PR ke main, lalu semua anggota menjalankan `git pull
--ff-only` pada branch bersama setelah PR digabung. Tidak perlu menyalin file lewat chat
atau menimpa branch pekerjaan anggota lain.

## Status validasi

Notebook lokal ditambahkan untuk mengganti ketergantungan wajib pada Colab. Hasil training
WSL lama tetap merupakan bukti eksperimen sebelumnya. Sel pemeriksaan repo/runtime/pytest telah dieksekusi melalui kernel Jupyter Windows (38 tes lolos).
Perintah smoke dari notebook telah dijalankan di WSL: 30 langkah, evaluasi 1.018 contoh,
455 detik, train loss 2,9415 dan val loss 2,7640. Log final berstatus selesai ada di
`reports/training_logs/log_history_smoke.json`; adapter smoke tersimpan lokal di models/lora/.
Cache model lengkap Windows digunakan dari WSL untuk menghindari unduh ulang; lokasi cache
khusus laptop diatur pada kernelspec lokal dan tidak ditanam dalam notebook bersama.

## Cadangan penuh dan eksperimen tambahan Fajri

`configs/train_replikasi.yaml` menghasilkan adapter penuh baru dengan konfigurasi v1
dan nama/output terpisah. Ini bukan checkpoint historis v1. Pembanding kecil memakai
`configs/train_qwen05b.yaml`. Setelah masing-masing training selesai:

```bash
python -m pantun.train.backup_adapter --config configs/train_replikasi.yaml
python -m pantun.train.uji_adapter --config configs/train_replikasi.yaml
python -m pantun.train.plot_loss --config configs/train_replikasi.yaml --output reports/figures/kurva_loss_replikasi.png
```

Ganti config/nama output untuk Qwen. Arsip dan potongan cadangan ada di models/backups/;
manifest berchecksum ada di reports/training_logs/backup_<eksperimen>.json. URL hanya
ditambahkan setelah unggah terverifikasi. Arsip memuat adapter dan checkpoint akhir
(termasuk optimizer/scheduler), tetapi bobot dasar masih perlu diunduh dari model asal.
Pemeriksaan langkah penuh di backup_adapter memakai kontrak satu GPU proyek ini.
Untuk memulihkan, unduh seluruh potongan dengan nama asli, lalu jalankan penyatu:

```bash
python -m pantun.deploy.restore_gguf --manifest reports/training_logs/backup_llama32-3b-r16-replikasi.json --bagian models/backups/llama32-3b-r16-replikasi --output models/backups/pulih
tar -xzf models/backups/pulih/adapter-checkpoint.tar.gz -C models/backups/pulih
```

Penyatu memverifikasi ukuran dan SHA-256 sebelum menulis arsip. Restore tersebut
menghasilkan folder adapter/ dan checkpoint/; jangan menyamakan bobot replikasi baru
dengan GGUF historis yang telah diserahkan untuk deployment.

Unduh tiga potongan Llama dari URL pada manifest ke folder `--bagian` tersebut.
Simpan potongan Qwen di folder tersendiri karena nama potongannya sama. Kedua
cadangan telah diuji penyatuan dan isi 19 filenya cocok sumber pada 13 Desember 2026.
Setelah ekstraksi, lokasi adapter yang dipulihkan adalah `models/backups/pulih/adapter/`;
checkpoint mencakup state optimizer untuk kelanjutan training. Runner training saat
ini memulai run baru dan belum menyediakan opsi resume otomatis; jangan menyebut
restore arsip sebagai bukti bahwa resume GPU telah diuji.

Checksum teks cadangan: `config/log/train/val_sha256` mencatat byte sumber run asli.
Git dapat mengubah LF/CRLF pada config/data; gunakan bidang `*_sha256_lf` untuk
memeriksa isi teks lintas checkout (ubah CRLF menjadi LF sebelum SHA-256).
Checksum arsip/potongan tetap atas byte persis, tanpa normalisasi.
