# Penilaian manual Taura (draf AI, ditinjau dan disetujui Taura)

Skala 1 (buruk) sampai 5 (sangat baik). Skor diusulkan AI. Pada 22 Desember 2026 Taura menyatakan sudah
membaca semuanya dan menyetujuinya, dengan satu perubahan (`uji-smp-020`, makna fine-tuned 4 menjadi 3). Data lengkap 100 baris ada di `draft_penilaian_ai_taura.csv`.

Prompt tema `013`–`049` tidak ditampilkan karena pantunnya sama persis dengan `000`–`012`.

## Mode tema (13 pantun unik)

### uji-tema-000

Tema: ramadan lebaran

| Model dasar | Fine-tuned |
|---|---|
| Kemenangan tak terlupakan<br>Hari raya ini penuh semangat<br>Kemenangan hati bersinar<br>Kemenangan hidup kembali | Berjalan-jalan ke pasar raya,<br>Membeli bumbu dan juga sayur,<br>Selamat berpuasa kawan-kawan semua,<br>Semoga puasanya selalu lancar. |
| Tema **4** · Makna **2** | Tema **5** · Makna **5** |

Catatan: Base menyebut hari raya, tetapi kalimatnya tidak lengkap dan berulang. FT ucapan puasa yang jelas.

### uji-tema-001

Tema: agama

| Model dasar | Fine-tuned |
|---|---|
| Dengan doa yang tulus hati<br>Maka takbir disebut dengan suara<br>Rukyah yang tak pernah mati<br>Di hati yang selalu berdoa | Anak lelaki namanya rahmat,<br>Jauhkan malas dari hidupmu,<br>Agar hidupmu selalu bahagia. |
| Tema **5** · Makna **3** | Tema **2** · Makna **3** |

Catatan: Base jelas agama. FT nasihat jangan malas, hanya 3 baris.

### uji-tema-002

Tema: pendidikan

| Model dasar | Fine-tuned |
|---|---|
| Ketika aku belajar dengan gembira<br>Bermimpi aku suatu hari akan<br>Mempelajari dengan bijak penuh<br>Hati yang cerdas dan mulia | Anak raja bermain kuda,<br>Mereka pergi membeli roti,<br>Banyaknya ilmu baik guna,<br>Pula yang baik bagaikan hati. |
| Tema **4** · Makna **2** | Tema **4** · Makna **2** |

Catatan: Keduanya menyinggung belajar/ilmu, tetapi kalimatnya tidak tuntas.

### uji-tema-003

Tema: perpisahan

| Model dasar | Fine-tuned |
|---|---|
| Jalan kita terpisah jauh<br>Hati saya masih memikirkanmu<br>Di mana tempatmu berlindung<br>Saya akan menghadapi duka | Anak jalan bermain layang-layang,<br>Hari gembira di hari raya,<br>Perpisahan selalu membuat sayang,<br>Tapi ingatlah kita akan bertemu lagi. |
| Tema **4** · Makna **3** | Tema **5** · Makna **4** |

Catatan: FT menyebut perpisahan dan janji bertemu lagi.

### uji-tema-004

Tema: persahabatan

| Model dasar | Fine-tuned |
|---|---|
| Persahabatan seperti angin yang bebas<br>Kita saling menemani setiap hari<br>Bersama kita segala sesuatu<br>Bersama kita tidak pernah bercerai | Anak laki-laki memakai baju,<br>Lari terus-terus ke sawah,<br>Sahabat di malam minggu,<br>Berbagi cerita dan rambut panjang. |
| Tema **5** · Makna **4** | Tema **4** · Makna **2** |

Catatan: Base jelas persahabatan. FT ada sahabat, tetapi 'berbagi rambut panjang' tidak masuk akal.

### uji-tema-005

Tema: jenaka

| Model dasar | Fine-tuned |
|---|---|
| Kaki saya lewat jalan<br>Tepuk bungkus seekor ayam<br>Ku lompat tinggi sini<br>Gak bisa menarik ayam | Buah jeruk buah duku,<br>Tidak lupa buah nangka,<br>Biarlah jenaka aku rindu,<br>Biarlah lucu aku tertawa. |
| Tema **2** · Makna **1** | Tema **3** · Makna **2** |

