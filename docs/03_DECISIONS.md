# 03 — Log Keputusan & Eksperimen

Tambahkan entri baru **di atas**. Satu entri = satu keputusan atau satu eksperimen training.
Log ini dipakai untuk bab "Proses Fine-Tuning" di tutorial dan menunjukkan bahwa hyperparameter dipilih dengan alasan.

### [2026-12-17] Irisan sampiran lintas split: split tidak diubah, dicatat sebagai keterbatasan (#25) — oleh Anggota 1
Konteks: audit Anggota 4 (`reports/metrics/irisan_sampiran_lintas_split.md`) menemukan sampiran yang sama di split
berbeda: 21 di train–val, 32 di train–test, dan 6 di val–test (57 sampiran unik). Isinya selalu berbeda, jadi ini
bukan duplikat pantun. Tiga dari 50 prompt uji sampiran juga muncul di train: `uji-smp-020`, `uji-smp-032`, dan
`uji-smp-049`.
Keputusan:
- `data/processed/` dan `data/eval/prompts_uji.jsonl` **tidak diubah**. Model `pantun-llama32` tetap dipakai.
- Skor mode sampiran dilaporkan dua kali: semua 50 prompt, dan 47 prompt tanpa ketiga ID di atas. Skor per ID
  tersedia di `detail` pada `reports/metrics/eval_<tag>.json`.
- Laporan tidak menyebut data bebas kebocoran.

Alternatif yang ditolak:
- Split ulang per kelompok sampiran. Cara ini paling bersih, tetapi model harus dilatih, diekspor, dan dipasang
  ulang, padahal tenggatnya hari ini. Ini pilihan pertama kalau ada training berikutnya.
- Menghapus atau mengganti 3 prompt uji. Evaluasi resmi mensyaratkan 100 prompt, dan daftar prompt sudah dipakai
  untuk skenario demo.

Dampak: tidak perlu training ulang. Val loss yang dipakai memilih v1 juga dihitung dengan 21 sampiran yang pernah
dilihat di train, jadi angkanya mungkin sedikit terlalu bagus.

Hasil pada output resmi (dihitung 2026-12-22): valid fine-tuned 12/50 (24,0%) untuk semua prompt dan 10/47 (21,3%)
tanpa ketiga ID; base 1/50 (2,0%) dan 1/47 (2,1%). Kesimpulan evaluasi tidak berubah.

### [2026-12-16] Review deployment dan koreksi parsing sampiran — oleh Fajri, Anggota 2

Branch deployment terbaru saat fetch adalah `359b7190`, lebih baru daripada commit
di pesan handoff. Digabung ke `train/tindaklanjut-fajri`; konflik entri keputusan
diselesaikan dengan mempertahankan kedua catatan anggota. Perubahan lokal pengguna
di AGENTS.md dipertahankan di luar commit.

Kasus nyata `uji-smp-003` base membuktikan sampiran yang diulang terbaca sebagai isi.
`parse_output` kini menerima konteks `sampiran` opsional: salinan pasangan dua baris
di awal dibuang, dua baris isi sesudahnya dipakai; jika hanya salinan, isi kosong.
Pengulangan tetap dianggap tidak patuh format. Kapital/tanda baca/penomoran diabaikan
dalam pendeteksian. Ini koreksi parsing, bukan perubahan SYSTEM_PROMPT, pesan user,
template, dataset atau bobot; AST fungsi pembangun pesan dan konstanta system cocok
dengan versi deployment, sehingga tidak memerlukan training ulang.

Pemanggil pada UI, score dan dua alat uji adapter meneruskan sampiran input. UI memakai
pendeteksi bersama dari prompts.py dan tetap memperingatkan pengguna. Replay 26 output
mentah demo (tanpa memanggil model) mengubah satu hasil: base 1/13 menjadi 0/13 valid;
ft tetap 3/13. Seluruh sepuluh keluaran dua adapter tambahan Fajri tidak berubah.
Artefak historis demo tidak ditimpa. Bukti koreksi terpisah:
`reports/eval/review_sampiran_fajri.json`; panduan balik ke Haikal:
`reports/eval/REVIEW_HANDOFF_FAJRI.md`. Ini tetap sampel demo, bukan evaluasi final.

