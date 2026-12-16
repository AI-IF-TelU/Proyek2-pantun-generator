# Skenario demo: hasil mentah kedua model

Dibuat oleh `python -m pantun.deploy.skenario_demo`. Parameter generasi sama dengan UI (`configs/eval.yaml`, seed tetap). Ini sampel kecil untuk memilih contoh demo, bukan evaluasi; metrik resmi ada di keluaran `pantun.eval.score` (Anggota 4).

| id | prompt | tag | valid | rima | suku kata | format bersih | detik |
|---|---|---|---|---|---|---|---:|
| uji-tema-008 | lingkungan | base | tidak | u-i-u-ah | [8, 9, 8, 9] | ya | 20.67 |
| uji-tema-008 | lingkungan | ft | tidak | a-al-a-a | [9, 8, 8, 10] | ya | 73.76 |
| uji-tema-009 | teknologi | base | tidak | u-am-ih-i | [8, 10, 9, 10] | ya | 2.43 |
| uji-tema-009 | teknologi | ft | tidak | in-a-in-ah | [10, 10, 9, 8] | ya | 3.4 |
| uji-tema-010 | olahraga | base | tidak | i-ak-ah-ah | [13, 11, 9, 11] | ya | 2.35 |
| uji-tema-010 | olahraga | ft | tidak | a-as-a-at | [10, 11, 10, 12] | ya | 3.57 |
| uji-tema-011 | kesehatan | base | tidak | a-at-in-i | [12, 15, 12, 15] | ya | 2.48 |
| uji-tema-011 | kesehatan | ft | ya | i-a-i-a | [8, 9, 8, 9] | ya | 3.31 |
| uji-tema-012 | kemerdekaan | base | tidak | at-ir-an-u | [11, 11, 12, 13] | ya | 2.38 |
| uji-tema-012 | kemerdekaan | ft | tidak | at-ang-ut-a | [10, 11, 10, 10] | ya | 3.95 |
| uji-smp-005 | Pohon selasih tumbuh melata, / Tumbuh perdu jauh di sana, | base | tidak | a-a-as-ut | [10, 8, 12, 9] | ya | 2.25 |
| uji-smp-005 | Pohon selasih tumbuh melata, / Tumbuh perdu jauh di sana, | ft | ya | a-a-a-a | [10, 8, 9, 10] | ya | 3.09 |
| uji-smp-006 | Jalan jalan ke kota makassar, / Singgah sebentar di panakkukang, | base | tidak | ar-ang-ah-ah | [10, 10, 10, 10] | ya | 2.36 |
| uji-smp-006 | Jalan jalan ke kota makassar, / Singgah sebentar di panakkukang, | ft | tidak | ar-ang-a-ur | [10, 10, 15, 10] | ya | 3.69 |
| uji-smp-007 | Memasang foto tempatnya di dinding, / Membawa mobil untuk dilelang, | base | tidak | ing-ang-up-an | [11, 10, 11, 10] | ya | 2.17 |
| uji-smp-007 | Memasang foto tempatnya di dinding, / Membawa mobil untuk dilelang, | ft | tidak | ing-ang-an-a | [11, 10, 10, 10] | ya | 3.26 |
| uji-smp-008 | Tiap pagi pergi ke sawah, / Mencari rezeki untuk keluarga, | base | tidak | ah-a-ar-i | [9, 12, 11, 10] | ya | 2.27 |
| uji-smp-008 | Tiap pagi pergi ke sawah, / Mencari rezeki untuk keluarga, | ft | tidak | ah-a-ab-a | [9, 12, 9, 12] | ya | 2.8 |
| uji-smp-009 | Merdu nyanyian alam semesta, / Hujan jatuh padamkan api, | base | tidak | a-i-i-i | [10, 9, 9, 8] | ya | 2.19 |
| uji-smp-009 | Merdu nyanyian alam semesta, / Hujan jatuh padamkan api, | ft | tidak | a-i-a-a | [10, 9, 12, 13] | ya | 2.86 |
| uji-smp-010 | Menjual jamu di tepi jalan, / Jamu dibeli cucilah piring, | base | tidak | an-ing-ik-ak | [10, 10, 10, 9] | ya | 2.34 |
| uji-smp-010 | Menjual jamu di tepi jalan, / Jamu dibeli cucilah piring, | ft | tidak | an-ing-in-in | [10, 10, 8, 8] | ya | 2.68 |
| uji-smp-011 | Berlayar ke pulau bekal, / Bawa siraut dua tiga, | base | tidak | al-a-an-a | [8, 8, 7, 10] | ya | 2.19 |
| uji-smp-011 | Berlayar ke pulau bekal, / Bawa siraut dua tiga, | ft | tidak | al-a-ar-a | [8, 8, 10, 11] | ya | 3.04 |
| uji-smp-012 | Bunga sekuntum boleh di ikat, / Bunga dahlia hanya sebatang, | base | tidak | at-ang-al-is | [10, 10, 9, 11] | ya | 2.19 |
| uji-smp-012 | Bunga sekuntum boleh di ikat, / Bunga dahlia hanya sebatang, | ft | tidak | at-ang-i-ab | [10, 10, 9, 12] | ya | 2.87 |
| uji-smp-013 | Jikalau ada kasur yang basah, / Jemurlah ia di tanah datar, | base | tidak | ah-ar-ir-ing | [10, 10, 10, 9] | ya | 2.2 |
| uji-smp-013 | Jikalau ada kasur yang basah, / Jemurlah ia di tanah datar, | ft | tidak | ah-ar-ah-i | [10, 10, 10, 12] | ya | 2.73 |
| uji-smp-014 | Makan bakso tambah cuka, / Tumpah airnya jadi basah, | base | tidak | a-ah-am-a | [8, 8, 10, 11] | ya | 2.2 |
| uji-smp-014 | Makan bakso tambah cuka, / Tumpah airnya jadi basah, | ft | ya | a-ah-a-ah | [8, 8, 9, 11] | ya | 2.75 |

