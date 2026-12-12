# Kontribusi evaluasi Fajri

`draft_penilaian_adapter_fajri.csv` berisi catatan dan **usulan skor dari AI** untuk
ditinjau Fajri atas 10 keluaran eksploratif dua adapter Llama terdahulu. Kolom
`disetujui_fajri` masih `belum`; skor ini bukan bukti bahwa Fajri sudah memberi
penilaian manusia. Untuk mode sampiran, skor tema dikosongkan karena tidak ada
tema yang diminta secara eksplisit.

Skala usulan draft: 1 tidak sesuai/tidak jelas, 3 sebagian sesuai/dapat dipahami
dengan masalah, 5 sesuai/jelas; 2 dan 4 berada di antaranya. Skala ini adalah catatan
eksploratif, bukan pengganti rubrik penilaian final yang disepakati kelompok.

File ini tidak menggantikan `penilaian_manual.csv` final pada issue #37, yang
memerlukan pasangan keluaran base/ft serta penilaian keempat anggota. Keluaran
final dan lembar bersama belum ditemukan pada repo/Drive yang diperiksa. Fajri
akan mengisi bagiannya setelah Alif (Anggota 4) membagikan bahan tersebut.

Temuan awal yang dapat dipakai Fajri membahas hasil: output v1 kadang melenceng
dari tema; contoh pendidikan mengandung kata tidak bermakna; contoh sampiran
terakhir lolos aturan ejaan tetapi hubungan isi lemah. V2 punya contoh nasihat
pendidikan yang jelas, tetapi tidak lolos seluruh aturan struktur/rima. Ini
menunjukkan loss dan metrik otomatis tidak cukup menggantikan penilaian makna.