### [2026-12-16] Deploy GGUF F16 v1 ke Ollama: FROM folder, template tertanam — oleh Anggota 3
Konteks: GGUF historis `llama32-3b-r16-v1` (F16, dua shard) dipulihkan dari handoff Drive, dan kedua shard
cocok dengan SHA-256 di manifest. `FROM` yang menunjuk shard pertama ditolak Ollama 0.40.22
(`invalid split GGUF … has 1 shards, expected 2`).
Keputusan:
- `make_modelfile` menulis `FROM` sebagai **folder** shard untuk GGUF terpecah. Kalau shard hilang atau folder
  berisi GGUF lain, prosesnya ditolak.
- Template: GGUF Unsloth membawa chat template `llama-3.1` sendiri, dan Ollama memakainya
  (`template source gguf_chat_template`) alih-alih `TEMPLATE` di Modelfile. Ini diterima karena template itu sama
  dengan yang dipakai saat training. `SYSTEM` (dari `prompts.py`) dan `PARAMETER` (dari `configs/eval.yaml`) tetap
  berlaku. Tidak ada prompt atau config training yang diubah.
- Demo dan evaluasi memakai F16. `ollama create -q q4_K_M` ditolak untuk impor GGUF, sedangkan kuantisasi lewat
  llama.cpp butuh evaluasi ulang, jadi belum dilakukan.
- `ollama_client.chat` diberi argumen opsional `opsi_tambahan` (default tidak mengubah perilaku) agar pengukuran
  CPU bisa mengirim `num_gpu: 0`.
Alternatif yang ditolak: menggabungkan shard menjadi satu file (butuh 6,4 GB tambahan dan alat llama.cpp; FROM
folder sudah cukup).
Dampak: model `pantun-llama32` siap dipakai `generate --tag ft`. Model F16 (6,4 GB) tidak muat penuh di GPU
8 GB (16%/84% CPU/GPU), jadi berganti model di UI memicu muat ulang (lihat Bab 4–5 tutorial).

## Tindak lanjut artefak Fajri: replikasi dan pembanding kecil

Hasil akhir 13 Desember 2026: kedua training selesai 894 langkah/2 epoch. Replikasi
Llama: train loss 2,1522; val loss epoch 1/2 2,3453/2,3509. Qwen: train loss 2,5945;
val loss 2,7199/2,6861. Keduanya 0/5 valid pada suite eksploratif. Tidak ada dasar
untuk mengganti kandidat GGUF historis dari sampel kecil ini. Tabel lengkap dan
tautan bukti: `reports/metrics/perbandingan_adapter_fajri.md`.

Cadangan Llama baru 229.302.807 byte (3 potongan), Qwen 86.171.491 byte (1 potongan).
SHA-256 dan ukuran Drive cocok, reader privat ketiga anggota lain terverifikasi.
Masing-masing arsip dipulihkan lokal dan 19 file diperiksa terhadap sumber, termasuk
adapter, optimizer/checkpoint akhir, konfigurasi dan log. Manifest ber-URL ada di
`reports/training_logs/backup_<nama-eksperimen>.json`. Tidak mengklaim penerima telah
mengunduh atau menjalankan model.

Adapter/checkpoint penuh historis v1 belum ditemukan pada clone proyek, home WSL atau
Drive yang diperiksa. GGUF historis dan checksum handoff tetap tersedia. Adapter smoke
30 langkah bukan pengganti adapter training penuh. Karena itu dibuat run replikasi
`llama32-3b-r16-replikasi` memakai konfigurasi v1, 2 epoch, dengan output dan log baru.
Hasil baru tidak boleh disebut checkpoint asli v1 atau disamakan bobotnya dengan GGUF lama.