## Output lengkap

### uji-tema-008 · base (`llama3.2:3b`)

```
Di hutan yang hijau biru
Makanan burung dalam tali
Bumi yang indah, hatimu
Bersihlah, oh bumi, bersihlah!
```

### uji-tema-008 · ft (`pantun-llama32`)

```
Anak kelinci jadi rusa,
Makan bawang yang dikepal,
Banyak kota yang terasa,
Ada di kota yang kita punya.
```

### uji-tema-009 · base (`llama3.2:3b`)

```
Di komputer layar biru
Ku bekerja sampai jatuh malam
Dengan kecepatan yang canggih
Maka aku bisa menguasai
```

### uji-tema-009 · ft (`pantun-llama32`)

```
Anak laki-laki memakai kain,
Memakai kain di atas kepala,
Belajarlah selalu rajin,
Rajin-jajin di sekolah.
```

### uji-tema-010 · base (`llama3.2:3b`)

```
Di lapangan sepak bola aku berlari
Genta dan dedikasi aku ajak
Kemanapun aku berpindah
Semangatku tetap tak pernah kalah
```

### uji-tema-010 · ft (`pantun-llama32`)

```
Bermain kelereng di atas meja,
Kelereng terhanyut ke dalam gelas,
Melihat teman berdiri bangsa,
Hatiku ikut berdiri berserikat.
```

### uji-tema-011 · base (`llama3.2:3b`)

```
Jantung yang sehat, hati yang bahagia
Ragam penyakit tidak akan menemukan tempat
Bersihkan tubuh dari kotor dan toksin
Kesehatan yang baik akan selalu memadati
```

### uji-tema-011 · ft (`pantun-llama32`)

```
Anak jauh di tanah jadi,
Hutang tak membayar hutangnya,
Jadilah anak yang pandai,
Sebagai bekal dalam tua.
```

### uji-tema-012 · base (`llama3.2:3b`)

```
Rakyat Indonesia bangkit kuat
Mengusir penjajah dari tanah air
Hari ini kita meraih kebebasan
Kemerdekaan yang kita tak pernah tahu
```

### uji-tema-012 · ft (`pantun-llama32`)

```
Anak lelaki namanya rahmat,
Tua di perigi hendak memasang,
Siapa yang suka dan tak takut,
Aja kena azab yang menyiksa.
```

### uji-smp-005 · base (`llama3.2:3b`)

```
Kemudian datang musim hujan deras,
Memeluk pohon dengan lembut.
```

### uji-smp-005 · ft (`pantun-llama32`)

```
Cintamu memang sangat luka,
Dalam hati tak kan sembuh lama.
```

### uji-smp-006 · base (`llama3.2:3b`)

```
Berbelanja hingga mata lelah,
Bawa pulang oleh-oh di rumah.
```

### uji-smp-006 · ft (`pantun-llama32`)

```
Berilah salam kepada temanmu mara-mara,
Hati senang hati rasa syukur.
```

### uji-smp-007 · base (`llama3.2:3b`)

```
Jika tak ada harganya yang cukup,
Berkembanglah menjadi kenangan.
```

### uji-smp-007 · ft (`pantun-llama32`)

```
Dengan rasa tak pernah lupakan,
Kalian para pelopor bangsa.
```

### uji-smp-008 · base (`llama3.2:3b`)

```
Menari menari di bawah sinar
Hidup sederhana dengan damai
```

### uji-smp-008 · ft (`pantun-llama32`)

```
Berbukalah dengan baik sahab,
Kami sekeluarga memohon doa.
```

### uji-smp-009 · base (`llama3.2:3b`)

```
Jantung merdu, jiwa berdamai,
Tentraman menyisir hati.
```

### uji-smp-009 · ft (`pantun-llama32`)

```
Selamat ulang tahun untukmu cinta,
Semoga puasa ramadhanku berjumpa.
```

### uji-smp-010 · base (`llama3.2:3b`)

```
Siapa tahu ada obat baik,
Bisa membuat bayi nyenyak.
```

### uji-smp-010 · ft (`pantun-llama32`)

```
Dengan teman jangan bermain,
Pulang kamulah yang bermain.
```

### uji-smp-011 · base (`llama3.2:3b`)

```
Laut angin membawakan,
Bermuara ke pantai terbuka.
```

### uji-smp-011 · ft (`pantun-llama32`)

```
Cintamu sungguh sangatlah besar,
Tetapi sayang tidak balas cinta.
```

### uji-smp-012 · base (`llama3.2:3b`)

```
Hanya cantiknya yang dijual,
Hanya dahlia dengan wajah manis.
```

### uji-smp-012 · ft (`pantun-llama32`)

```
Teman lama tetap di hati,
Teman baru sulit dipertanggungjawab.
```

### uji-smp-013 · base (`llama3.2:3b`)

```
Dengan wajah yang penuh dengan air,
Kasur yang basah itu kering.
```

### uji-smp-013 · ft (`pantun-llama32`)

```
Jikalau ada kata yang salah,
Jemurah ia dengan pedasnya hati.
```

### uji-smp-014 · base (`llama3.2:3b`)

```
Tanganmu kering seperti jeram,
Kemudian basa rasa manisnya.
```

### uji-smp-014 · ft (`pantun-llama32`)

```
Bermain kokong tak jadi suka,
Karena badan bau asam sekolah.
```