Catatan: Base tidak lucu dan sulit dipahami. FT hanya menyebut kata jenaka dan lucu.

**Ditinjau Taura:** setuju skor tema fine-tuned 3.

### uji-tema-006

Tema: cinta

| Model dasar | Fine-tuned |
|---|---|
| Cinta manis manisnya sayang<br>Membawa senyum di wajahku<br>Hari-hari yang bersinar<br>Hati yang penuh dengan cinta baru | Anak jatuh di atas papan,<br>Papan kecil lemas terkena air,<br>Kutunggak ujian kagak belajar,<br>Sejak ujian aku nggak kenal rindu gak punya teman. |
| Tema **5** · Makna **4** | Tema **2** · Makna **2** |

Catatan: Base jelas cinta. FT membahas ujian; rindu hanya disebut.

### uji-tema-007

Tema: nasihat

| Model dasar | Fine-tuned |
|---|---|
| Hidup ini singkat dan sederhana<br>Pahamilah makananmu setiap hari<br>Jangan biarkan khayalan<br>Membawa rasa sedih dan rai | Anak lelaki bernama mawar,<br>Hanya berusak ke tanaman kacang,<br>Jangan pernah terlupa sholat ashar,<br>Karena itu kunci dari segalanya. |
| Tema **4** · Makna **2** | Tema **5** · Makna **4** |

Catatan: Base memuat 'rai' yang tidak bermakna. FT nasihat salat yang jelas.

### uji-tema-008

Tema: lingkungan

| Model dasar | Fine-tuned |
|---|---|
| Kita berjalan di hutan yang lebat<br>Sangat asin dan kering<br>Buku yang berbisa dalam tanah<br>Membunuh tanaman yang menderang | Anak kelinci jadi rusa,<br>Makan bawang yang dikepal,<br>Banyak kota yang terasa,<br>Ada di kota yang kita punya. |
| Tema **3** · Makna **1** | Tema **1** · Makna **1** |

Catatan: Base ada hutan dan tanaman, tetapi tidak masuk akal. FT membahas kota.

### uji-tema-009

Tema: teknologi

| Model dasar | Fine-tuned |
|---|---|
| Di komputer layar biru<br>Ku bekerja sampai jatuh malam<br>Dengan kecepatan yang canggih<br>Maka aku bisa menguasai | Anak laki-laki memakai kain,<br>Memakai kain di atas kepala,<br>Belajarlah selalu rajin,<br>Rajin-jajin di sekolah. |
| Tema **5** · Makna **3** | Tema **1** · Makna **2** |

Catatan: Base ada komputer. FT membahas sekolah dan memuat 'jajin'.

### uji-tema-010

Tema: olahraga

| Model dasar | Fine-tuned |
|---|---|
| Di lapangan sepak bola aku berlari<br>Genta dan dedikasi aku ajak<br>Kemanapun aku berpindah<br>Semangatku tetap tak pernah kalah | Bermain kelereng di atas meja,<br>Kelereng terhanyut ke dalam gelas,<br>Melihat teman berdiri bangsa,<br>Hatiku ikut berdiri berserikat. |
| Tema **5** · Makna **3** | Tema **1** · Makna **1** |

Catatan: Base ada sepak bola. FT tidak membahas olahraga dan sulit dipahami.

### uji-tema-011

Tema: kesehatan

| Model dasar | Fine-tuned |
|---|---|
| Jantung yang sehat, hati yang bahagia<br>Ragam penyakit tidak akan menemukan tempat<br>Bersihkan tubuh dari kotor dan toksin<br>Kesehatan yang baik akan selalu memadati | Anak jauh di tanah jadi,<br>Hutang tak membayar hutangnya,<br>Jagalah diri jadi jauh dari,<br>Zat maksiat yang mengusiknya. |
| Tema **5** · Makna **3** | Tema **1** · Makna **2** |

