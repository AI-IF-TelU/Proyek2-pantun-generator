# Draf penilaian resmi Fajri ? perlu tinjauan manusia

100 pasangan dari laporan metrik resmi 17 Desember 2026. Seluruh skor diusulkan AI dan **belum disetujui Fajri**; ini belum penilaian manusia selesai (#37).

Sumber teks adalah `reports/metrics/eval_{base,ft}.json` bagian detail/pantun, bukan rekonstruksi output mentah. Tidak mengubah hasil generasi, manifest, atau skor anggota lain.

Rubrik 1?5 mengikuti Bab 6.4: 1 tidak sesuai/tidak masuk akal; 2 banyak masalah; 3 sebagian sesuai/cukup masuk akal; 4 sesuai dengan masalah kecil; 5 sangat sesuai/koheren. Skor tema hanya berlaku bagi mode tema. Pada 50 prompt sampiran tidak ada tema eksplisit; kedua kolom tema kosong (N/A), makna menilai isi yang dihasilkan. Jangan menganggap hubungan makna sampiran dan isi wajib sama.

50 prompt tema berulang menghasilkan 13 pasangan unik dengan teks dan tema identik; nilainya konsisten untuk duplikat. Semua 100 ID ada di CSV. Di bawah ditampilkan 63 pasangan unik beserta seluruh ID-nya.

## uji-tema-000, uji-tema-013, uji-tema-026, uji-tema-039

Input: ramadan_lebaran

| Base | Fine-tuned |
|---|---|
| Kemenangan tak terlupakan<br>Hari raya ini penuh semangat<br>Kemenangan hati bersinar<br>Kemenangan hidup kembali | Berjalan-jalan ke pasar raya,<br>Membeli bumbu dan juga sayur,<br>Selamat berpuasa kawan-kawan semua,<br>Semoga puasanya selalu lancar. |
| Tema 4; makna 2 | Tema 5; makna 5 |

Base menyebut hari raya tetapi berulang dan fragmentaris; FT memberi ucapan puasa yang koheren.

## uji-tema-001, uji-tema-014, uji-tema-027, uji-tema-040

Input: agama

| Base | Fine-tuned |
|---|---|
| Dengan doa yang tulus hati<br>Maka takbir disebut dengan suara<br>Rukyah yang tak pernah mati<br>Di hati yang selalu berdoa | Anak lelaki namanya rahmat,<br>Jauhkan malas dari hidupmu,<br>Agar hidupmu selalu bahagia. |
| Tema 5; makna 3 | Tema 2; makna 3 |

Base jelas bernuansa agama tetapi frasa rukyah janggal; FT menjadi nasihat umum, bukan tema agama yang jelas.

## uji-tema-002, uji-tema-015, uji-tema-028, uji-tema-041

Input: pendidikan

| Base | Fine-tuned |
|---|---|
| Ketika aku belajar dengan gembira<br>Bermimpi aku suatu hari akan<br>Mempelajari dengan bijak penuh<br>Hati yang cerdas dan mulia | Anak raja bermain kuda,<br>Mereka pergi membeli roti,<br>Banyaknya ilmu baik guna,<br>Pula yang baik bagaikan hati. |
| Tema 5; makna 2 | Tema 4; makna 3 |

Base sesuai pendidikan tetapi beberapa kalimat terputus; FT menyebut ilmu, namun hubungan akhir bagaikan hati kabur.

## uji-tema-003, uji-tema-016, uji-tema-029, uji-tema-042

Input: perpisahan

| Base | Fine-tuned |
|---|---|
| Jalan kita terpisah jauh<br>Hati saya masih memikirkanmu<br>Di mana tempatmu berlindung<br>Saya akan menghadapi duka | Anak jalan bermain layang-layang,<br>Hari gembira di hari raya,<br>Perpisahan selalu membuat sayang,<br>Tapi ingatlah kita akan bertemu lagi. |
| Tema 5; makna 4 | Tema 5; makna 4 |

Keduanya menyampaikan perpisahan; susunan perpisahan membuat sayang pada FT sedikit janggal.

## uji-tema-004, uji-tema-017, uji-tema-030, uji-tema-043

Input: persahabatan

| Base | Fine-tuned |
|---|---|
| Persahabatan seperti angin yang bebas<br>Kita saling menemani setiap hari<br>Bersama kita segala sesuatu<br>Bersama kita tidak pernah bercerai | Anak laki-laki memakai baju,<br>Lari terus-terus ke sawah,<br>Sahabat di malam minggu,<br>Berbagi cerita dan rambut panjang. |
| Tema 5; makna 3 | Tema 4; makna 2 |

Base tentang kebersamaan dengan satu fragmen; FT menyebut sahabat tetapi rambut panjang tidak menyambung pesannya.

## uji-tema-005, uji-tema-018, uji-tema-031, uji-tema-044

Input: jenaka

| Base | Fine-tuned |
|---|---|
| Kaki saya lewat jalan<br>Tepuk bungkus seekor ayam<br>Ku lompat tinggi sini<br>Gak bisa menarik ayam | Buah jeruk buah duku,<br>Tidak lupa buah nangka,<br>Biarlah jenaka aku rindu,<br>Biarlah lucu aku tertawa. |
| Tema 3; makna 2 | Tema 3; makna 3 |

Keduanya berusaha jenaka, tetapi kelucuan lemah; FT lebih mudah dibaca walau ungkapan rindu tidak padu.

## uji-tema-006, uji-tema-019, uji-tema-032, uji-tema-045

Input: cinta

| Base | Fine-tuned |
|---|---|
| Cinta manis manisnya sayang<br>Membawa senyum di wajahku<br>Hari-hari yang bersinar<br>Hati yang penuh dengan cinta baru | Anak jatuh di atas papan,<br>Papan kecil lemas terkena air,<br>Kutunggak ujian kagak belajar,<br>Sejak ujian aku nggak kenal rindu gak punya teman. |
| Tema 5; makna 4 | Tema 1; makna 1 |

Base jelas cinta; FT berpindah ke ujian dan teman dengan ungkapan tidak jelas.

## uji-tema-007, uji-tema-020, uji-tema-033, uji-tema-046

Input: nasihat

| Base | Fine-tuned |
|---|---|
| Hidup ini singkat dan sederhana<br>Pahamilah makananmu setiap hari<br>Jangan biarkan khayalan<br>Membawa rasa sedih dan rai | Anak lelaki bernama mawar,<br>Hanya berusak ke tanaman kacang,<br>Jangan pernah terlupa sholat ashar,<br>Karena itu kunci dari segalanya. |
| Tema 4; makna 2 | Tema 5; makna 3 |

Base mencoba menasihati tetapi ada rai dan kalimat terputus; isi FT tentang salat jelas, sampirannya janggal.

## uji-tema-008, uji-tema-021, uji-tema-034, uji-tema-047

Input: lingkungan

| Base | Fine-tuned |
|---|---|
| Kita berjalan di hutan yang lebat<br>Sangat asin dan kering<br>Buku yang berbisa dalam tanah<br>Membunuh tanaman yang menderang | Anak kelinci jadi rusa,<br>Makan bawang yang dikepal,<br>Banyak kota yang terasa,<br>Ada di kota yang kita punya. |
| Tema 3; makna 1 | Tema 1; makna 1 |

Base memuat hutan/tanaman namun gambaran asin dan buku berbisa tidak koheren; FT tidak menyampaikan pesan lingkungan.

## uji-tema-009, uji-tema-022, uji-tema-035, uji-tema-048

Input: teknologi

| Base | Fine-tuned |
|---|---|
| Di komputer layar biru<br>Ku bekerja sampai jatuh malam<br>Dengan kecepatan yang canggih<br>Maka aku bisa menguasai | Anak laki-laki memakai kain,<br>Memakai kain di atas kepala,<br>Belajarlah selalu rajin,<br>Rajin-jajin di sekolah. |
| Tema 5; makna 3 | Tema 1; makna 3 |

Base menyebut komputer tetapi penutup terputus; FT menasihati belajar di sekolah, bukan teknologi.

## uji-tema-010, uji-tema-023, uji-tema-036, uji-tema-049

Input: olahraga

| Base | Fine-tuned |
|---|---|
| Di lapangan sepak bola aku berlari<br>Genta dan dedikasi aku ajak<br>Kemanapun aku berpindah<br>Semangatku tetap tak pernah kalah | Bermain kelereng di atas meja,<br>Kelereng terhanyut ke dalam gelas,<br>Melihat teman berdiri bangsa,<br>Hatiku ikut berdiri berserikat. |
| Tema 5; makna 3 | Tema 1; makna 1 |

Base jelas sepak bola/semangat meski diksi genta janggal; FT berdiri bangsa/berserikat tidak membentuk pesan olahraga.

## uji-tema-011, uji-tema-024, uji-tema-037

Input: kesehatan

| Base | Fine-tuned |
|---|---|
| Jantung yang sehat, hati yang bahagia<br>Ragam penyakit tidak akan menemukan tempat<br>Bersihkan tubuh dari kotor dan toksin<br>Kesehatan yang baik akan selalu memadati | Anak jauh di tanah jadi,<br>Hutang tak membayar hutangnya,<br>Jagalah diri jadi jauh dari,<br>Zat maksiat yang mengusiknya. |
| Tema 5; makna 3 | Tema 2; makna 2 |

Base jelas kesehatan dengan penutup memadati yang kurang tepat; FT beralih ke maksiat dan beberapa frasa kabur.

## uji-tema-012, uji-tema-025, uji-tema-038

Input: kemerdekaan

| Base | Fine-tuned |
|---|---|
| Rakyat Indonesia bangkit kuat<br>Mengusir penjajah dari tanah air<br>Hari ini kita meraih kebebasan<br>Kemerdekaan yang kita tak pernah tahu | Anak lelaki namanya rahmat,<br>Tua di gunung berasal dari kota,<br>Kita akan bertemu kembali,<br>Di surga kita akan bertemu. |
| Tema 5; makna 3 | Tema 1; makna 3 |

Base jelas kemerdekaan tetapi penutup kontradiktif; FT membahas pertemuan di surga, bukan kemerdekaan.

## uji-smp-000

Input: Anak itu banyak tingkah dan polah, / Jiga jarang mengingat Tuhan,

| Base | Fine-tuned |
|---|---|
| Anak itu banyak tingkah dan polah,<br>Jiga jarang mengingat Tuhan,<br>Kemuliaan yang diperlambatkan dengan kalpa,<br>Dibawa ke akhirnya jiwanya akan menderita. | Anak itu banyak tingkah dan polah,<br>Jiga jarang mengingat Tuhan,<br>Siapa ingin cepat berkah,<br>Minta maaf cepat ampunan. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base memakai kalpa/kemuliaan secara kabur; FT menyampaikan maaf/ampunan dengan tata bahasa kurang mulus.

## uji-smp-001

Input: Pergi ke pantai untuk berenang, / Habis berenang basah sekali,

| Base | Fine-tuned |
|---|---|
| Pergi ke pantai untuk berenang,<br>Habis berenang basah sekali,<br>Dengan mata yang lelah berat,<br>Bersandar di badan air yang tenang. | Pergi ke pantai untuk berenang,<br>Habis berenang basah sekali,<br>Sebelum makan harus berpuasa,<br>Nanti nangis bila malas berpuasa. |
| Tema N/A; makna 3 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggambarkan lelah dan air dengan ungkapan janggal; FT dapat dipahami sebagai nasihat puasa, tetapi hubungan sebab-akibat lemah.

## uji-smp-002

Input: Siapa orang melukis batik, / Kainnya bagus dari pekalongan,

| Base | Fine-tuned |
|---|---|
| Siapa orang melukis batik,<br>Kainnya bagus dari pekalongan,<br>Tangan orang yang memiliki bakat,<br>Membuat motif yang indah dan menarik. | Siapa orang melukis batik,<br>Kainnya bagus dari pekalongan,<br>Siapa orang mengenal nikmat,<br>Hidup akan lembut tak galangan. |
| Tema N/A; makna 4 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Isi base tentang bakat dan motif jelas; tak galangan pada FT membuat isi sulit dipahami.

## uji-smp-003

Input: Gemuruh tubuh bukan kepalang, / Diasah lembing berkilat-kilat,

| Base | Fine-tuned |
|---|---|
| Gemuruh tubuh bukan kepalang,<br>Diasah lembing berkilat-kilat,<br>Bunyi pedih mengguncang jiwa,<br>Mata merah menerangi laut. | Gemuruh tubuh bukan kepalang,<br>Diasah lembing berkilat-kilat,<br>Cintamu terbayang bukan kepalang,<br>Berdiri di depan mata hat. |
| Tema N/A; makna 2 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggabungkan jiwa pedih dan mata menerangi laut tanpa hubungan jelas; FT berakhir dengan mata hat yang terpotong.

## uji-smp-004

Input: Kucing bermain mengejar tali, / Kera terbelalak melihat setan,

| Base | Fine-tuned |
|---|---|
| Kucing bermain mengejar tali,<br>Kera terbelalak melihat setan,<br>Tali menempel di dinding tinggi,<br>Kera berlari dengan hati berdarah | Kucing bermain mengejar tali,<br>Kera terbelalak melihat setan,<br>Tidak bisa menahan rasa hati,<br>Melihat sanggupun bermain kawan. |
| Tema N/A; makna 3 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base masih membentuk kejadian walau hati berdarah tiba-tiba; kata sanggupun dan susunan FT tidak jelas.

## uji-smp-005

Input: Pohon selasih tumbuh melata, / Tumbuh perdu jauh di sana,

| Base | Fine-tuned |
|---|---|
| Pohon selasih tumbuh melata,<br>Tumbuh perdu jauh di sana,<br>Kemarau hutan di tengah waktunya,<br>Hening suara yang tak pernah berhenti. | Pohon selasih tumbuh melata,<br>Tumbuh perdu jauh di sana,<br>Cintamu memang sangat luka,<br>Dalam hati tak kan sembuh lama. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base memakai kemarau di tengah waktunya dan hening suara secara kabur; FT menyampaikan luka cinta dengan frasa penutup kurang tepat.

## uji-smp-006

Input: Jalan jalan ke kota makassar, / Singgah sebentar di panakkukang,

| Base | Fine-tuned |
|---|---|
| Jalan jalan ke kota makassar,<br>Singgah sebentar di panakkukang,<br>Berbelanja hingga mata lelah,<br>Bawa pulang oleh-oh di rumah. | Jalan jalan ke kota makassar,<br>Singgah sebentar di panakkukang,<br>Sebelumnya ucapkan maafan,<br>Semoga disayang Tuhan yang maha pengasah. |
| Tema N/A; makna 3 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tentang oleh-oleh dapat dipahami meski oleh-oh salah; FT memakai Tuhan yang maha pengasah yang tidak tepat konteksnya.

## uji-smp-007

Input: Memasang foto tempatnya di dinding, / Membawa mobil untuk dilelang,

| Base | Fine-tuned |
|---|---|
| Memasang foto tempatnya di dinding,<br>Membawa mobil untuk dilelang,<br>Jika tak ada harganya yang cukup,<br>Berkembanglah menjadi kenangan. | Memasang foto tempatnya di dinding,<br>Membawa mobil untuk dilelang,<br>Dengan cepat belajar membaca,<br>Supaya pintar dan tak penat membaca. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Hubungan harga dan kenangan pada base lemah; FT jelas mendorong belajar membaca meski berulang.

## uji-smp-008

Input: Tiap pagi pergi ke sawah, / Mencari rezeki untuk keluarga,

| Base | Fine-tuned |
|---|---|
| Tiap pagi pergi ke sawah,<br>Mencari rezeki untuk keluarga,<br>Menari menari di bawah sinar<br>Hidup sederhana dengan damai | Tiap pagi pergi ke sawah,<br>Mencari rezeki untuk keluarga,<br>Berbukalah dengan baik sahab,<br>Kami sekeluarga memohon doa. |
| Tema N/A; makna 4 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggambarkan hidup sederhana dengan cukup koheren; FT terpotong pada sahab dan beralih ke doa keluarga.

## uji-smp-009

Input: Merdu nyanyian alam semesta, / Hujan jatuh padamkan api,

| Base | Fine-tuned |
|---|---|
| Merdu nyanyian alam semesta,<br>Hujan jatuh padamkan api,<br>Jantung merdu, jiwa berdamai,<br>Tentraman menyisir hati. | Merdu nyanyian alam semesta,<br>Hujan jatuh padamkan api,<br>Selamat ulang tahun untukmu cinta,<br>Semoga puasa ramadhanku berjumpa. |
| Tema N/A; makna 2 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base memiliki kata tentraman dan menyisir hati yang kabur; FT mencampur ulang tahun dan puasa tanpa jembatan makna.

## uji-smp-010

Input: Menjual jamu di tepi jalan, / Jamu dibeli cucilah piring,

| Base | Fine-tuned |
|---|---|
| Menjual jamu di tepi jalan,<br>Jamu dibeli cucilah piring,<br>Siapa tahu ada obat baik,<br>Bisa membuat bayi nyenyak. | Menjual jamu di tepi jalan,<br>Jamu dibeli cucilah piring,<br>Dengan teman jangan bermain,<br>Pulang kamulah yang bermain. |
| Tema N/A; makna 4 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Isi base tentang obat dan bayi cukup jelas; FT melarang bermain lalu menyuruh bermain tanpa konteks.

## uji-smp-011

Input: Berlayar ke pulau bekal, / Bawa siraut dua tiga,

| Base | Fine-tuned |
|---|---|
| Berlayar ke pulau bekal,<br>Bawa siraut dua tiga,<br>Laut angin membawakan,<br>Bermuara ke pantai terbuka. | Berlayar ke pulau bekal,<br>Bawa siraut dua tiga,<br>Cintamu sungguh sangatlah besar,<br>Tetapi sayang tidak balas cinta. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tidak menyelesaikan apa yang dibawa laut/angin; FT jelas mengisahkan cinta tak berbalas.

## uji-smp-012

Input: Bunga sekuntum boleh di ikat, / Bunga dahlia hanya sebatang,

| Base | Fine-tuned |
|---|---|
| Bunga sekuntum boleh di ikat,<br>Bunga dahlia hanya sebatang,<br>Hanya cantiknya yang dijual,<br>Hanya dahlia dengan wajah manis. | Bunga sekuntum boleh di ikat,<br>Bunga dahlia hanya sebatang,<br>Teman lama tetap di hati,<br>Teman baru kira masih di hati. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base berulang pada cantik/dahlia dengan hubungan kabur; FT tentang teman lama/baru masih dipahami meski kira janggal.

## uji-smp-013

Input: Jikalau ada kasur yang basah, / Jemurlah ia di tanah datar,

| Base | Fine-tuned |
|---|---|
| Jikalau ada kasur yang basah,<br>Jemurlah ia di tanah datar,<br>Dengan wajah yang penuh dengan air,<br>Kasur yang basah itu kering. | Jikalau ada kasur yang basah,<br>Jemurlah ia di tanah datar,<br>Jikalau ada kata yang salah,<br>Jemurah ia dengan pedas hati. |
| Tema N/A; makna 2 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menyambungkan wajah penuh air dan kasur kering secara tidak jelas; jemurah dan pedas hati membuat FT sulit dimaknai.

## uji-smp-014

Input: Makan bakso tambah cuka, / Tumpah airnya jadi basah,

| Base | Fine-tuned |
|---|---|
| Makan bakso tambah cuka,<br>Tumpah airnya jadi basah,<br>Tanganmu kering seperti jeram,<br>Kemudian basa rasa manisnya. | Makan bakso tambah cuka,<br>Tumpah airnya jadi basah,<br>Bermain sendiri banyak rasa,<br>Bermain bersama pun juga jauh. |
| Tema N/A; makna 1 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base kering seperti jeram dan basa rasa manisnya tidak jelas; FT membandingkan bermain sendiri/bersama tanpa pesan tuntas.

## uji-smp-015

Input: Banyak hutan di kalimantan, / Pulau Jawa banyak sungainya,

| Base | Fine-tuned |
|---|---|
| Banyak hutan di kalimantan,<br>Pulau Jawa banyak sungainya,<br>Tapi Jawa hanya satu,<br>Bumi Indonesia berbukitan. | Banyak hutan di kalimantan,<br>Pulau Jawa banyak sungainya,<br>Dengan baiklah kita berlaksana,<br>Karena suami beneran pria. |
| Tema N/A; makna 3 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menyebut Jawa dan Indonesia dengan hubungan longgar; FT memakai berlaksana dan suami beneran pria tanpa pesan padu.

## uji-smp-016

Input: Induk ayam masuk ke kandang, / Senja datang menuju malam,

| Base | Fine-tuned |
|---|---|
| Induk ayam masuk ke kandang,<br>Senja datang menuju malam,<br>Bayang-bayang lewatkan siang,<br>Bumi berlutut menunggu pagi. | Induk ayam masuk ke kandang,<br>Senja datang menuju malam,<br>Berilah salam kepada orang,<br>Orang tua haram tidak menyalam. |
| Tema N/A; makna 4 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base membentuk gambaran senja/pagi secara puitis; FT menganjurkan salam tetapi bentuk haram tidak menyalam janggal.

## uji-smp-017

Input: Dari mana datangnya kereta, / Kalau bukan dari stasiun balapan,

| Base | Fine-tuned |
|---|---|
| Dari mana datangnya kereta,<br>Kalau bukan dari stasiun balapan,<br>Bumi bermatahari, hati terasa,<br>Lalu menuju tempat yang tidak terduga. | Dari mana datangnya kereta,<br>Kalau bukan dari stasiun balapan,<br>Malam-malam terasa gelapnya,<br>Ketika malam bulan purnama. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base terputus pada hati terasa; FT menggambarkan malam/purnama tetapi tidak mengembangkan pesan.

## uji-smp-018

Input: Jalan ke desa memang rata, / Lantai tanah setiap rumah,

| Base | Fine-tuned |
|---|---|
| Jalan ke desa memang rata,<br>Lantai tanah setiap rumah,<br>Sangatlah indah di pagi a,<br>Pemandangan alam yang berlalu. | Jalan ke desa memang rata,<br>Lantai tanah setiap rumah,<br>Selamat datang hari Senin ini,<br>Mari kita belajar bersama. |
| Tema N/A; makna 2 | Tema N/A; makna 5 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base terpotong pada pagi a; FT berupa ajakan belajar pada hari Senin yang jelas dan utuh.

## uji-smp-019

Input: Ambillah bambu buat sembilu, / Terbanglah debu dari cerutu,

| Base | Fine-tuned |
|---|---|
| Ambillah bambu buat sembilu,<br>Terbanglah debu dari cerutu,<br>Hari hampir berlalu dengan malam<br>Senja merah membasahi bumi | Ambillah bambu buat sembilu,<br>Terbanglah debu dari cerutu,<br>Tetap semangat jangan menyerah,<br>Sebagai insan bangsa yang baru. |
| Tema N/A; makna 4 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggambarkan senja dengan koheren; FT ajakan tetap semangat cukup jelas, insan bangsa yang baru kurang spesifik.

## uji-smp-020

Input: Kalau mau menanam tebu, / Tanamlah di dekat pohon jambu,

| Base | Fine-tuned |
|---|---|
| Kalau mau menanam tebu,<br>Tanamlah di dekat pohon jambu,<br>Jika tiba-tiba hujan turun,<br>Airnya tetap manis dan segar. | Kalau mau menanam tebu,<br>Tanamlah di dekat pohon jambu,<br>Kalau kamu punya ilmu,<br>Jangan lupa bagikan kepada guru. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tidak menjelaskan mengapa air tetap manis; FT jelas mengajak berbagi ilmu, walau sasaran kepada guru tidak lazim.

## uji-smp-021

Input: Beli bambu di pasar minggu, / Dibelah golok menjadi dua,

| Base | Fine-tuned |
|---|---|
| Beli bambu di pasar minggu,<br>Dibelah golok menjadi dua,<br>Kemudian dibuat tali dengan tangan,<br>Kembaran keindahan yang baru. | Beli bambu di pasar minggu,<br>Dibelah golok menjadi dua,<br>Tidak kenal hati di dalam dada,<br>Apapun nikmat dimaafkan pula. |
| Tema N/A; makna 2 | Tema N/A; makna 1 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menyebut membuat tali dan kembaran keindahan tanpa hubungan; FT hati/nikmat/dimaafkan tidak membentuk isi jelas.

## uji-smp-022

Input: Siapapun nanti presidennya, / Kita tetap Indonesia,

| Base | Fine-tuned |
|---|---|
| Siapapun nanti presidennya,<br>Kita tetap Indonesia,<br>Di bawah bendera merah putih,<br>Jawabku akan selalu Indonesia. | Siapapun nanti presidennya,<br>Kita tetap Indonesia,<br>Jangan ada perang di Indonesia,<br>Karena kita adik dan budinya. |
| Tema N/A; makna 5 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base jelas menegaskan Indonesia; FT mengajak damai tetapi alasan adik dan budinya tidak jelas.

## uji-smp-023

Input: Di kamar tidur teronggok cermin, / Cermin dipakai untuk berdandan,

| Base | Fine-tuned |
|---|---|
| Di kamar tidur teronggok cermin,<br>Cermin dipakai untuk berdandan,<br>Bersilu menghadirkan wajah terkuak a<br>Hingga kecantikan terdapat di bawah handan | Di kamar tidur teronggok cermin,<br>Cermin dipakai untuk berdandan,<br>Sebelum tidur perut lapar meruncing,<br>Minum makan makanlah segera. |
| Tema N/A; makna 1 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base mengandung bersilu, terkuak a dan handan yang tidak jelas; FT tentang lapar sebelum tidur masih tertebak tetapi sangat janggal.

## uji-smp-024

Input: Paku sebiji di atas papan, / Burung nuri di atas ilalang,

| Base | Fine-tuned |
|---|---|
| Paku sebiji di atas papan,<br>Burung nuri di atas ilalang,<br>Uang tunai dengan rahasia,<br>Hati penuh dengan bahagia. | Paku sebiji di atas papan,<br>Burung nuri di atas ilalang,<br>Rajinlah engkau beramal khidmatan,<br>Di akhirat mendapat syurga abadi. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base uang tunai dengan rahasia tidak berkaitan jelas dengan bahagia; FT ajakan beramal dan harapan akhirat cukup utuh.

## uji-smp-025

Input: Beli buku keren sampulnya, / Buku pelajaran menjahit,

| Base | Fine-tuned |
|---|---|
| Beli buku keren sampulnya,<br>Buku pelajaran menjahit,<br>Pesan hati yang tak terbaca,<br>Menghiasi bantal tidur. | Beli buku keren sampulnya,<br>Buku pelajaran menjahit,<br>Belajar giat dan tekunnya, |
| Tema N/A; makna 2 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base pesan hati dan bantal tidur kurang padu; FT hanya menghasilkan satu baris isi sehingga pesannya belum berkembang.

## uji-smp-026

Input: Kalau anda lagi di pantai, / Tidak lupa menggelar tikar,

| Base | Fine-tuned |
|---|---|
| Kalau anda lagi di pantai,<br>Tidak lupa menggelar tikar,<br>Tapi kemarin sudah lelah,<br>Kau berjalan di kejauhan. | Kalau anda lagi di pantai,<br>Tidak lupa menggelar tikar,<br>Jika ingin menjadi pandai,<br>Belajarlah dengan tekun dan harar. |
| Tema N/A; makna 3 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base lelah/berjalan jauh masih dapat dibaca tetapi hubungannya lemah; FT nasihat belajar jelas namun kata harar mengganggu.

## uji-smp-027

Input: Jalan ke sungai berbatu-batu, / Untuk itu pakailah sepatu,

| Base | Fine-tuned |
|---|---|
| Jalan ke sungai berbatu-batu,<br>Untuk itu pakailah sepatu,<br>Hematkan pakaianmu dengan hati,<br>Banyaklah cerita di setiap langkah. | Jalan ke sungai berbatu-batu,<br>Untuk itu pakailah sepatu,<br>Dengan cinta aku mengucapkan buatmu,<br>Selamat hari raya idul fitri buatmu. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base hemat pakaian dan cerita tiap langkah tidak padu; FT ucapan Idulfitri jelas meski buatmu berulang.

## uji-smp-028

Input: Angin bertiup lilin padam, / Segeralah untuk dinyalakan,

| Base | Fine-tuned |
|---|---|
| Angin bertiup lilin padam,<br>Segeralah untuk dinyalakan,<br>Tapi yang bertebar di bumi terjaga,<br>Dan memberikan kehidupan baru. | Angin bertiup lilin padam,<br>Segeralah untuk dinyalakan,<br>Berilah salam kepada tamam,<br>Banyak nikmat yang dimampukan. |
| Tema N/A; makna 2 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tidak jelas menyebut apa yang bertebar; FT memakai tamam dan nikmat dimampukan secara kabur.

## uji-smp-029

Input: Cari rumput untuk makan sapi, / Dicari ke ladang seberang,

| Base | Fine-tuned |
|---|---|
| Cari rumput untuk makan sapi,<br>Dicari ke ladang seberang,<br>Jika dijumpai, jangan terburu,<br>Nanti sapinya siap dimakan. | Cari rumput untuk makan sapi,<br>Dicari ke ladang seberang,<br>Dengan rajin belajarlah lagi,<br>Jangan lupa untuk merancang. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base rumput/sapi siap dimakan menyimpang tanpa jembatan; FT ajakan belajar dan merancang cukup jelas.

## uji-smp-030

Input: Daun talas wadah kecambah, / Bawa sekarung ke tengah pasar,

| Base | Fine-tuned |
|---|---|
| Daun talas wadah kecambah,<br>Bawa sekarung ke tengah pasar,<br>Rasa buah segar tak terbawa,<br>Kembali ke tangan, sayang sekali. | Daun talas wadah kecambah,<br>Bawa sekarung ke tengah pasar,<br>Berilah salam kepada yang tamah,<br>Jangan kau sembunyikan rasa syukur. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base rasa buah dan kembali ke tangan tidak membentuk pesan; FT salam/syukur dapat dipahami meski tamah janggal.

## uji-smp-031

Input: Pergi ke pasar membeli sayuran, / Tidak lupa membeli gula,

| Base | Fine-tuned |
|---|---|
| Pergi ke pasar membeli sayuran,<br>Tidak lupa membeli gula,<br>Tepat waktu makan siang,<br>Hari ini kurang bercita rasa. | Pergi ke pasar membeli sayuran,<br>Tidak lupa membeli gula,<br>Cinta ini takkan pernah habis di hati,<br>Kala waktunya kita berpisah ulang tahun. |
| Tema N/A; makna 3 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tentang makan siang kurang bercita rasa cukup terbaca; FT mencampur perpisahan dan ulang tahun tanpa hubungan jelas.

## uji-smp-032

Input: Kain besurek kain bertulis, / Pakaian raja bugis makassar,

| Base | Fine-tuned |
|---|---|
| Kain besurek kain bertulis,<br>Pakaian raja bugis makassar,<br>Matahari menghampiri pagi,<br>Bumi biru warna kejayaan | Kain besurek kain bertulis,<br>Pakaian raja bugis makassar,<br>Berbuat baik janganlah berisik,<br>Karena cinta budi salingkan pahalanya. |
| Tema N/A; makna 2 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base matahari/bumi biru/kejayaan berhubungan longgar; FT salingkan pahalanya membuat nasihat tidak utuh.

## uji-smp-033

Input: Nobita dapat kenang-kenangan, / Di beri bunga salju anayugi,

| Base | Fine-tuned |
|---|---|
| Nobita dapat kenang-kenangan,<br>Di beri bunga salju anayugi,<br>Di bawah pokok kejutan,<br>Pesan cinta yang tak pernah sayangi. | Nobita dapat kenang-kenangan,<br>Di beri bunga salju anayugi,<br>Sebelum malam tiba kembali,<br>Biar kita belajar berdua. |
| Tema N/A; makna 2 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base pesan cinta yang tak pernah sayangi tidak jelas; FT ajakan belajar berdua sebelum malam cukup utuh.

## uji-smp-034

Input: Nasi goreng dicampur telur, / Telur ceplok enak rasanya,

| Base | Fine-tuned |
|---|---|
| Nasi goreng dicampur telur,<br>Telur ceplok enak rasanya,<br>Makan bersama sayur hijau,<br>Sayur yang lezat melawan nasi. | Nasi goreng dicampur telur,<br>Telur ceplok enak rasanya,<br>Rajinlah belajar di rumah,<br>Agar tidak menyesal kemudian masa. |
| Tema N/A; makna 3 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base sayur melawan nasi adalah personifikasi janggal; FT anjuran belajar agar tidak menyesal cukup jelas.

## uji-smp-035

Input: Ada burung tersangkut kawat, / Ingin terbang ke tempat jauh,

| Base | Fine-tuned |
|---|---|
| Ada burung tersangkut kawat,<br>Ingin terbang ke tempat jauh,<br>Berantai pohon tinggi ajaib,<br>Hampir lupa makan nasi. | Ada burung tersangkut kawat,<br>Ingin terbang ke tempat jauh,<br>Dengan rajin belajarlah datang senang,<br>Ibu gurilah yang paling sayang. |
| Tema N/A; makna 1 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base pohon berantai dan lupa makan tidak padu; FT nasihat belajar dan guru penyayang tertebak meski susunannya rusak.

## uji-smp-036

Input: Jika petang langitnya merah, / Cahaya surya merah merona,

| Base | Fine-tuned |
|---|---|
| Jika petang langitnya merah,<br>Cahaya surya merah merona,<br>Mengenang cinta yang pernah dulu,<br>Berseri tulus di hati merah | Jika petang langitnya merah,<br>Cahaya surya merah merona,<br>Ketika kecil rajin belajar,<br>Ketika besar sangat bahagia. |
| Tema N/A; makna 3 | Tema N/A; makna 5 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base nostalgia cinta dengan hati merah agak kabur; FT sebab-akibat rajin belajar sejak kecil jelas.

## uji-smp-037

Input: Kalau ketam pergi ke rawa, / Lintah turun ke dalam kali,

| Base | Fine-tuned |
|---|---|
| Kalau ketam pergi ke rawa,<br>Lintah turun ke dalam kali,<br>Kembar berhamburan di bumi,<br>Ragam berhamburan di langit. | Kalau ketam pergi ke rawa,<br>Lintah turun ke dalam kali,<br>Jika kau cinta padaku,<br>Berikan katakata seberat ini. |
| Tema N/A; makna 1 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base kembar/ragam berhamburan tidak jelas; FT permintaan kata seberat ini tidak menjelaskan maksudnya.

## uji-smp-038

Input: Rakit biasa ternyata karam, / Batal berlabuh hilang ke mana,

| Base | Fine-tuned |
|---|---|
| Rakit biasa ternyata karam,<br>Batal berlabuh hilang ke mana,<br>Dalam lembah yang sunyi dan teduh,<br>Semangka mati tanpa ganti wajah. | Rakit biasa ternyata karam,<br>Batal berlabuh hilang ke mana,<br>Rindu terasa tak bisa hilang,<br>Karena kita masih ada jua. |
| Tema N/A; makna 1 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base semangka mati tanpa ganti wajah tidak padu; FT menyampaikan rindu yang menetap dengan cukup jelas.

## uji-smp-039

Input: Pagi-pagi minumnya jamu, / Di depan rumah ada bakul tahu,

| Base | Fine-tuned |
|---|---|
| Pagi-pagi minumnya jamu,<br>Di depan rumah ada bakul tahu,<br>Berangan-angan kawan lewat jalan,<br>Tibalah nafas waduh makan kue. | Pagi-pagi minumnya jamu,<br>Di depan rumah ada bakul tahu,<br>Sebelum kamu pergi berlalu,<br>Terima kasih sudah saling bicaralah aku. |
| Tema N/A; makna 1 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base nafas waduh makan kue tidak koheren; FT ucapan terima kasih/perpisahan tertebak tetapi bicaralah aku janggal.

## uji-smp-040

Input: Sungguh licin si daun talas, / Bentuknya fisiknya lunak,

| Base | Fine-tuned |
|---|---|
| Sungguh licin si daun talas,<br>Bentuknya fisiknya lunak,<br>Rasa manisnya tak pernah berubah,<br>Sudah sering dimakan dengan gembira | Sungguh licin si daun talas,<br>Bentuknya fisiknya lunak,<br>Tidak kenal malas di akal,<br>Bekerja keras hiduplah nyaman. |
| Tema N/A; makna 3 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base manis dan sering dimakan dapat dipahami meski acuannya kabur; FT ajakan bekerja keras cukup utuh.

## uji-smp-041

Input: Kepala ayah pusing sebelah, / Aku disuruh membeli obat,

| Base | Fine-tuned |
|---|---|
| Kepala ayah pusing sebelah,<br>Aku disuruh membeli obat,<br>Tiba di apotek, aku berjalan,<br>Pilih dari resep yang diberi. | Kepala ayah pusing sebelah,<br>Aku disuruh membeli obat,<br>Cintamu takkan pernah habis,<br>Aku masih rindu dan sayang padamu. |
| Tema N/A; makna 5 | Tema N/A; makna 5 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base adegan apotek/resep jelas; FT pernyataan rindu dan sayang jelas. Isi tidak diwajibkan satu tema dengan sampiran.

## uji-smp-042

Input: Anak bebek mandi di kali, / Anak angsa makannya roti,

| Base | Fine-tuned |
|---|---|
| Anak bebek mandi di kali,<br>Anak angsa makannya roti,<br>Sayangnya, anak bebek jatuh,<br>Sayangnya, anak angsa gugup, | Anak bebek mandi di kali,<br>Anak angsa makannya roti,<br>Siapa yang malas belajar,<br>Nanti bisa jadi orang gaggi. |
| Tema N/A; makna 3 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base kejadian anak bebek/angsa sederhana tetapi utuh; FT kata gaggi mengaburkan akibat malas belajar.

## uji-smp-043

Input: Pariaman punya pantau gondariah, / Sebelahnya ada pantai kata,

| Base | Fine-tuned |
|---|---|
| Pariaman punya pantau gondariah,<br>Sebelahnya ada pantai kata,<br>Hari-harinya bermain di pasir putih<br>Satu-satunya keindahan alam di sini | Pariaman punya pantau gondariah,<br>Sebelahnya ada pantai kata,<br>Cintamu sungguh tak terukur kata,<br>Jika tuan berani menjawab kata. |
| Tema N/A; makna 5 | Tema N/A; makna 2 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggambarkan pasir putih/keindahan pantai dengan jelas; FT menjawab kata dan cinta tak terukur kata terasa tidak tuntas.

## uji-smp-044

Input: Tanaman di gunung amat subur, / Ada bayam dan juga jeruk,

| Base | Fine-tuned |
|---|---|
| Tanaman di gunung amat subur,<br>Ada bayam dan juga jeruk,<br>Hidupnya begitu kaya dan indah,<br>Dan di jalan kebun itu kita berbual. | Tanaman di gunung amat subur,<br>Ada bayam dan juga jeruk,<br>Mari kita ke hutan belantara,<br>Berburu seekor elang jantan. |
| Tema N/A; makna 3 | Tema N/A; makna 4 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base gambaran kebun cukup terbaca meski acuannya longgar; FT ajakan ke hutan dan berburu jelas secara makna.

## uji-smp-045

Input: Rambut hitam anggun rupanya, / Sehalus bulu burung merpati,

| Base | Fine-tuned |
|---|---|
| Rambut hitam anggun rupanya,<br>Sehalus bulu burung merpati,<br>Dengan senyum manis menghiasi wajah,<br>Menggambarkan keindahan yang tidak terbentuk | Rambut hitam anggun rupanya,<br>Sehalus bulu burung merpati,<br>Berbuat baik kepada sesama,<br>Agar hidup dihormati rezeki. |
| Tema N/A; makna 3 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base ungkapan keindahan tidak terbentuk kurang jelas; FT nasihat berbuat baik jelas tetapi dihormati rezeki janggal.

## uji-smp-046

Input: Apa guna memakai baju batik, / Kalau tidak serta sucinya,

| Base | Fine-tuned |
|---|---|
| Apa guna memakai baju batik,<br>Kalau tidak serta sucinya,<br>Sudah tidak berguna lagi,<br>Kau hanya menyayangi ayah. | Apa guna memakai baju batik,<br>Kalau tidak serta sucinya,<br>Apa guna hidup di dunia,<br>Kalau tidak mencari ilmunya. |
| Tema N/A; makna 1 | Tema N/A; makna 5 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base tidak menjelaskan kaitan tidak berguna dan menyayangi ayah; FT ajakan mencari ilmu memakai bentuk tanya yang koheren.

## uji-smp-047

Input: Jalan-jalan lewat cianjur, / Di tengah jalan bertemu sekar,

| Base | Fine-tuned |
|---|---|
| Jalan-jalan lewat cianjur,<br>Di tengah jalan bertemu sekar,<br>Hari-harinya indah sekali<br>Jalan-jalan yang dipilih dengan hati | Jalan-jalan lewat cianjur,<br>Di tengah jalan bertemu sekar,<br>Meski berbeda agama dan budaya,<br>Kita tetap saudara sejati. |
| Tema N/A; makna 4 | Tema N/A; makna 5 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base perjalanan/keindahan cukup terbaca; FT pesan persaudaraan lintas agama dan budaya sangat jelas.

## uji-smp-048

Input: Tukang pikul memakai batik, / Kalau berjalan amat wibawa,

| Base | Fine-tuned |
|---|---|
| Tukang pikul memakai batik,<br>Kalau berjalan amat wibawa,<br>Dia menggendong padi dengan lelah,<br>Bersih dan cantik hingga ke wajah. | Tukang pikul memakai batik,<br>Kalau berjalan amat wibawa,<br>Dengan rajin kita belajar,<br>Ilmu didapat semakin membawa. |
| Tema N/A; makna 2 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base menggendong padi lalu cantik hingga wajah kurang padu; FT belajar/ilmu jelas tetapi penutup semakin membawa terputus.

## uji-smp-049

Input: Bunga disiram tak akan layu, / Selalu berbunga tanpa jemu,

| Base | Fine-tuned |
|---|---|
| Bunga disiram tak akan layu,<br>Selalu berbunga tanpa jemu,<br>Wangi di udara tak akan pernah kaku,<br>Di hati kita semakin dekat denganmu. | Bunga disiram tak akan layu,<br>Selalu berbunga tanpa jemu,<br>Apa yang disiapkan guru,<br>Belajar tak akan susahlah kamu. |
| Tema N/A; makna 3 | Tema N/A; makna 3 |

Tema N/A: prompt tidak menetapkan tema; nilai makna berfokus pada dua baris isi. Base wangi kaku adalah metafora janggal namun cinta masih tertebak; FT hubungan guru dan kemudahan belajar ada tetapi susunannya kurang mulus.
