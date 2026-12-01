# 03 — Log Keputusan & Eksperimen

Tambahkan entri baru **di atas**. Satu entri = satu keputusan atau satu eksperimen training.
Log ini dipakai untuk bab "Proses Fine-Tuning" di tutorial dan menunjukkan bahwa hyperparameter dipilih dengan alasan.

## Format

```
### [YYYY-MM-DD] Judul singkat — oleh Anggota N
Konteks: kenapa perlu diputuskan
Keputusan: apa yang dipilih
Alternatif yang ditolak: ...
Dampak: file/config yang berubah, perlu training ulang atau tidak
```

Untuk eksperimen training, tambahkan tabel:

| nama_eksperimen | model | r/alpha | lr | epoch | train loss akhir | val loss terbaik | durasi | catatan |
|---|---|---|---|---|---|---|---|---|

---

### [2026-12-01] Deduplikasi mengabaikan spasi dan tanda hubung — oleh Anggota 1
Konteks: pantun yang hanya beda spasi ("sibunga" / "si bunga") lolos deduplikasi. Pada data 5.162 pantun ada
22 kelompok pantun utuh dan 28 kelompok baris isi yang identik tetapi tersebar di split berbeda.
Keputusan: kunci duplikat di `clean.py` hanya memakai huruf a–z. Yang dipertahankan adalah kemunculan pertama
yang lolos filter.
Alternatif yang ditolak: membuang juga sampiran yang sama dengan isi berbeda (isinya pantun yang berbeda;
masih ada 53 kelompok yang tersebar lintas split, dicatat sebagai masalah terbuka).
Dampak: pantun lolos 5.162 → 5.089, contoh train/val/test 8.142 / 1.016 / 1.020, split dan prompt uji berubah.
Belum ada model yang dilatih, jadi tidak perlu training ulang.

### [2026-12-01] Kerangka repo awal — oleh tim
Konteks: memulai proyek generator pantun.
Keputusan:
- Dataset Sampiran (UI, AGPL-3.0) sebagai sumber utama; dataset pantun Melayu tidak dipakai agar kosakata tidak tercampur.
- Model dasar `unsloth/Llama-3.2-3B-Instruct`, QLoRA r=16, alpha=16, lr 2e-4, 2 epoch, max_seq_len 256.
- Dua mode (tema, sampiran) dalam satu model.
- Filter data: wajib rima a-b-a-b dan 8–12 suku kata (menurut `rules.py`), hapus duplikat persis & duplikat isi.
- `data/processed/` di-commit agar Colab bisa langsung training tanpa mengulang pipeline data.
Alternatif yang ditolak: Gemma 2 9B sebagai model utama (lebih lambat di T4; boleh dipakai sebagai eksperimen pembanding).
Dampak: baseline data 5.162 pantun lolos (lihat `docs/02_DATA_SPEC.md`).