Catatan: Base jelas kesehatan. FT membahas maksiat.

### uji-tema-012

Tema: kemerdekaan

| Model dasar | Fine-tuned |
|---|---|
| Rakyat Indonesia bangkit kuat<br>Mengusir penjajah dari tanah air<br>Hari ini kita meraih kebebasan<br>Kemerdekaan yang kita tak pernah tahu | Anak lelaki namanya rahmat,<br>Tua di gunung berasal dari kota,<br>Kita akan bertemu kembali,<br>Di surga kita akan bertemu. |
| Tema **5** · Makna **3** | Tema **1** · Makna **4** |

Catatan: Base jelas kemerdekaan, baris akhirnya janggal. FT dapat dipahami, tetapi tentang bertemu di surga.

**Ditinjau Taura:** setuju skor tema fine-tuned 1.

## Mode sampiran (50 pantun)

Yang ditampilkan hanya dua baris isi buatan model. Skor tema kosong karena tidak ada tema yang diminta.

### uji-smp-000

Sampiran: Anak itu banyak tingkah dan polah, / Jiga jarang mengingat Tuhan,

| Model dasar | Fine-tuned |
|---|---|
| Kemuliaan yang diperlambatkan dengan kalpa,<br>Dibawa ke akhirnya jiwanya akan menderita. | Siapa ingin cepat berkah,<br>Minta maaf cepat ampunan. |
| Makna **1** | Makna **3** |

Catatan: Base sulit dipahami. FT maksudnya terbaca, tata bahasa janggal.

### uji-smp-001

Sampiran: Pergi ke pantai untuk berenang, / Habis berenang basah sekali,

| Model dasar | Fine-tuned |
|---|---|
| Dengan mata yang lelah berat,<br>Bersandar di badan air yang tenang. | Sebelum makan harus berpuasa,<br>Nanti nangis bila malas berpuasa. |
| Makna **2** | Makna **2** |

Catatan: FT: berpuasa sebelum makan tidak logis.

### uji-smp-002

Sampiran: Siapa orang melukis batik, / Kainnya bagus dari pekalongan,

| Model dasar | Fine-tuned |
|---|---|
| Tangan orang yang memiliki bakat,<br>Membuat motif yang indah dan menarik. | Siapa orang mengenal nikmat,<br>Hidup akan lembut tak galangan. |
| Makna **4** | Makna **2** |

Catatan: Base koheren tetapi melanjutkan sampiran. FT 'tak galangan' tidak jelas.

### uji-smp-003

Sampiran: Gemuruh tubuh bukan kepalang, / Diasah lembing berkilat-kilat,

| Model dasar | Fine-tuned |
|---|---|
| Bunyi pedih mengguncang jiwa,<br>Mata merah menerangi laut. | Cintamu terbayang bukan kepalang,<br>Berdiri di depan mata hat. |
| Makna **2** | Makna **3** |

Catatan: FT kata terakhir terpotong ('hat').

### uji-smp-004

Sampiran: Kucing bermain mengejar tali, / Kera terbelalak melihat setan,

| Model dasar | Fine-tuned |
|---|---|
| Tali menempel di dinding tinggi,<br>Kera berlari dengan hati berdarah | Tidak bisa menahan rasa hati,<br>Melihat sanggupun bermain kawan. |
| Makna **2** | Makna **2** |

Catatan: FT memuat 'sanggupun'.

### uji-smp-005

Sampiran: Pohon selasih tumbuh melata, / Tumbuh perdu jauh di sana,

| Model dasar | Fine-tuned |
|---|---|
| Kemarau hutan di tengah waktunya,<br>Hening suara yang tak pernah berhenti. | Cintamu memang sangat luka,<br>Dalam hati tak kan sembuh lama. |
| Makna **2** | Makna **3** |

Catatan: FT maksudnya patah hati, diksi janggal.

### uji-smp-006

Sampiran: Jalan jalan ke kota makassar, / Singgah sebentar di panakkukang,

