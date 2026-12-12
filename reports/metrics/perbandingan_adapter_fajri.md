# Perbandingan adapter eksploratif Fajri

Kedua run selesai penuh pada 13 Desember 2026. Angka berikut berasal dari log
training dan uji adapter aktual pada suite yang sama.

| Eksperimen | Epoch/langkah | Train loss | Val loss epoch 1 / 2 | Empat baris | Rima | Suku kata | Valid |
|---|---|---:|---|---|---|---|---|
| llama32-3b-r16-replikasi | 2 / 894 | 2,1522 | 2,3453 / 2,3509 | 5/5 | 0/5 | 4/5 | 0/5 |
| qwen25-05b-r16-pembanding | 2 / 894 | 2,5945 | 2,7199 / 2,6861 | 5/5 | 0/5 | 4/5 | 0/5 |

Qwen memakai microbatch 4 dan akumulasi 4; Llama memakai 1 dan 16. Keduanya batch
efektif 16, LR 2e-4, r/alpha 16, panjang konteks 256 dan data train/val yang sama.
Template chat dan penanda giliran mengikuti keluarga masing-masing model.

Set uji bersama: 3 tema dan 2 sampiran pada `configs/adapter_suite.yaml`, seed 3407,
sampling aktif, temperature 0,8, top_p 0,9, top_k 0, repetition_penalty 1,
num_beams 1 dan batas 120 token baru. Semua teks instruksi tetap dari prompts.py.

Validation loss lintas tokenizer tidak dibandingkan langsung. Lima prompt adalah
sampel eksploratif, bukan evaluasi final atau bukti akurasi umum. Pengecek rima
berbasis ejaan tetap memiliki keterbatasan; makna/tema memerlukan penilaian manusia.
Run sempat berbagi GPU dan replikasi Llama dijeda sementara; durasi serta latensi
mentah tidak dipakai sebagai perbandingan kecepatan yang adil.

Temuan Qwen: format empat baris konsisten pada lima sampel, tetapi seluruh rima
gagal. Contoh bertema alam justru berisi nasihat belajar; sebagian diksi janggal.
Kandidat deployment historis Llama v1 belum diganti otomatis berdasarkan lima sampel ini.

Pada Llama, val loss naik tipis dari 2,3453 ke 2,3509 pada epoch kedua; tambahan
epoch tidak memperbaiki loss validasi. Kedua adapter baru menghasilkan 0/5 pantun
valid menurut pemeriksa struktur. Hasil ini tidak mendukung klaim peningkatan
kualitas atau penggantian kandidat historis. Replikasi memakai konfigurasi v1,
tetapi bukan pemulihan checkpoint lama dan tidak diklaim identik bobotnya.

## Bukti Llama replikasi

- [Log training](../training_logs/log_history_replikasi.json)
- [Keluaran lima prompt](../eval/adapter_llama32-3b-r16-replikasi.jsonl)
- [Kurva loss](../figures/kurva_loss_replikasi.png)
- [Manifest cadangan](../training_logs/backup_llama32-3b-r16-replikasi.json)

Cadangan Llama baru 229.302.807 byte dalam tiga potongan. Ukuran dan SHA-256 Drive
cocok; reader privat Haikal, Alif dan Taura diverifikasi. Penyatuan lokal berhasil,
dan seluruh 19 file arsip cocok sumber. Ini bukan cadangan checkpoint historis v1.

## Bukti Qwen

- [Log training](../training_logs/log_history_qwen05b.json)
- [Keluaran lima prompt](../eval/adapter_qwen25-05b-r16-pembanding.jsonl)
- [Kurva loss](../figures/kurva_loss_qwen05b.png)
- [Manifest cadangan](../training_logs/backup_qwen25-05b-r16-pembanding.json)

Cadangan Qwen (86.171.491 byte) telah diunggah; ukuran dan SHA-256 Drive cocok.
Reader privat Taura, Haikal dan Alif diverifikasi. Uji penyatuan lokal dan
pemeriksaan 19 file arsip terhadap sumber (adapter, checkpoint, optimizer,
config dan log) berhasil. Belum diklaim bahwa setiap penerima sudah mengunduhnya.