Eksperimen opsional #28 dijalankan memakai Qwen2.5 0.5B Instruct 4-bit agar sesuai GPU
6 GB. Sumber: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct-unsloth-bnb-4bit.
Konfigurasi: `configs/train_qwen05b.yaml`, template qwen-2.5 dan penanda giliran Qwen;
dataset, epoch, LR dan batch efektif mengikuti v1. Microbatch Qwen memakai 4 dan
akumulasi 4 (batch efektif 16), sedangkan Llama 1 dan 16. Pilot microbatch Qwen 1
dihentikan sebelum selesai karena overhead; tidak dilaporkan sebagai eksperimen penuh.
Kandidat deployment tetap Llama;
template Ollama global tidak diubah karena Qwen hanya pembanding eksperimen.
Run Qwen dibatasi allocator 30% dan berjalan bersama run replikasi; durasi/latensi
tidak boleh digunakan sebagai perbandingan kecepatan yang adil. Validation loss lintas
tokenizer juga tidak dibandingkan langsung sebagai ukuran kualitas.

Kedua adapter diuji dengan set 3 tema + 2 sampiran, seed dan generasi yang sama di
`configs/adapter_suite.yaml`. Sampel kecil tetap eksploratif. `backup_adapter` hanya
mencadangkan training berstatus selesai beserta checkpoint langkah akhir yang sesuai log.
Status dan tautan cadangan dicatat setelah eksekusi serta unggah benar-benar selesai.

Penilaian manual final #37 memerlukan keluaran base/ft dan lembar bersama dari Alif.
Draft catatan AI atas sepuluh keluaran adapter lama disimpan terpisah. Pada 13 Desember
2026 Fajri secara eksplisit menyatakan telah meninjau dan menyetujui catatan/skornya;
asal draft AI dan persetujuan Fajri dicatat. Penilaian final base/ft belum ditandai selesai.

## Notebook VS Code bersama (2026-12-12, Anggota 2)

Handoff v1 (12 Desember 2026): pertahankan GGUF F16 dua shard karena ekspor Q4_K_M
sebelumnya gagal. Semua 63 potongan dan README dibagikan sebagai reader privat kepada
Anggota 3 setelah kontak ditemukan pada commit GitHub proyek organisasi yang sama.
Izin setiap file serta checksum Drive per potongan diverifikasi; hasil penyatuan kedua
shard cocok dengan sumber. Manifest dan petunjuk ada di deploy/. Gmail berhasil terkirim.
Penyelesaian #29 berarti penyerahan dari pengirim; unduhan penerima dan uji Ollama
belum diklaim selesai dan dilanjutkan Anggota 3.

Catatan lanjutan 12 Desember 2026: atas permintaan pengguna, jalur utama tim dipindah ke
notebook VS Code lokal tanpa Docker/Colab wajib. `docs/06_VSCODE.md` menjelaskan kernel
Windows untuk inspeksi dan Linux/WSL2 GPU untuk training. Smoke test memakai config/output
terpisah dari training penuh. Tes memastikan path tetap merujuk root repo ketika modul
dipanggil dari direktori lain. Versi paket aktual disimpan oleh
`pantun.train.runtime_info`. Verifikasi 12 Desember: sel notebook CPU berjalan pada kernel
Jupyter Windows (38 tes), perintah smoke GPU 30 langkah berhasil di WSL dengan train loss
2,9415 dan val loss 2,7640 (455 detik). Hasil smoke memverifikasi jalur eksekusi, bukan kualitas akhir model.

## Validasi status training sebelum ekspor (2026-12-11, Anggota 2)