| Model dasar | Fine-tuned |
|---|---|
| Berbelanja hingga mata lelah,<br>Bawa pulang oleh-oh di rumah. | Sebelumnya ucapkan maafan,<br>Semoga disayang Tuhan yang maha pengasah. |
| Makna **3** | Makna **2** |

Catatan: FT memuat 'maafan' dan 'maha pengasah'.

### uji-smp-007

Sampiran: Memasang foto tempatnya di dinding, / Membawa mobil untuk dilelang,

| Model dasar | Fine-tuned |
|---|---|
| Jika tak ada harganya yang cukup,<br>Berkembanglah menjadi kenangan. | Dengan cepat belajar membaca,<br>Supaya pintar dan tak penat membaca. |
| Makna **2** | Makna **4** |

Catatan: FT ajakan belajar membaca, kata 'membaca' berulang.

### uji-smp-008

Sampiran: Tiap pagi pergi ke sawah, / Mencari rezeki untuk keluarga,

| Model dasar | Fine-tuned |
|---|---|
| Menari menari di bawah sinar<br>Hidup sederhana dengan damai | Berbukalah dengan baik sahab,<br>Kami sekeluarga memohon doa. |
| Makna **3** | Makna **3** |

Catatan: FT ucapan berbuka, memuat 'sahab'.

### uji-smp-009

Sampiran: Merdu nyanyian alam semesta, / Hujan jatuh padamkan api,

| Model dasar | Fine-tuned |
|---|---|
| Jantung merdu, jiwa berdamai,<br>Tentraman menyisir hati. | Selamat ulang tahun untukmu cinta,<br>Semoga puasa ramadhanku berjumpa. |
| Makna **1** | Makna **2** |

Catatan: FT mencampur ulang tahun dan puasa.

### uji-smp-010

Sampiran: Menjual jamu di tepi jalan, / Jamu dibeli cucilah piring,

| Model dasar | Fine-tuned |
|---|---|
| Siapa tahu ada obat baik,<br>Bisa membuat bayi nyenyak. | Dengan teman jangan bermain,<br>Pulang kamulah yang bermain. |
| Makna **3** | Makna **1** |

Catatan: FT kedua baris bertentangan.

### uji-smp-011

Sampiran: Berlayar ke pulau bekal, / Bawa siraut dua tiga,

| Model dasar | Fine-tuned |
|---|---|
| Laut angin membawakan,<br>Bermuara ke pantai terbuka. | Cintamu sungguh sangatlah besar,<br>Tetapi sayang tidak balas cinta. |
| Makna **2** | Makna **4** |

Catatan: FT cinta bertepuk sebelah tangan, cukup jelas.

### uji-smp-012

Sampiran: Bunga sekuntum boleh di ikat, / Bunga dahlia hanya sebatang,

| Model dasar | Fine-tuned |
|---|---|
| Hanya cantiknya yang dijual,<br>Hanya dahlia dengan wajah manis. | Teman lama tetap di hati,<br>Teman baru kira masih di hati. |
| Makna **2** | Makna **3** |

Catatan: FT teman lama dan baru, baris akhir janggal.

### uji-smp-013

Sampiran: Jikalau ada kasur yang basah, / Jemurlah ia di tanah datar,

| Model dasar | Fine-tuned |
|---|---|
| Dengan wajah yang penuh dengan air,<br>Kasur yang basah itu kering. | Jikalau ada kata yang salah,<br>Jemurah ia dengan pedas hati. |
| Makna **1** | Makna **2** |

Catatan: FT memuat 'jemurah'; 'pedas hati' janggal.

### uji-smp-014

Sampiran: Makan bakso tambah cuka, / Tumpah airnya jadi basah,

| Model dasar | Fine-tuned |
|---|---|
| Tanganmu kering seperti jeram,<br>Kemudian basa rasa manisnya. | Bermain sendiri banyak rasa,<br>Bermain bersama pun juga jauh. |
| Makna **1** | Makna **2** |

Catatan: FT hubungan antarbaris lemah.

### uji-smp-015

Sampiran: Banyak hutan di kalimantan, / Pulau Jawa banyak sungainya,

