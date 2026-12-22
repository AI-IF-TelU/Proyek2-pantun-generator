# Draf Bab 0 dan Bab 6 untuk Alif

**Status:** draf AI atas permintaan Taura (22 Desember 2026), belum diperiksa Alif. `TUTORIAL.md` belum diubah.
Angkanya diambil dari `reports/metrics/eval_{base,ft}.json`, `analisis_gagal_data.json`, dan manifest evaluasi.
Setelah isinya dipindahkan ke `TUTORIAL.md`, file ini bisa dihapus.

**Sebelum dipakai, Alif perlu:**
- [ ] Mencocokkan contoh pantun di 6.3 dengan output mentah dari Haikal. Teks di sini adalah hasil parser, bukan teks mentah.
- [ ] Membaca sendiri minimal 20 output base dan mengoreksi pola yang ditulis di 6.3.
- [ ] Mengisi rata-rata di 6.4 setelah semua penilai masuk.

---

## Bab 0: ganti paragraf pertama

Proyek menghasilkan aplikasi lokal yang membandingkan `llama3.2:3b` (base) dengan `pantun-llama32` (fine-tuned).
Demo Gradio mendukung tema dan kelanjutan sampiran; contoh layar tersedia pada
[Bab 5](#5-demo-sebelum-vs-sesudah).

Pada evaluasi resmi 100 prompt, pantun yang lolos semua aturan otomatis (empat baris, rima a-b-a-b, 8–12 suku kata)
naik dari **5% menjadi 23%**. Rima yang benar naik dari 6% menjadi 25%. Artinya model lebih memahami bentuk pantun,
tetapi sekitar tiga dari empat hasilnya masih belum memenuhi aturan. Rinciannya ada di [Bab 6](#6-evaluasi).

> Paragraf tentang deck presentasi dan perbedaan kuantisasi tetap dipakai.

## Bab 1: tambahkan diagram

Panduan dosen meminta arsitektur dan ilustrasi di tutorial. Salin blok `mermaid` dari `docs/01_ARCHITECTURE.md` ke
Bab 1, setelah paragraf kedua. GitHub menampilkannya sebagai gambar. Kalau tutorial diekspor ke PDF, periksa bahwa
diagramnya ikut tampil.

## Bab 6.3: ganti seluruh isinya

### 6.3 Hasil dan contoh keluaran

Evaluasi resmi dijalankan Haikal pada 17 Desember 2026 dengan Ollama 0.40.22 di Windows 11. Setiap model menjawab
100 prompt yang sama dengan seed 42. Tidak ada keluaran kosong atau error.

| Metrik | Base | Fine-tuned |
|---|---:|---:|
| format_patuh (%) | 93,0 | 95,0 |
| empat_baris (%) | 100,0 | 95,0 |
| rima_abab (%) | 6,0 | 25,0 |
| suku_kata_ok (%) | 60,0 | 72,0 |
| **valid (%)** | **5,0** | **23,0** |
| orisinal (%) | 5,0 | 23,0 |
| latensi rata-rata (detik) | 2,45 | 3,56 |

| Valid per mode (%) | Base | Fine-tuned |
|---|---:|---:|
| Tema (50 prompt) | 8,0 | 22,0 |
| Sampiran (50 prompt) | 2,0 | 24,0 |
| Sampiran tanpa 3 prompt yang beririsan dengan train (47 prompt) | 2,1 | 21,3 |

Latensi mencakup pemuatan model pada panggilan pertama (20,1 detik untuk base, 57,4 detik untuk fine-tuned). Tanpa
panggilan pertama, rata-ratanya 2,27 dan 3,02 detik.

**Skor tema berasal dari 13 pantun, bukan 50.** Prompt tema hanya punya 13 variasi, dan prompt yang sama dengan seed
yang sama menghasilkan pantun yang sama persis. Kalau setiap pantun dihitung sekali, yang valid adalah 2 dari 63
(3,2%) untuk base dan 15 dari 63 (23,8%) untuk fine-tuned. Kesimpulannya tetap sama.

**Tiga contoh terbaik dari model fine-tuned.** Ketiganya valid dan maknanya cukup jelas. Dua baris pertama adalah
sampiran dari prompt.

| ID | Pantun | Catatan |
|---|---|---|
| `uji-smp-045` | Rambut hitam anggun rupanya,<br>Sehalus bulu burung merpati,<br>Berbuat baik kepada sesama,<br>Agar hidup dihormati rezeki. | Nasihatnya jelas; "dihormati rezeki" janggal |
| `uji-smp-029` | Cari rumput untuk makan sapi,<br>Dicari ke ladang seberang,<br>Dengan rajin belajarlah lagi,<br>Jangan lupa untuk merancang. | Ajakan belajar jelas; "merancang" tanpa objek |
| `uji-smp-026` | Kalau anda lagi di pantai,<br>Tidak lupa menggelar tikar,<br>Jika ingin menjadi pandai,<br>Belajarlah dengan tekun dan harar. | Pesannya jelas; "harar" tampak tidak bermakna |

**Dua contoh gagal dari model fine-tuned.**

| ID | Pantun | Masalah |
|---|---|---|
| `uji-tema-006` (cinta) | Anak jatuh di atas papan,<br>Papan kecil lemas terkena air,<br>Kutunggak ujian kagak belajar,<br>Sejak ujian aku nggak kenal rindu gak punya teman. | Rima salah, baris 4 berisi 17 suku kata, dan isinya soal ujian |
| `uji-tema-011` (kesehatan) | Anak jauh di tanah jadi,<br>Hutang tak membayar hutangnya,<br>Jagalah diri jadi jauh dari,<br>Zat maksiat yang mengusiknya. | **Lolos semua aturan otomatis**, tetapi tidak membahas kesehatan |

**Pola keluaran model dasar** (dibaca dari 63 keluaran unik):
- Rima hampir selalu meleset: 60 dari 63 tidak berpola a-b-a-b.
- Pada mode sampiran, jawabannya sering melanjutkan cerita sampiran, bukan memberi isi. Contohnya `uji-smp-029`:
  "Jika dijumpai, jangan terburu, / Nanti sapinya siap dimakan."
- Temanya lebih sering tepat daripada model fine-tuned, terutama untuk tema di luar label seperti teknologi dan
  olahraga.

**Pola kegagalan model fine-tuned:** 44 dari 63 keluaran unik gagal di rima, terutama yang berakhiran konsonan.
Kelima tema di luar label dijawab dengan isi yang tidak sesuai. Analisis lengkapnya ada di
`reports/metrics/analisis_gagal_data.md`.

## Bab 6.4: tambahkan di akhir

**Status 22 Desember 2026: 1 dari 4 penilai sudah masuk.** Rata-rata akhir belum dihitung.

| Penilai (63 pasang unik, skala 1–5) | Tema base | Tema fine-tuned | Makna base | Makna fine-tuned |
|---|---:|---:|---:|---:|
| Taura (draf AI yang ditinjau dan disetujui Taura) | 4,31 | 2,69 | 2,46 | 3,02 |
| Fajri | | | | |
| Haikal | | | | |
| Alif | | | | |

Skor tema hanya diisi untuk mode tema (13 pasang), karena prompt sampiran tidak meminta tema.

> Tentukan juga apakah rata-rata dihitung dari 63 pasang unik atau 100 baris, dan pakai cara yang sama untuk semua penilai.

## Perbaikan kecil

| Lokasi di `TUTORIAL.md` | Tertulis | Seharusnya |
|---|---|---|
| Bab 1, paragraf pertama | `8?12 suku kata` | 8–12 suku kata |
| Bab 6.2, baris `suku_kata_ok` | `8?12 suku kata` | 8–12 suku kata |
| Bab 6.5, paragraf pertama | `train?val`, `train?test`, `val?test` | train–val, train–test, val–test |
| Bab 6.5, paragraf pertama | "tanpa keputusan Anggota 1" | Keputusan sudah ada (#25): split tidak diubah dan dicatat sebagai keterbatasan |
| Bab 9 | Unsloth dan Ollama tercantum dua kali | Hapus salah satunya |

Slide utama (`tutorial/build_presentation.py`, sekitar baris 67) juga masih menulis bahwa hasil menunggu generasi final. Perbarui
kalau slide ikut dikumpulkan.
