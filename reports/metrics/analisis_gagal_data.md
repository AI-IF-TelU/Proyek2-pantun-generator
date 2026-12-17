# Analisis output gagal: apakah penyebabnya data?

**Penyusun:** Anggota 1 (Taura), dibantu AI · **Tanggal:** 17 Desember 2026 · **Issue:** #41

**Status: analisis awal.** Output resmi 100 prompt belum ada, jadi bahannya adalah 28 output demo model
`pantun-llama32` (13 tema, 15 sampiran) di `reports/eval/skenario_demo.jsonl` dan `skenario_demo_2.jsonl`.
Sampelnya kecil dan semuanya memakai seed 42. Jangan pakai angka di sini sebagai skor evaluasi.

## Kesimpulan

**Sebagian besar kegagalan bukan karena data latih yang salah.** Dari 28 output, 22 tidak valid, dan 21 di
antaranya gagal di rima. Padahal seluruh 4.073 pantun di train lolos `rules.py`, jadi model tidak pernah diberi
contoh rima yang salah.

Data jelas berperan di satu hal: **tema yang tidak ada di label**. Kelima tema luar data meleset semua.

| Pola gagal | Jumlah | Penyebabnya data? | Bukti |
|---|---|---|---|
| Rima a-b-a-b salah | 21 dari 28 output | Bukan contoh yang salah; sebaran rima mungkin ikut berperan | Train 100% valid. Rima berakhiran konsonan jauh lebih sering meleset (lihat bagian 1) |
| Baris terlalu panjang (>12 suku kata) | 7 dari 28 output | Tidak | Semua baris train 8–12 suku kata |
| Hanya 3 baris | 1 dari 28 output | Tidak | Semua jawaban di train berjumlah baris tepat |
| Kata yang tidak ada artinya | 8 dari 28 output | Tidak | Kata-kata itu tidak ada di data mentah |
| Isi tidak sesuai tema di luar data | 5 dari 5 prompt | **Ya** | Tema tersebut tidak pernah menjadi label |
| Isi tiba-tiba soal puasa | 3 dari 15 prompt sampiran | Mungkin | Lihat bagian 5 |
| Pembuka "Anak …" berulang | 10 dari 13 prompt tema | Kemungkinan besar tidak; diduga efek seed tetap | Hanya 2,1% pantun train diawali "Anak" |

Satu output bisa masuk beberapa pola. Tujuh output yang barisnya terlalu panjang juga gagal di rima.

## 1. Rima: model bisa menyamakan vokal, tetapi sering gagal pada konsonan akhir

Tiap pantun punya dua pasangan rima (baris 1–3 dan 2–4). Satu output 3 baris tidak dihitung, sehingga ada 54
pasangan. "Kebetulan" adalah perkiraan jumlah yang cocok kalau rima baris 3 dan 4 dipilih acak menurut sebaran train.

| Akhiran yang harus diikuti | Cocok (fine-tuned) | Kebetulan | Cocok (model dasar) |
|---|---:|---:|---:|
| Vokal, misalnya "raya"/"semua" | 17 dari 21 | 4,2 | 5 dari 24 |
| Konsonan, misalnya "sayur"/"lancar" | 8 dari 33 | 1,7 | 4 dari 32 |

- Fine-tuning memang mengajarkan rima: 25 dari 54 pasangan cocok, sedangkan model dasar 9 dari 56.
- Dari 29 pasangan yang meleset, 15 punya vokal akhir yang sama dan hanya bunyi sesudahnya yang berbeda,
  misalnya "bekal"/"besar".
- Baris 4 lebih sering meleset daripada baris 3 (17 berbanding 12).

**Kaitannya dengan data.** Di train, 49% pasangan rima berakhiran satu vokal, dan `a` yang terbanyak. Rima
berakhiran konsonan terbagi ke banyak jenis (`an`, `ang`, `ah`, `at`, `ar`, dan lain-lain), jadi contoh per jenisnya
lebih sedikit. Ini dugaan yang masuk akal, tetapi belum terbukti: rima konsonan juga memang lebih sulit karena
dua bunyi harus sama.

## 2. Panjang baris

Ketujuh output itu masing-masing punya satu baris yang terlalu panjang; tidak ada baris yang terlalu pendek.
Output yang hanya 3 baris (`uji-tema-001`) juga punya satu baris terlalu panjang, tetapi dihitung di pola "3 baris". Rata-rata baris 4 buatan model
11,1 suku kata, sedangkan di train 10,1. Jadi model melenceng dari pola data, bukan menirunya.

## 3. Kata yang tidak ada artinya

Contohnya "berusak", "sekitang", "rajin-jajin", "jemurah", "sahab", "sanggupun", "kokong", "mara-mara", dan
"dipertanggungjawab". Tidak satu pun ada di `data/raw/sampiran.txt`, jadi ini bukan typo sumber yang ditiru.
Beberapa terlihat dipaksakan demi bentuk baris, misalnya "Rajin-jajin di sekolah".

Daftar ini hasil pembacaan, belum dicocokkan dengan KBBI.

## 4. Tema di luar data

Delapan tema yang ada di label (`uji-tema-000` sampai `007`) semuanya menyinggung temanya, walau kadang hanya
menyebut katanya ("Biarlah jenaka aku rindu"). Lima tema di luar label tidak satu pun kena:

