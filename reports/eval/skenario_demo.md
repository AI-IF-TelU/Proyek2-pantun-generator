# Skenario demo: hasil mentah kedua model

Dibuat oleh `python -m pantun.deploy.skenario_demo`. Parameter generasi sama dengan UI (`configs/eval.yaml`, seed tetap). Ini sampel kecil untuk memilih contoh demo, bukan evaluasi; metrik resmi ada di keluaran `pantun.eval.score` (Anggota 4).

| id | prompt | tag | valid | rima | suku kata | format bersih | detik |
|---|---|---|---|---|---|---|---:|
| uji-tema-000 | ramadan_lebaran | base | tidak | an-at-ar-i | [9, 11, 9, 9] | ya | 21.28 |
| uji-tema-000 | ramadan_lebaran | ft | tidak | a-ur-a-ar | [10, 10, 14, 12] | ya | 51.22 |
| uji-tema-001 | agama | base | tidak | i-at-at-a | [9, 7, 8, 8] | ya | 22.82 |
| uji-tema-001 | agama | ft | tidak | - | - | tidak | 53.91 |
| uji-tema-002 | pendidikan | base | tidak | a-a-i-a | [13, 11, 11, 9] | ya | 23.82 |
| uji-tema-002 | pendidikan | ft | ya | a-i-a-i | [8, 10, 8, 9] | ya | 56.32 |
| uji-tema-003 | perpisahan | base | tidak | i-a-u-i | [10, 10, 9, 10] | ya | 22.18 |
| uji-tema-003 | perpisahan | ft | tidak | ang-a-ang-i | [10, 10, 12, 14] | ya | 49.78 |
| uji-tema-004 | persahabatan | base | tidak | as-i-an-a | [13, 13, 12, 13] | ya | 22.74 |
| uji-tema-004 | persahabatan | ft | tidak | u-ah-u-ang | [11, 9, 8, 11] | ya | 54.61 |
| uji-tema-005 | jenaka | base | tidak | i-it-ah-a | [9, 8, 9, 7] | ya | 22.69 |
| uji-tema-005 | jenaka | ft | ya | u-a-u-a | [8, 8, 10, 10] | ya | 54.25 |
| uji-tema-006 | cinta | base | tidak | ang-u-u-uh | [9, 9, 8, 5] | ya | 21.84 |
| uji-tema-006 | cinta | ft | tidak | an-ir-ar-an | [9, 10, 11, 17] | ya | 49.48 |
| uji-tema-007 | nasihat | base | tidak | a-a-u-i | [11, 10, 9, 9] | ya | 21.39 |
| uji-tema-007 | nasihat | ft | tidak | ar-ang-i-ang | [10, 11, 14, 12] | ya | 49.64 |
| uji-smp-000 | Anak itu banyak tingkah dan polah, / Jiga jarang mengingat Tuhan, | base | tidak | ah-an-ah-ah | [11, 9, 15, 13] | ya | 44.16 |
| uji-smp-000 | Anak itu banyak tingkah dan polah, / Jiga jarang mengingat Tuhan, | ft | tidak | ah-an-ah-a | [11, 9, 9, 11] | ya | 48.39 |
| uji-smp-001 | Pergi ke pantai untuk berenang, / Habis berenang basah sekali, | base | tidak | ang-i-ang-a | [10, 10, 9, 12] | ya | 21.31 |
| uji-smp-001 | Pergi ke pantai untuk berenang, / Habis berenang basah sekali, | ft | tidak | ang-i-a-a | [10, 10, 11, 12] | ya | 59.39 |
| uji-smp-002 | Siapa orang melukis batik, / Kainnya bagus dari pekalongan, | base | tidak | ik-an-ik-an | [10, 10, 7, 11] | ya | 25.76 |
| uji-smp-002 | Siapa orang melukis batik, / Kainnya bagus dari pekalongan, | ft | tidak | ik-an-at-an | [10, 10, 10, 13] | ya | 49.28 |
| uji-smp-003 | Gemuruh tubuh bukan kepalang, / Diasah lembing berkilat-kilat, | base | ya | ang-at-ang-at | [10, 10, 10, 10] | tidak | 25.68 |
| uji-smp-003 | Gemuruh tubuh bukan kepalang, / Diasah lembing berkilat-kilat, | ft | tidak | ang-at-i-a | [10, 10, 10, 11] | ya | 87.51 |
| uji-smp-004 | Kucing bermain mengejar tali, / Kera terbelalak melihat setan, | base | tidak | i-an-i-a | [9, 11, 10, 12] | ya | 24.75 |
| uji-smp-004 | Kucing bermain mengejar tali, / Kera terbelalak melihat setan, | ft | ya | i-an-i-an | [9, 11, 11, 10] | ya | 62.19 |

## Output lengkap

### uji-tema-000 · base (`llama3.2:3b`)

```
Kemenangan tak terlupakan
Hari raya ini penuh semangat
Kemenangan hati bersinar
Kemenangan hidup kembali
```

### uji-tema-000 · ft (`pantun-llama32`)