| Model dasar | Fine-tuned |
|---|---|
| Tapi Jawa hanya satu,<br>Bumi Indonesia berbukitan. | Dengan baiklah kita berlaksana,<br>Karena suami beneran pria. |
| Makna **3** | Makna **1** |

Catatan: FT tidak dapat dipahami.

### uji-smp-016

Sampiran: Induk ayam masuk ke kandang, / Senja datang menuju malam,

| Model dasar | Fine-tuned |
|---|---|
| Bayang-bayang lewatkan siang,<br>Bumi berlutut menunggu pagi. | Berilah salam kepada orang,<br>Orang tua haram tidak menyalam. |
| Makna **3** | Makna **2** |

Catatan: FT 'haram tidak menyalam' janggal.

### uji-smp-017

Sampiran: Dari mana datangnya kereta, / Kalau bukan dari stasiun balapan,

| Model dasar | Fine-tuned |
|---|---|
| Bumi bermatahari, hati terasa,<br>Lalu menuju tempat yang tidak terduga. | Malam-malam terasa gelapnya,<br>Ketika malam bulan purnama. |
| Makna **2** | Makna **2** |

Catatan: FT malam gelap saat purnama bertentangan.

### uji-smp-018

Sampiran: Jalan ke desa memang rata, / Lantai tanah setiap rumah,

| Model dasar | Fine-tuned |
|---|---|
| Sangatlah indah di pagi a,<br>Pemandangan alam yang berlalu. | Selamat datang hari Senin ini,<br>Mari kita belajar bersama. |
| Makna **3** | Makna **5** |

Catatan: FT ajakan belajar bersama jelas.

### uji-smp-019

Sampiran: Ambillah bambu buat sembilu, / Terbanglah debu dari cerutu,

| Model dasar | Fine-tuned |
|---|---|
| Hari hampir berlalu dengan malam<br>Senja merah membasahi bumi | Tetap semangat jangan menyerah,<br>Sebagai insan bangsa yang baru. |
| Makna **4** | Makna **5** |

Catatan: FT ajakan pantang menyerah jelas.

### uji-smp-020

Sampiran: Kalau mau menanam tebu, / Tanamlah di dekat pohon jambu,

| Model dasar | Fine-tuned |
|---|---|
| Jika tiba-tiba hujan turun,<br>Airnya tetap manis dan segar. | Kalau kamu punya ilmu,<br>Jangan lupa bagikan kepada guru. |
| Makna **3** | Makna **3** |

Catatan: FT rapi, tetapi maknanya kurang: terkesan menggurui guru (alasan dari Taura).

**Ditinjau Taura:** skor makna fine-tuned diubah dari 4 menjadi 3.

### uji-smp-021

Sampiran: Beli bambu di pasar minggu, / Dibelah golok menjadi dua,

| Model dasar | Fine-tuned |
|---|---|
| Kemudian dibuat tali dengan tangan,<br>Kembaran keindahan yang baru. | Tidak kenal hati di dalam dada,<br>Apapun nikmat dimaafkan pula. |
| Makna **2** | Makna **1** |

Catatan: FT tidak dapat dipahami.

### uji-smp-022

Sampiran: Siapapun nanti presidennya, / Kita tetap Indonesia,

| Model dasar | Fine-tuned |
|---|---|
| Di bawah bendera merah putih,<br>Jawabku akan selalu Indonesia. | Jangan ada perang di Indonesia,<br>Karena kita adik dan budinya. |
| Makna **4** | Makna **3** |

Catatan: FT pesan damai jelas, 'adik dan budinya' janggal.

### uji-smp-023

Sampiran: Di kamar tidur teronggok cermin, / Cermin dipakai untuk berdandan,

| Model dasar | Fine-tuned |
|---|---|
| Bersilu menghadirkan wajah terkuak a<br>Hingga kecantikan terdapat di bawah handan | Sebelum tidur perut lapar meruncing,<br>Minum makan makanlah segera. |
| Makna **1** | Makna **3** |