Keputusan: tulis status `berjalan` ke log sebelum `trainer.train()`, simpan status `selesai` atau `gagal` setelah proses, dan tolak ekspor GGUF jika log tidak ada atau belum berstatus `selesai`. Argumen `--maks-langkah` menerima `-1` untuk training penuh atau bilangan positif untuk smoke test; nilai nol/negatif lain ditolak.

Alasan: sesi GPU dapat terputus, dan adapter lama dapat tertinggal dari percobaan sebelumnya. Status log dan validasi ekspor mencegah hasil parsial diperlakukan sebagai training yang selesai.

## Eksperimen QLoRA penuh dan pemilihan kandidat (2026-12-06, Anggota 2)

Konteks: runtime Unsloth akhirnya berjalan di WSL dengan GPU RTX 4050 Laptop 6 GB. Karena ukuran VRAM, batch per perangkat 1 dan akumulasi 16 dipakai; ini memberi batch efektif 16. Training dijalankan lokal, bukan di Colab.

Keputusan: jalankan dua eksperimen 2 epoch dengan model dasar Llama 3.2 3B Instruct dan LoRA r=16/alpha=16. V1 memakai LR 2e-4. V2 mengubah satu variabel saja: LR 1e-4. Smoke test 30 langkah berhasil.

| eksperimen | model | r/alpha | LR | epoch | train loss akhir | val loss epoch 1 → 2 | durasi | catatan |
|---|---|---:|---:|---:|---:|---:|---:|---|
| llama32-3b-r16-v1 | Llama 3.2 3B Instruct | 16/16 | 2e-4 | 2 | 2.152 | 2.345 → 2.351 | 58,6 menit | 1/5 valid pada sampel eksploratif |
| llama32-3b-r16-lr1e4-v2 | Llama 3.2 3B Instruct | 16/16 | 1e-4 | 2 | 2.284 | 2.397 → 2.375 | 59,2 menit | 0/5 valid pada sampel eksploratif |

Keputusan sementara: pilih v1 karena validation loss lebih rendah dan menghasilkan 1/5 sampel valid dibanding 0/5 pada v2. Ini bukan klaim model memenuhi spesifikasi: sampel kecil, rima berbasis ejaan, dan validitas keseluruhan masih rendah. Irisan sampiran lintas split: audit ulang 17 Desember menemukan 21 train-val, 32 train-test, 6 val-test; rincian ada di `reports/metrics/irisan_sampiran_lintas_split.md`.

Versi runtime yang tercatat: Python 3.12.3, PyTorch 2.14.1+cu132, Unsloth 2026.12.3, Transformers 5.17.0, TRL 1.15.0, bitsandbytes 0.50.2, Triton 3.8.0. xformers tidak kompatibel dengan build torch ini sehingga memakai attention PyTorch biasa.

Dampak: log training dan output lima prompt per adapter ada di `reports/`; config v2 ada di `configs/train_exp2.yaml`. Model/checkpoint tetap di-ignore. Q4_K_M gagal karena quantizer prebuilt tidak jalan di WSL. Converter resmi llama.cpp menghasilkan GGUF F16 dua shard (3.967.111.840 dan 2.466.576.928 byte), tervalidasi dengan GGUFReader (format v3, 255 tensor total). Kedua shard sudah dipecah menjadi 63 bagian dan diunggah ke My Drive. Izin reader Anggota 3 masih menunggu alamat email Google karena akun Drive personal tidak mendukung berbagi domain.

---

## Persiapan eksperimen QLoRA pertama (2026-12-03, Anggota 2)

Konteks: data v3 siap, tetapi training belum pernah dijalankan dan notebook Colab masih memakai URL contoh yang tidak menunjuk ke repo ini.

Keputusan: pertahankan konfigurasi awal Llama 3.2 3B Instruct, QLoRA 4-bit, LoRA r=16/alpha=16, learning rate 2e-4, dan 2 epoch. Notebook diperbaiki agar meng-clone repo resmi, memeriksa data train/val, dan mencatat versi paket. GPU RTX 4050 6 GB tersedia secara lokal; eksperimen aktual kemudian selesai di WSL (bukan Colab).