```
Berjalan-jalan ke pasar raya,
Membeli bumbu dan juga sayur,
Selamat berpuasa kawan-kawan semua,
Semoga puasanya selalu lancar.
```

### uji-tema-001 · base (`llama3.2:3b`)

```
Dengan doa yang tulus hati
Maka roh tak terlihat
Di sorga yang indah tempat
Rahmat Allah sama-sama
```

### uji-tema-001 · ft (`pantun-llama32`)

```
Anak lelaki namanya rahmat,
Tentu kawan sedang bermain,
Jikalau kau ingin mempertahankan akhlak,
Rajinlah membaca dan berpuasa.
```

### uji-tema-002 · base (`llama3.2:3b`)

```
Ketika hati masih muda dan ceria
Di sekolah sains dan matematika
Hati belajar berjiwa, bermimpi
Dan menjadi ilmu yang mulya
```

### uji-tema-002 · ft (`pantun-llama32`)

```
Anak raja bermain kuda,
Mereka pergi membeli roti,
Banyaknya ilmu baik guna,
Pula yang baik bagaikan hati.
```

### uji-tema-003 · base (`llama3.2:3b`)

```
Kau pergi, aku tinggal sendiri
Di ruang kosong, hati berduka
Aku masih ingat senyummu
Dan saat kita bertemu lagi
```

### uji-tema-003 · ft (`pantun-llama32`)

```
Anak jalan bermain layang-layang,
Hari gembira di hari raya,
Perpisahan selalu membuat sayang,
Tapi ingatlah kita akan bertemu lagi.
```

### uji-tema-004 · base (`llama3.2:3b`)

```
Persahabatan seperti angin yang bebas
Kita saling menemani setiap hari
 Bersama kita segala beban ringan
Persahabatan yang abadi selamanya
```

### uji-tema-004 · ft (`pantun-llama32`)

```
Anak laki-laki memakai baju,
Lari terus-terus ke sawah,
Sahabat di malam minggu,
Berbagi cerita dan rambut panjang.
```

### uji-tema-005 · base (`llama3.2:3b`)

```
Ayam lompat tinggi sekali
Tiba-tiba naik ke langit
Jadi kupu-kupu tak pernah
Lupa bentuk tubuhnya
```

### uji-tema-005 · ft (`pantun-llama32`)

```
Buah jeruk buah duku,
Tidak lupa buah nangka,
Biarlah jenaka aku rindu,
Biarlah lucu aku tertawa.
```

### uji-tema-006 · base (`llama3.2:3b`)

```
Cinta manis manisnya sayang
Membawa senyum di wajahku
Hari-hari yang berseru
Sayangmu yang jauh
```

### uji-tema-006 · ft (`pantun-llama32`)

```
Anak jatuh di atas papan,
Papan kecil lemas terkena air,
Kutunggak ujian kagak belajar,
Sejak ujian aku nggak kenal rindu gak punya teman.
```

### uji-tema-007 · base (`llama3.2:3b`)

```
Hidup ini singkat dan sederhana
Pernah bercanda, jangan terluka
Jika tidak selalu tahu
Keseimbangan adalah kunci
```

### uji-tema-007 · ft (`pantun-llama32`)

```
Anak lelaki bernama mawar,
Hanya berusak ke tanaman kacang,
Jangan pernah buang sampah sembari sembari,
Karena itu jahat alam sekitang.
```

### uji-smp-000 · base (`llama3.2:3b`)

```
Kemuliaan yang diperlambatkan dengan lapah,
Jika tidak berdoa, mata akan binah.
```

### uji-smp-000 · ft (`pantun-llama32`)

```
Siapa ingin cepat berkah,
Minta maaf cepatnya menerima.
```

### uji-smp-001 · base (`llama3.2:3b`)

```
Aku tidak bisa berenang,
Kembali ke rumah dengan bahagia.
```

### uji-smp-001 · ft (`pantun-llama32`)

```
Sebelum makan harus berpuasa,
Nanti nangis bila malas berpuasa.
```

### uji-smp-002 · base (`llama3.2:3b`)

```
Menggambar motif cantik,
Dari desain yang asli bergantongan.
```

### uji-smp-002 · ft (`pantun-llama32`)

```
Siapa orang mengenal nikmat,
Hidup akan lembut tak akan terlupakan.
```

### uji-smp-003 · base (`llama3.2:3b`)

```
Sampiran:
Gemuruh tubuh bukan kepalang,
Diasah lembing berkilat-kilat,

Isi:
Bunyi pedih mengguncang jiwa,
Mata memandang sang pemenang.
```

### uji-smp-003 · ft (`pantun-llama32`)

```
Cintamu terbayang bukan mimpi,
Diam-diam kini terasa nyata.
```

### uji-smp-004 · base (`llama3.2:3b`)

```
Tali menempel di pohon tinggi,
Kera berlari dengan hati gembira,
```

### uji-smp-004 · ft (`pantun-llama32`)

```
Tidak bisa menahan rasa hati,
Melihat sanggupun bermain kawan.
```