| Prompt | Isi yang dihasilkan | Pantun train yang memuat kata temanya |
|---|---|---:|
| lingkungan | kota | 30 |
| teknologi | rajin belajar di sekolah | 1 |
| olahraga | teman dan "berserikat" | 21 |
| kesehatan | anak pandai (**lolos `rules.py`**, tetapi salah tema) | 8 |
| kemerdekaan | takut dan azab | 2 |

Ini berpengaruh ke evaluasi resmi, karena **18 dari 50 prompt tema** memakai lima tema tersebut. Penilaian tema
sebaiknya dilaporkan terpisah untuk tema dalam dan luar data.

Kesesuaian tema di atas adalah penilaian pembacaan, bukan metrik otomatis.

## 5. Isi soal puasa yang tidak diminta

Tiga dari 15 prompt sampiran (`uji-smp-001`, `008`, `009`) dijawab dengan puasa atau berbuka, padahal sampirannya
tidak membahas itu. Di train, hanya 65 dari 4.073 contoh sampiran (1,6%) yang isinya seperti itu.

Penyeimbangan tema menggandakan contoh `ramadan_lebaran` dari 81 menjadi 150 di mode tema, jadi mungkin ikut
berpengaruh. Tiga kejadian dengan seed yang sama belum cukup untuk memastikannya. Periksa lagi di output resmi.

## 6. Pembuka yang berulang

Sepuluh dari 13 prompt tema dibuka dengan "Anak …". Dugaannya, ini efek seed tetap: `generate.py` memakai seed 42
untuk semua prompt, dan prompt tema hampir identik. Petunjuknya, uji adapter dengan seed 3407 punya pembuka
berulang yang berbeda: adapter replikasi menulis "Ke mana untuk …" untuk ketiga temanya.

## Saran

**Untuk evaluasi resmi (Anggota 4), tanpa training ulang:**
1. Laporkan skor tema terpisah: 32 prompt tema dalam data dan 18 prompt tema luar data.
2. Laporkan skor sampiran dengan dan tanpa 3 prompt yang beririsan (keputusan #25 di `docs/03_DECISIONS.md`).
3. Pertimbangkan seed berbeda per prompt, misalnya 42 + nomor prompt, dan sama untuk kedua model. Putuskan sebelum
   output dibuat, karena mengubahnya sesudah itu berarti mengulang semuanya.
4. Bahas pantun yang valid tetapi maknanya lemah. Dari 6 output valid, `uji-tema-011` salah tema, sedangkan
   `uji-smp-004` dan `uji-smp-014` memuat kata tanpa arti.

**Kalau suatu saat model dilatih ulang (Anggota 1 dan 2):**
1. Tambah pantun untuk tema di luar label, atau batasi tema yang ditawarkan di demo.
2. Kurangi dominasi rima `a`, supaya porsi contoh rima berakhiran konsonan naik.
3. Split per kelompok sampiran, supaya tidak ada irisan lagi.

Membersihkan rima atau suku kata lebih ketat tidak akan membantu, karena data sudah 100% lolos aturan itu.

## Cara menghitung ulang

Simpan sebagai file `.py`, lalu jalankan dari root repo. Untuk output resmi, ganti `BERKAS` menjadi
`["reports/eval/output_ft.jsonl"]`.

```python
from collections import Counter
from pantun.paths import read_jsonl
from pantun.prompts import parse_output
from pantun.rules import cek_pantun, rima, suku_kata

BERKAS = ["reports/eval/skenario_demo.jsonl", "reports/eval/skenario_demo_2.jsonl"]
TAG = "ft"  # atau "base"

train = []
for r in read_jsonl("data/processed/train.jsonl"):
    if r["meta"]["mode"] == "sampiran":  # setiap pantun train muncul tepat sekali di mode ini
        train.append(r["messages"][1]["content"].split("\n")[1:] + r["messages"][2]["content"].split("\n"))
print("train valid:", sum(cek_pantun(b).valid for b in train), "/", len(train))
sebaran = [Counter(rima(b[i]) for b in train) for i in (2, 3)]

prompt = {p["id"]: p for p in read_jsonl("data/eval/prompts_uji.jsonl")}
hasil, cocok, total, kebetulan = Counter(), Counter(), Counter(), Counter()
for berkas in BERKAS:
    for r in read_jsonl(berkas):
        if r["tag"] != TAG:
            continue
        smp = prompt[r["id"]].get("sampiran") or []
        b = smp + parse_output(r["output"], r["mode"], sampiran=smp or None)[0]
        c = cek_pantun(b)
        hasil["output"] += 1
        hasil["valid"] += c.valid
        if not c.empat_baris:
            hasil["bukan 4 baris"] += 1
            continue
        hasil["rima salah"] += not c.rima_abab
        hasil["suku kata salah"] += not c.suku_kata_ok
        hasil["baris > 12 suku kata"] += sum(suku_kata(x) > 12 for x in b)
        for i in (0, 1):
            a, z = rima(b[i]), rima(b[i + 2])
            jenis = "vokal" if len(a) == 1 else "konsonan"
            total[jenis] += 1
            cocok[jenis] += a == z
            kebetulan[jenis] += sebaran[i][a] / len(train)
            hasil["meleset, vokal sama"] += a != z and a[0] == z[0]
print(dict(hasil))
for j in total:
    print(f"akhiran {j}: cocok {cocok[j]}/{total[j]}, kebetulan {kebetulan[j]:.1f}")
```
