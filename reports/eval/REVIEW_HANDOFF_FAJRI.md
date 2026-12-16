# Review balik Fajri untuk Haikal — 16 Desember 2026

Branch terbaru saat fetch: `deploy/ollama-gradio-demo`, commit `359b7190` (termasuk
`87100e03`, `3488eca1` dan status memuat model). Perubahan digabung ke branch Fajri
`train/tindaklanjut-fajri`; commit penggabungan `4a03107`. Kedua entri keputusan
anggota dipertahankan. AGENTS.md lokal pengguna tidak diikutkan ke commit.

## Pekerjaan Fajri

- Review kode deployment/UI, Modelfile folder shard, parameter generasi dan bukti
  handoff. Baseline gabungan lolos 59 tes tanpa memanggil Ollama.
- Perbaiki kasus `uji-smp-003`: sampiran yang diulang bukan isi. Parser menerima
  input sampiran dan mengambil dua isi setelah salinannya; salinan saja berarti
  tidak ada isi. Pengulangan tetap tidak patuh format.
- Selaraskan UI, score, coba_lora dan uji_adapter ke parser bersama. Peringatan UI
  mendeteksi output mentah dan tidak lagi memberi label valid atas salinan saja.
- Uji regresi untuk pengulangan dengan/tanpa label, penomoran/kapital/tanda baca,
  keluaran hanya sampiran, isi normal, serta kesamaan hasil UI dan score.
- Konfirmasi AST SYSTEM_PROMPT dan fungsi pembangun pesan tetap sama. Tidak ada
  perubahan prompt, dataset atau bobot yang memerlukan training ulang.

## Hasil replay

| Model | Sampel | Valid historis | Valid sesudah koreksi |
|---|---:|---:|---:|
| base | 13 | 1 | 0 |
| ft | 13 | 3 | 3 |

Seluruh 26 keluaran mentah Haikal dibaca ulang melalui parser. Hanya hasil parsing
base `uji-smp-003` berubah. [Bukti terperinci](review_sampiran_fajri.json) mencatat hash
sumber dan hasil sebelum/sesudah. File `skenario_demo.jsonl/.md`, latensi, screenshot
dan bobot tidak diubah. Sepuluh keluaran dua adapter tambahan Fajri juga tidak berubah.
Ini replay parsing pada sampel demo, bukan eksekusi model atau evaluasi final baru.

## Langkah Haikal

Ambil versi gabungan tanpa menimpa perubahan lokal:

```bash
git fetch origin
git switch deploy/ollama-gradio-demo
git merge origin/train/tindaklanjut-fajri
python -m pytest -q
```

Pada commit yang diperiksa Fajri, branch deployment merupakan leluhur branch gabungan
sehingga pembaruan dapat fast-forward. Jika Haikal menambah commit baru, pertahankan
pekerjaan tersebut dan selesaikan penggabungan biasa; jangan force push.

Fajri memperoleh **65 passed**. Uji kasus khusus:

Hasil yang sama diperoleh dari checkout Git terpisah pada commit `7b7109ab`;
hash LF sumber demo cocok dan seluruh 26 hasil replay lengkap. Tidak ada pemanggilan
Ollama baru dalam review ini. Uji konstruksi UI Windows dengan Gradio 6.33.1 di
virtualenv terpisah tertahan saat impor DLL `meteorjson` oleh Application Control
Windows. Kebijakan keamanan tidak diubah; tes unit/replay tidak diklaim sebagai
uji UI browser atau runtime model pada laptop Fajri. Bukti runtime deployment milik
Haikal tetap menjadi rujukan, dan Haikal diminta mencoba UI setelah mengambil fix.

```bash
python -m pytest tests/test_prompts.py tests/test_score_sampiran.py tests/test_deploy_app.py -q
```

Di laptop Haikal yang memiliki model, coba ulang sampiran `uji-smp-003` pada demo,
periksa isi yang ditampilkan dan output mentah, lalu catat hasil aktual bila ada
generasi baru. Hasil bisa berbeda karena ini generasi baru; jangan menyalin angka
replay sebagai hasil eksekusi baru.

GGUF historis F16 v1 tetap kandidat deployment. Tidak perlu mengimpor ulang bobot
untuk perubahan parser Python ini. Video #43, LM Studio opsional #34 dan keputusan
kuantisasi tetap milik Haikal. Evaluasi final/lembar manusia #37 tetap koordinasi
Alif; sepuluh penilaian eksploratif yang disetujui Fajri bukan penggantinya.
