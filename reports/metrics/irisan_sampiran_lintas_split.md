# Audit irisan sampiran lintas split

**Dihitung ulang:** 17 Desember 2026 dari `data/processed/{train,val,test}.jsonl` committed.

## Metode

Untuk setiap contoh `mode: sampiran`, ambil teks sampiran dari pesan user setelah
baris instruksi pertama. Normalisasi dengan huruf kecil, lalu buang tanda baca dan
spasi berlebih sebelum membandingkan pasangan dua barisnya. Penghitungan ini hanya
mengaudit sampiran yang sama; ID pantun tetap berada di split asal. Skrip singkat
reproduksi tersedia di bawah.

```python
import json, re
from pathlib import Path

def sampiran(split):
    hasil = set()
    for baris in Path(f"data/processed/{split}.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(baris)
        if row["meta"]["mode"] == "sampiran":
            teks = row["messages"][1]["content"].split(":", 1)[-1]
            hasil.add(" ".join(re.findall(r"[a-z]+", teks.lower())))
    return hasil

sets = {nama: sampiran(nama) for nama in ("train", "val", "test")}
for a, b in (("train", "val"), ("train", "test"), ("val", "test")):
    print(a, b, len(sets[a] & sets[b]))
```

## Hasil

| Pasangan split | Irisan pasangan sampiran unik | Bagian dari split evaluasi |
|---|---:|---:|
| train–val | 21 | 4,1% dari 508 sampiran val |
| train–test | 32 | 6,3% dari 506 sampiran test |
| val–test | 6 | 1,2% dari 506 sampiran test |

Ada 21 sampiran validasi dan 32 sampiran test yang pernah muncul di train; jadi
sebagian konteks sampiran dapat dikenali model dari pelatihan meski pasangan
pantun lengkap/isi berbeda. Enam sampiran juga sama antara val dan test. Skor
sampiran berpotensi lebih tinggi daripada evaluasi pada konteks yang benar-benar
baru, namun angka ini sendiri tidak mengukur besar kenaikan skor akibat irisan.
50 prompt sampiran resmi diambil dari test set, sehingga proporsi persis pada
prompt evaluasi juga diperiksa dengan membandingkan teks sampiran langsung:
3 dari 50 (6%) prompt sampiran final muncul di train. Semua 50 `sumber_id`
tercatat berada pada test set; yang beririsan adalah sampiran dari ID lain.

Split tidak diubah dan dataset tidak dinyatakan bebas kebocoran. Jika Taura
memutuskan deduplikasi sampiran sebelum training ulang, model `pantun-llama32`
yang ada tetap model lama dan skor baru harus memakai model yang dilatih pada
data versi baru. Koordinasi issue #25 dengan Taura masih diperlukan.