Catatan: FT ajakan makan, 'lapar meruncing' janggal.

### uji-smp-024

Sampiran: Paku sebiji di atas papan, / Burung nuri di atas ilalang,

| Model dasar | Fine-tuned |
|---|---|
| Uang tunai dengan rahasia,<br>Hati penuh dengan bahagia. | Rajinlah engkau beramal khidmatan,<br>Di akhirat mendapat syurga abadi. |
| Makna **2** | Makna **4** |

Catatan: FT nasihat beramal jelas, 'khidmatan' janggal.

### uji-smp-025

Sampiran: Beli buku keren sampulnya, / Buku pelajaran menjahit,

| Model dasar | Fine-tuned |
|---|---|
| Pesan hati yang tak terbaca,<br>Menghiasi bantal tidur. | Belajar giat dan tekunnya, |
| Makna **3** | Makna **2** |

Catatan: FT hanya satu baris isi.

### uji-smp-026

Sampiran: Kalau anda lagi di pantai, / Tidak lupa menggelar tikar,

| Model dasar | Fine-tuned |
|---|---|
| Tapi kemarin sudah lelah,<br>Kau berjalan di kejauhan. | Jika ingin menjadi pandai,<br>Belajarlah dengan tekun dan harar. |
| Makna **2** | Makna **4** |

Catatan: FT nasihat belajar jelas, kata terakhir 'harar' tidak bermakna.

### uji-smp-027

Sampiran: Jalan ke sungai berbatu-batu, / Untuk itu pakailah sepatu,

| Model dasar | Fine-tuned |
|---|---|
| Hematkan pakaianmu dengan hati,<br>Banyaklah cerita di setiap langkah. | Dengan cinta aku mengucapkan buatmu,<br>Selamat hari raya idul fitri buatmu. |
| Makna **2** | Makna **4** |

Catatan: FT ucapan Idulfitri jelas, 'buatmu' berulang.

### uji-smp-028

Sampiran: Angin bertiup lilin padam, / Segeralah untuk dinyalakan,

| Model dasar | Fine-tuned |
|---|---|
| Tapi yang bertebar di bumi terjaga,<br>Dan memberikan kehidupan baru. | Berilah salam kepada tamam,<br>Banyak nikmat yang dimampukan. |
| Makna **2** | Makna **2** |

Catatan: FT memuat 'tamam' dan 'dimampukan'.

### uji-smp-029

Sampiran: Cari rumput untuk makan sapi, / Dicari ke ladang seberang,

| Model dasar | Fine-tuned |
|---|---|
| Jika dijumpai, jangan terburu,<br>Nanti sapinya siap dimakan. | Dengan rajin belajarlah lagi,<br>Jangan lupa untuk merancang. |
| Makna **3** | Makna **4** |

Catatan: FT ajakan belajar, 'merancang' tanpa objek.

### uji-smp-030

Sampiran: Daun talas wadah kecambah, / Bawa sekarung ke tengah pasar,

| Model dasar | Fine-tuned |
|---|---|
| Rasa buah segar tak terbawa,<br>Kembali ke tangan, sayang sekali. | Berilah salam kepada yang tamah,<br>Jangan kau sembunyikan rasa syukur. |
| Makna **2** | Makna **3** |

Catatan: FT memuat 'tamah'; dua nasihat kurang terkait.

### uji-smp-031

Sampiran: Pergi ke pasar membeli sayuran, / Tidak lupa membeli gula,

| Model dasar | Fine-tuned |
|---|---|
| Tepat waktu makan siang,<br>Hari ini kurang bercita rasa. | Cinta ini takkan pernah habis di hati,<br>Kala waktunya kita berpisah ulang tahun. |
| Makna **3** | Makna **3** |

Catatan: FT 'berpisah ulang tahun' janggal.

### uji-smp-032

Sampiran: Kain besurek kain bertulis, / Pakaian raja bugis makassar,

| Model dasar | Fine-tuned |
|---|---|
| Matahari menghampiri pagi,<br>Bumi biru warna kejayaan | Berbuat baik janganlah berisik,<br>Karena cinta budi salingkan pahalanya. |
| Makna **3** | Makna **2** |