Alternatif yang ditolak: mengisi loss/kurva/ukuran model tanpa menjalankan eksperimen karena tidak memberi bukti yang dapat direplikasi.

Dampak: notebook dan Bab 3 tutorial diperbarui. Hasil aktual dan status ekspor dicatat pada entri eksperimen 2026-12-06 di atas.

| nama_eksperimen | model | r/alpha | lr | epoch | train loss akhir | val loss terbaik | durasi | catatan |
|---|---|---:|---:|---:|---:|---:|---:|---|
| llama32-3b-r16-v1 | Llama 3.2 3B Instruct | 16/16 | 2e-4 | 2 | 2.152 | 2.345 | 58,6 menit | dijalankan WSL RTX 4050; sampel 1/5 valid |

### [2026-12-03] Profil memori runtime lokal 6 GB — oleh Anggota 2
Konteks: runtime Colab tidak tersedia dari sesi ini. Host lokal memiliki RTX 4050 Laptop 6 GB; GPU berhasil
terlihat di container CUDA melalui WSL, tetapi wheel Unsloth gagal disiapkan di percobaan Windows/WSL.
Keputusan: turunkan batch per perangkat ke 1 dan naikkan akumulasi gradien ke 16 agar batch efektif tetap 16.
Ini memungkinkan uji runtime lokal dengan konfigurasi hemat VRAM tanpa mengganti model, r, learning rate,
epoch, atau target kualitas. Untuk Colab T4, konfigurasi ini tetap valid meski tidak memaksimalkan throughput.
Alternatif yang ditolak: tetap memakai batch 8 pada GPU 6 GB yang berisiko OOM; mengganti model tanpa bukti
komparasi dan tanpa menyelaraskan keputusan tim.
Dampak: `configs/train.yaml` berubah. Belum ada training atau hasil eksperimen; pengaturan ini perlu dicatat
bersama versi library dan metrik setelah runtime berhasil dijalankan.

## Format

```
### [YYYY-MM-DD] Judul singkat — oleh Anggota N
Konteks: kenapa perlu diputuskan
Keputusan: apa yang dipilih
Alternatif yang ditolak: ...
Dampak: file/config yang berubah, perlu training ulang atau tidak
```

Untuk eksperimen training, tambahkan tabel:

| nama_eksperimen | model | r/alpha | lr | epoch | train loss akhir | val loss terbaik | durasi | catatan |
|---|---|---|---|---|---|---|---|---|

---

### [2026-12-02] Penyeimbangan tema di train + kata kunci perpisahan dipersempit — oleh Anggota 1
Konteks: contoh mode tema di train sangat timpang. `umum` 1.026 contoh, sedangkan `perpisahan` 26, atau 39 kali
lipat. Sebelum menggandakan tema kecil, 20 sampel per tema kecil dibaca manual. Label ramadan_lebaran benar
±20/20, jenaka ±17/20, tetapi perpisahan hanya ±8/20 ("terpisah jarak", "dikenang", "anak rantau").
Keputusan:
- Kata kunci perpisahan dipersempit (`berpisah`, `perpisahan`, `selamat jalan`, `selamat tinggal`, …).
  Hasilnya, label perpisahan benar ±17/20, jumlahnya 92 → 32 pantun, dan akurasi lembar uji buta 66% → 68%.
- `build_jsonl.py` menyeimbangkan **contoh mode tema di train saja**: maksimal 500 contoh per tema (diambil acak),
  minimal 150 contoh (diulang), dan satu pantun paling banyak diulang 3 kali. Mode sampiran, val, test, dan
  prompt uji tidak diubah.

