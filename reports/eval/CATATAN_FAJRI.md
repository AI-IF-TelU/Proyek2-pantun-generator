# Kontribusi evaluasi Fajri

## Pembaruan 24 Desember 2026 — batch resmi

Evaluasi resmi 100 prompt per model sekarang tersedia pada laporan metrik main
bc23d7ef. Fajri menyiapkan [draf batch resmi](draft_penilaian_resmi_fajri.md) dan
[CSV](draft_penilaian_resmi_fajri.csv) dari 100 pasangan pantun ter-parsing pada
laporan itu. Ini bantuan AI **belum ditinjau/disetujui manusia**; #37 belum dicentang.
Sumber, status dan hash ada di penilaian_resmi_fajri_provenance.json.
Raw grup/CSV bersama tidak ada di checkout ini. Review silang tambahan Bab 6 Alif
dan batas validasinya ada di [laporan review](REVIEW_BAB6_FAJRI.md).

## Catatan historis 13 Desember 2026 — sepuluh sampel eksploratif

`draft_penilaian_adapter_fajri.csv` berisi catatan dan **usulan skor dari AI** atas
10 keluaran eksploratif dua adapter Llama terdahulu. Pada 13 Desember 2026, Fajri
mengonfirmasi telah meninjau dan menyetujuinya dalam percakapan. Kolom
`disetujui_fajri` sekarang `ya`; asal draft AI dan persetujuan Fajri tetap dicatat.
Untuk mode sampiran, skor tema dikosongkan karena tidak ada
tema yang diminta secara eksplisit.

Skala usulan draft: 1 tidak sesuai/tidak jelas, 3 sebagian sesuai/dapat dipahami
dengan masalah, 5 sesuai/jelas; 2 dan 4 berada di antaranya. Skala ini adalah catatan
eksploratif, bukan pengganti rubrik penilaian final yang disepakati kelompok.

File ini tidak menggantikan `penilaian_manual.csv` final pada issue #37, yang
memerlukan pasangan keluaran base/ft serta penilaian keempat anggota. Keluaran
final dan lembar bersama belum ditemukan pada repo/Drive yang diperiksa. Kontribusi
10 sampel ini sudah ditinjau Fajri; bagian final pada bahan base/ft yang sama
akan dilengkapi setelah Alif (Anggota 4) membagikannya.

Temuan awal yang dapat dipakai Fajri membahas hasil: output v1 kadang melenceng
dari tema; contoh pendidikan mengandung kata tidak bermakna; contoh sampiran
terakhir lolos aturan ejaan tetapi hubungan isi lemah. V2 punya contoh nasihat
pendidikan yang jelas, tetapi tidak lolos seluruh aturan struktur/rima. Ini
menunjukkan loss dan metrik otomatis tidak cukup menggantikan penilaian makna.