Catatan: FT 'salingkan pahalanya' tidak jelas.

### uji-smp-033

Sampiran: Nobita dapat kenang-kenangan, / Di beri bunga salju anayugi,

| Model dasar | Fine-tuned |
|---|---|
| Di bawah pokok kejutan,<br>Pesan cinta yang tak pernah sayangi. | Sebelum malam tiba kembali,<br>Biar kita belajar berdua. |
| Makna **1** | Makna **5** |

Catatan: FT ajakan belajar berdua jelas.

### uji-smp-034

Sampiran: Nasi goreng dicampur telur, / Telur ceplok enak rasanya,

| Model dasar | Fine-tuned |
|---|---|
| Makan bersama sayur hijau,<br>Sayur yang lezat melawan nasi. | Rajinlah belajar di rumah,<br>Agar tidak menyesal kemudian masa. |
| Makna **3** | Makna **4** |

Catatan: FT nasihat belajar jelas, urutan 'kemudian masa' terbalik.

### uji-smp-035

Sampiran: Ada burung tersangkut kawat, / Ingin terbang ke tempat jauh,

| Model dasar | Fine-tuned |
|---|---|
| Berantai pohon tinggi ajaib,<br>Hampir lupa makan nasi. | Dengan rajin belajarlah datang senang,<br>Ibu gurilah yang paling sayang. |
| Makna **1** | Makna **2** |

Catatan: FT 'ibu gurilah' janggal.

### uji-smp-036

Sampiran: Jika petang langitnya merah, / Cahaya surya merah merona,

| Model dasar | Fine-tuned |
|---|---|
| Mengenang cinta yang pernah dulu,<br>Berseri tulus di hati merah | Ketika kecil rajin belajar,<br>Ketika besar sangat bahagia. |
| Makna **3** | Makna **5** |

Catatan: FT nasihat rajin sejak kecil jelas.

### uji-smp-037

Sampiran: Kalau ketam pergi ke rawa, / Lintah turun ke dalam kali,

| Model dasar | Fine-tuned |
|---|---|
| Kembar berhamburan di bumi,<br>Ragam berhamburan di langit. | Jika kau cinta padaku,<br>Berikan katakata seberat ini. |
| Makna **2** | Makna **3** |

Catatan: FT 'kata seberat ini' kurang jelas.

### uji-smp-038

Sampiran: Rakit biasa ternyata karam, / Batal berlabuh hilang ke mana,

| Model dasar | Fine-tuned |
|---|---|
| Dalam lembah yang sunyi dan teduh,<br>Semangka mati tanpa ganti wajah. | Rindu terasa tak bisa hilang,<br>Karena kita masih ada jua. |
| Makna **1** | Makna **4** |

Catatan: FT rindu yang tidak hilang cukup jelas.

### uji-smp-039

Sampiran: Pagi-pagi minumnya jamu, / Di depan rumah ada bakul tahu,

| Model dasar | Fine-tuned |
|---|---|
| Berangan-angan kawan lewat jalan,<br>Tibalah nafas waduh makan kue. | Sebelum kamu pergi berlalu,<br>Terima kasih sudah saling bicaralah aku. |
| Makna **1** | Makna **3** |

Catatan: FT ucapan pamit, akhir kalimat rusak.

### uji-smp-040

Sampiran: Sungguh licin si daun talas, / Bentuknya fisiknya lunak,

| Model dasar | Fine-tuned |
|---|---|
| Rasa manisnya tak pernah berubah,<br>Sudah sering dimakan dengan gembira | Tidak kenal malas di akal,<br>Bekerja keras hiduplah nyaman. |
| Makna **4** | Makna **4** |

Catatan: Base koheren tetapi melanjutkan sampiran. FT nasihat kerja keras.

### uji-smp-041

Sampiran: Kepala ayah pusing sebelah, / Aku disuruh membeli obat,