| Tema (contoh mode tema di train) | Sebelum | Sesudah |
|---|---|---|
| umum / cinta / nasihat / pendidikan | 1.026 / 725 / 711 / 686 | 500 / 500 / 500 / 500 |
| agama / persahabatan | 486 / 213 | tetap |
| jenaka / ramadan_lebaran / perpisahan | 119 / 81 / 26 | 150 / 150 / 78 |
| **Total contoh train** | 8.146 | **7.150** (tema 3.077 + sampiran 4.073) |

Alternatif yang ditolak:
- Hanya menggandakan tema kecil (umum tetap 1.026, dan pengulangan 6× berisiko dihafal model).
- Hanya memotong tema besar (contoh tema kecil tetap sedikit).
- Menambah data dari sumber lain (lisensi harus dicek dulu, tidak cukup waktu).

Dampak: `data/processed/train.jsonl` berubah. Val/test hanya berubah pada label pantun perpisahan. Prompt uji
tidak berubah. Belum ada model yang dilatih, jadi tidak perlu training ulang. Laporan:
`reports/metrics/seimbang_tema.json` dan grafik `reports/figures/seimbang_tema.png`.

### [2026-12-02] Label tema kata kunci v2 (kata dasar + imbuhan) — oleh Anggota 1
Konteks: cek manual 50 pantun menunjukkan label kata kunci baru benar 56%, dan 35% data jatuh ke `umum`.
Penyebabnya: pencocokan awalan bebas (`setia` cocok "setiap", 41 pantun), `hati` memicu cinta ("rendah hati"),
dan daftar kata kunci terlalu pendek.
Keputusan:
- Kata kunci dicocokkan sebagai kata dasar + imbuhan yang diizinkan (`imbuhan` di `configs/data.yaml`),
  bukan awalan bebas. Frasa didukung (`jatuh hati`, `selamat tinggal`), dan ada `abaikan_frasa` (`terima kasih`).
- Daftar kata kunci diperluas. `hati`, `ingat`, `pergi`, `tinggal`, `bersama`, `pandai`, `maaf` dihapus karena
  terlalu umum. Jika skor seri, tema yang ditulis lebih dulu menang (tema spesifik di atas).
- Akurasi diukur di **lembar uji buta** (50 pantun baru, seed 2026, dilabel tanpa melihat label mesin).
  Lembar 50 pantun pertama dipakai untuk menyetel, jadi angkanya tidak dipakai sebagai hasil.

| | Lama | Baru |
|---|---|---|
| Akurasi lembar uji buta (`cek_label_tema.csv`) | 25/50 (50%) | **33/50 (66%)** |
| Akurasi lembar penyetelan (`cek_manual_data.csv`) | 28/50 (56%) | 41/50 (82%) |
| Porsi `umum` | 35% | 25% |

Alternatif yang ditolak (untuk sekarang): `--metode llm` dengan `qwen2.5:7b`. Laptop Anggota 1 tidak punya GPU
dan model belum terunduh, sehingga melabel 5.092 pantun di CPU makan berjam-jam. Sisa kesalahan memang butuh
pemahaman makna (rayuan tanpa kata "cinta", lelucon tanpa kata "lucu"), jadi LLM tetap menjadi opsi kalau ada
waktu. Lembar uji buta bisa dipakai ulang untuk membandingkan kedua metode secara adil.
Dampak: label di `data/processed/` berubah. Belum ada model yang dilatih, jadi tidak perlu training ulang.

### [2026-12-02] Perbaikan ejaan di clean.py — oleh Anggota 1
Konteks: audit Minggu 1 (`reports/metrics/cek_manual_data.md`) menemukan kata ulang berimbuhan tanpa tanda
hubung (6,0% pantun), nama diri huruf kecil (8,2%), kata depan tergabung "kemana/disini" (2,6%), dan singkatan
"yg/jgn" (0,6%). Singkatan juga membuat suku kata salah hitung ("jgn" = 0 suku kata).
Keputusan:
- Kata ulang berimbuhan diberi tanda hubung ("berlarilari" → "berlari-lari"), tetapi hanya jika kata dasarnya
  ≥ 4 huruf. Dengan dasar 3 huruf terjadi salah ubah seperti "pegangan" → "pegan-gan" dan "tuntunan" → "tun-tunan".
