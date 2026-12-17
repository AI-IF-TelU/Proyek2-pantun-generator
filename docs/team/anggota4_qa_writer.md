# Anggota 4 ? Technical Writer & QA Engineer

**Nama:** Muhammad Alif Italiano Syaiza (103012400321) ? **Akun GitHub:** alifitaliano

## Tanggung jawab
Mengukur kualitas model sebelum/sesudah, menyusun tutorial yang dapat direplikasi,
menjaga progres, dan mengoordinasikan penilaian manual. Tenggat tercatat 17 Desember
2026; tanggal presentasi belum dikonfirmasi dan tidak diisi.

## File yang dimiliki

| File | Tanggung jawab |
|---|---|
| `src/pantun/eval/*.py` | Generasi dan penilaian otomatis |
| `configs/eval.yaml` | Nama model, parameter generasi, jalur prompt/output |
| `reports/metrics/`, `reports/eval/` | Hasil, provenance, analisis evaluasi |
| `tutorial/TUTORIAL.md` | Bab 0, 1, 6, 7, 8 dan penyuntingan akhir |
| `docs/04_PROGRESS.md` | Status dan bukti lintas anggota |

## Pemetaan acceptance criteria ? pekerjaan ? bukti ? status

| Issue | Acceptance criteria | Bukti/pekerjaan | Status berbasis bukti |
|---|---|---|---|
| #3 | Semua anggota menjalankan pytest di laptop masing-masing | Host Alif: 82 passed (17 Desember); bukti anggota lain tetap pada checklist issue | Alif selesai; issue tim tetap terbuka |
| #9 | Tenggat dan tanggal presentasi tercatat | Tenggat 17 Desember di `docs/04_PROGRESS.md`; presentasi belum terkonfirmasi | Sebagian; issue tetap terbuka |
| #10, #11 | Generasi base lengkap; baca 20 output dan catat pola aktual | Ollama/model tidak tersedia di host QA; tidak ada output final untuk dibaca | Terblokir; tidak boleh direka |
| #22, #23 | Kerangka dan Bab 1 tutorial | Bab 0/1 lengkap, tautan repo/perintah clone nyata, arsitektur tertaut | Selesai di branch PR #63; menunggu merge |
| #25 | Ukur dan tindak lanjuti irisan sampiran | `reports/metrics/irisan_sampiran_lintas_split.md`: 21 train-val, 32 train-test, 6 val-test; 3/50 prompt sampiran overlap | Pengukuran selesai; keputusan data milik bersama Taura/Alif masih terbuka |
| #36, #38, #39 | Evaluasi ft, skor, contoh terbaik/gagal, Bab 6 | Implementasi validasi siap; tidak ada batch resmi 100+100 | Terblokir oleh Ollama/model dan output |
| #37 | Empat anggota menilai pasangan output final dan rata-rata dihitung | Dukungan empat slot bernama dan penyimpanan skor tersedia di `score.py`; sampel final belum ada, belum dikirim | Terbuka; tidak ada skor manusia yang dibuat |
| #43 | Video dan slide demo | Tautan Drive Haikal diperiksa; deck utama 20 slide menggabungkan 11 slide deployment dan 9 slide data/training/evaluasi | Artefak tersedia; issue bersama tetap menunggu konfirmasi anggota/merge |
| #44, #45 | Minimal 8 troubleshooting dan pembagian peran akurat | Bab 7 memiliki 17 kasus data/training/deploy/evaluasi/instalasi/QA; Bab 8 memetakan kontribusi berdasar repo/progres | Selesai di branch PR #63; menunggu merge |
| #46, #47 | Replikasi tutorial dari lingkungan bersih dan review silang semua anggota | Clone remote bersih: upgrade pip, instal requirements/editable, 82 tes lulus; tutorial Bab 2 pernah direview Haikal/Fajri. Replay model/Ollama seluruh tutorial dan review semua anggota belum dilakukan | Sebagian/terbuka |
| #48 | Ekspor PDF atau media publikasi | `tutorial/Presentasi_Utama_Pantun.pptx`, 20 slide; dapat dibuat ulang dengan `python tutorial/build_presentation.py` | Media presentasi tersedia di branch; menunggu merge |
| #49 | Pengumpulan dilakukan dengan tujuan dan otorisasi jelas | Tidak ada bukti pengumpulan atau tujuan portal di repo | Belum submitted; jangan ditandai selesai |

## Checklist kerja

- [x] Sinkronkan `docs/alif-eval` dengan `origin/main` tanpa reset/force push; pertahankan commit `3a9f1e0` dan `c3840cd`.
- [x] Perkuat validasi jumlah/ID/prompt/tag/model/config/output/latensi dan checksum manifest sebelum skor.
- [x] Teruskan sampiran input pada parser; pertahankan hasil perbaikan Fajri di seluruh pemanggil.
- [x] Buat slot kosong bernama Taura, Fajri, Haikal, Alif dan jaga skor lama saat lembar dibuat ulang.
- [x] Tulis Bab 0, 1, 6 (metode/status yang dapat dibuktikan), 7, 8; update tutorial, skema dan progres.
- [x] Ukur irisan sampiran terhadap data committed tanpa mengubah split.
- [x] Uji suite CPU: `python -m pytest -q` — 82 passed.
- [x] Buat deck utama 20 slide dan verifikasi file PPTX dapat dibuka parser; tautan slide/video deployment dapat diakses.
- [ ] Jalankan evaluasi resmi 100 prompt per model, baca 20 output base, pilih contoh aktual, simpan raw di storage tim.
- [ ] Bagikan lembar final dan kumpulkan nilai aktual semua anggota; hitung rata-rata dari jawaban yang benar-benar diterima.
- [ ] Replikasi seluruh tutorial dari checkout bersih; ekspor PDF jika format itu diminta.
- [ ] Merge PR #63 setelah review; update Project #1 dan status issue berdasarkan kriteria setelah integrasi.
- [ ] Submit tugas hanya setelah tujuan/otorisasi jelas dan ada bukti.

## Kriteria dan rubrik evaluasi

| Metrik | Arti |
|---|---|
| format_patuh | Output hanya berupa jawaban pantun dengan format yang diminta |
| empat_baris / rima_abab / suku_kata_ok | Struktur, kecocokan rima, dan perkiraan suku kata menurut `rules.py` |
| valid | Empat baris, rima ABAB, dan semua baris 8?12 suku kata |
| orisinal | Output valid tidak sama persis setelah normalisasi dengan sampel tema train; bukan deteksi parafrasa |
| latensi_rata_detik | Waktu rata-rata panggilan Ollama pada prompt yang diuji; bukan benchmark lintas laptop |
| skor tema/makna (manual 1?5) | Penilaian manusia; dilarang mengisi atas nama penilai lain |

Rubrik manual: 1 tidak sesuai/tidak masuk akal; 2 banyak masalah; 3 sebagian sesuai/cukup masuk akal; 4 sesuai dengan masalah kecil; 5 sangat sesuai dan koheren. Nilai rata-rata hanya dihitung dari isian nyata.

## Pertanyaan presentasi

- Bagaimana prompt dan parameter membuat perbandingan seadil mungkin?
- Apa yang tidak dapat disimpulkan dari rima ejaan, hitung suku kata, dan metrik orisinal?
- Mengapa penilaian manusia tetap diperlukan untuk tema dan makna?
- Bagaimana irisan sampiran dan perbedaan Q4_K_M/F16 membatasi interpretasi?