| Model dasar | Fine-tuned |
|---|---|
| Tiba di apotek, aku berjalan,<br>Pilih dari resep yang diberi. | Cintamu takkan pernah habis,<br>Aku masih rindu dan sayang padamu. |
| Makna **4** | Makna **5** |

Catatan: Base koheren tetapi melanjutkan sampiran. FT ungkapan cinta jelas.

### uji-smp-042

Sampiran: Anak bebek mandi di kali, / Anak angsa makannya roti,

| Model dasar | Fine-tuned |
|---|---|
| Sayangnya, anak bebek jatuh,<br>Sayangnya, anak angsa gugup, | Siapa yang malas belajar,<br>Nanti bisa jadi orang gaggi. |
| Makna **3** | Makna **3** |

Catatan: FT nasihat belajar, 'orang gaggi' tidak bermakna.

### uji-smp-043

Sampiran: Pariaman punya pantau gondariah, / Sebelahnya ada pantai kata,

| Model dasar | Fine-tuned |
|---|---|
| Hari-harinya bermain di pasir putih<br>Satu-satunya keindahan alam di sini | Cintamu sungguh tak terukur kata,<br>Jika tuan berani menjawab kata. |
| Makna **3** | Makna **3** |

Catatan: FT 'menjawab kata' kurang jelas.

### uji-smp-044

Sampiran: Tanaman di gunung amat subur, / Ada bayam dan juga jeruk,

| Model dasar | Fine-tuned |
|---|---|
| Hidupnya begitu kaya dan indah,<br>Dan di jalan kebun itu kita berbual. | Mari kita ke hutan belantara,<br>Berburu seekor elang jantan. |
| Makna **3** | Makna **4** |

Catatan: FT ajakan berburu dapat dipahami.

### uji-smp-045

Sampiran: Rambut hitam anggun rupanya, / Sehalus bulu burung merpati,

| Model dasar | Fine-tuned |
|---|---|
| Dengan senyum manis menghiasi wajah,<br>Menggambarkan keindahan yang tidak terbentuk | Berbuat baik kepada sesama,<br>Agar hidup dihormati rezeki. |
| Makna **4** | Makna **4** |

Catatan: FT nasihat berbuat baik, 'dihormati rezeki' janggal.

### uji-smp-046

Sampiran: Apa guna memakai baju batik, / Kalau tidak serta sucinya,

| Model dasar | Fine-tuned |
|---|---|
| Sudah tidak berguna lagi,<br>Kau hanya menyayangi ayah. | Apa guna hidup di dunia,<br>Kalau tidak mencari ilmunya. |
| Makna **1** | Makna **5** |

Catatan: FT pesan mencari ilmu jelas dan sejajar dengan sampiran.

### uji-smp-047

Sampiran: Jalan-jalan lewat cianjur, / Di tengah jalan bertemu sekar,

| Model dasar | Fine-tuned |
|---|---|
| Hari-harinya indah sekali<br>Jalan-jalan yang dipilih dengan hati | Meski berbeda agama dan budaya,<br>Kita tetap saudara sejati. |
| Makna **3** | Makna **5** |

Catatan: FT pesan persaudaraan jelas.

### uji-smp-048

Sampiran: Tukang pikul memakai batik, / Kalau berjalan amat wibawa,

| Model dasar | Fine-tuned |
|---|---|
| Dia menggendong padi dengan lelah,<br>Bersih dan cantik hingga ke wajah. | Dengan rajin kita belajar,<br>Ilmu didapat semakin membawa. |
| Makna **3** | Makna **3** |

Catatan: FT 'semakin membawa' tidak tuntas.

### uji-smp-049

Sampiran: Bunga disiram tak akan layu, / Selalu berbunga tanpa jemu,

| Model dasar | Fine-tuned |
|---|---|
| Wangi di udara tak akan pernah kaku,<br>Di hati kita semakin dekat denganmu. | Apa yang disiapkan guru,<br>Belajar tak akan susahlah kamu. |
| Makna **3** | Makna **3** |

Catatan: FT hubungan guru dan belajar terbaca, kalimat rusak.