- Pengecualian kata ulang palsu: cincin, rangrang, gonggong, dan lain-lain. Pembersih lama ternyata mengubah
  "cincin" → "cin-cin".
- Singkatan diganti bentuk penuh dan kata depan dipisah **sebelum** cek aturan pantun, supaya suku kata dihitung
  dari tulisan yang benar. Nama diri (Allah, Tuhan, nama hari, beberapa nama tempat) dikapitalkan.
- Kata gaul **dibiarkan**, karena itu gaya pantun jenaka/modern di dataset.
Hasil: kata ulang tanpa hubung 304 → 10 pantun, singkatan 29 → 1, nama diri huruf kecil dan kata depan
tergabung → 0. Jumlah lolos 5.089 → 5.092 (beberapa pantun berubah jumlah suku katanya setelah singkatan
ditulis penuh).
Dampak: `data/processed/` dan `data/eval/prompts_uji.jsonl` dibuat ulang. Isi split berubah karena jumlah
pantun berubah.

### [2026-12-01] Deduplikasi mengabaikan spasi dan tanda hubung — oleh Anggota 1
Konteks: pantun yang hanya beda spasi ("sibunga" / "si bunga") lolos deduplikasi. Pada data 5.162 pantun ada
22 kelompok pantun utuh dan 28 kelompok baris isi yang identik tetapi tersebar di split berbeda.
Keputusan: kunci duplikat di `clean.py` hanya memakai huruf a–z. Yang dipertahankan adalah kemunculan pertama
yang lolos filter.
Alternatif yang ditolak: membuang juga sampiran yang sama dengan isi berbeda (isinya pantun yang berbeda;
masih ada 53 kelompok yang tersebar lintas split, dicatat sebagai masalah terbuka).
Dampak: pantun lolos 5.162 → 5.089, contoh train/val/test 8.142 / 1.016 / 1.020, split dan prompt uji berubah.
Belum ada model yang dilatih, jadi tidak perlu training ulang.

### [2026-12-01] Kerangka repo awal — oleh tim
Konteks: memulai proyek generator pantun.
Keputusan:
- Dataset Sampiran (UI, AGPL-3.0) sebagai sumber utama; dataset pantun Melayu tidak dipakai agar kosakata tidak tercampur.
- Model dasar `unsloth/Llama-3.2-3B-Instruct`, QLoRA r=16, alpha=16, lr 2e-4, 2 epoch, max_seq_len 256.
- Dua mode (tema, sampiran) dalam satu model.
- Filter data: wajib rima a-b-a-b dan 8–12 suku kata (menurut `rules.py`), hapus duplikat persis & duplikat isi.
- `data/processed/` di-commit agar Colab bisa langsung training tanpa mengulang pipeline data.
Alternatif yang ditolak: Gemma 2 9B sebagai model utama (lebih lambat di T4; boleh dipakai sebagai eksperimen pembanding).
Dampak: baseline data 5.162 pantun lolos (lihat `docs/02_DATA_SPEC.md`).

### [2026-12-17] Seed evaluasi base/ft tetap 42 — oleh Alif, Anggota 4

Evaluasi resmi memakai seed tetap 42 untuk setiap prompt dan untuk kedua model. Ini
mempertahankan pasangan input yang sama antara base dan fine-tuned serta cocok dengan
`configs/eval.yaml` dan konfigurasi demo. Seed yang berbeda per prompt tidak diperlukan;
variasi seed antar prompt akan menambah faktor yang tidak relevan pada perbandingan
base/ft. Catat bahwa seed Ollama membuat sampling dapat direproduksi pada runtime/model
yang sama, tetapi tidak menjamin keluaran identik lintas versi runtime atau model.
