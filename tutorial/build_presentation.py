"""Tambah bagian data, training, dan evaluasi ke slide deployment Haikal."""

from __future__ import annotations

import tempfile
import urllib.request
import zipfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
URL_SLIDE_DEPLOY = (
    "https://drive.google.com/uc?export=download"
    "&id=1n0i5Hdmfkg2NVKP9dhH8XGtd0bU4pLxZ"
)
OUTPUT = ROOT / "tutorial" / "Presentasi_Utama_Pantun.pptx"

SLIDES = [
    {
        "title": "Persiapan data",
        "body": "7.880 pantun Sampiran dibersihkan menjadi 5.092 pantun berlabel.\n"
        "Split menghasilkan 7.150 contoh train, 1.018 validation, dan 1.020 test.\n"
        "Prompt evaluasi disiapkan terpisah: 50 tema dan 50 sampiran.",
        "image": "reports/figures/distribusi_tema.png",
    },
    {
        "title": "Kualitas label dan irisan sampiran",
        "body": "Audit label tema buta: akurasi 68%; tema umum 26%.\n"
        "Irisan sampiran unik: 21 train–val, 32 train–test, 6 val–test.\n"
        "3 dari 50 prompt sampiran final juga muncul di train. Split tidak diubah.\n"
        "Audit dan dampak: reports/metrics/irisan_sampiran_lintas_split.md",
    },
    {
        "title": "Metode fine-tuning",
        "body": "Llama 3.2 3B Instruct dilatih dengan QLoRA/Unsloth lewat VS Code–WSL2.\n"
        "LoRA rank 16, dua epoch. Smoke test: 30 langkah.\n"
        "Training utama memakai GPU RTX 4050 6 GB. Model/checkpoint tidak masuk Git.",
    },
    {
        "title": "Hasil training",
        "body": "Kandidat v1: 894 langkah/2 epoch; train loss 2,152 dan validation loss akhir 2,351.\n"
        "Eksperimen LR 1e-4: validation loss akhir 2,375; v1 dipilih sementara.\n"
        "Loss menggambarkan optimisasi training, bukan mutu pantun.",
        "image": "reports/figures/kurva_loss.png",
    },
    {
        "title": "Ekspor model dan kuantisasi",
        "body": "Kandidat v1 diekspor menjadi dua shard GGUF F16; 255 tensor dan checksum tervalidasi.\n"
        "Upaya ekspor fine-tuned Q4_K_M sebelumnya gagal.\n"
        "Model base Ollama memakai Q4_K_M, pantun-llama32 memakai F16.\n"
        "Perbedaan hasil tidak dapat diatribusikan pada fine-tuning saja.",
    },
    {
        "title": "Rancangan evaluasi resmi",
        "body": "Setiap model menerima 100 prompt yang sama: 50 tema dan 50 sampiran.\n"
        "Parameter bersama: temperature 0,8; top_p 0,9; num_predict 120; seed 42.\n"
        "Metrik: format, empat baris, rima, suku kata, validitas, orisinalitas, latensi.\n"
        "Penilaian manusia mencakup kesesuaian tema dan makna (1–5).",
    },
    {
        "title": "Status evaluasi dan contoh demo",
        "body": "Belum ada batch resmi 100+100 atau skor final dari host QA; Ollama dan model tidak tersedia.\n"
        "Setelah koreksi parser, 28 kandidat demo menghasilkan base 0/28 dan fine-tuned 6/28 valid.\n"
        "Angka demo bukan evaluasi resmi. Output mentah, analisis 20 base, dan 3 terbaik/2 gagal menunggu generasi final.",
    },
    {
        "title": "Batas interpretasi",
        "body": "Rima berbasis ejaan dan hitung suku kata adalah perkiraan; aturan otomatis tidak menilai makna.\n"
        "Irisan sampiran dan akurasi label tema membatasi generalisasi hasil.\n"
        "Model base Q4_K_M dan fine-tuned F16 berbeda kuantisasi.\n"
        "Waktu respons lintas laptop bukan benchmark yang setara.",
    },
    {
        "title": "Kontribusi dan sumber",
        "body": "Taura: pipeline dan audit data. Fajri: QLoRA, eksperimen dan ekspor GGUF.\n"
        "Haikal: Ollama, Gradio, demo, video dan slide deployment.\n"
        "Alif: evaluasi, QA, koordinasi penilaian manusia dan tutorial.\n"
        "Repo dan langkah replikasi: github.com/AI-IF-TelU/Proyek2-pantun-generator",
    },
]


def ambil_deck_deployment(target: Path) -> None:
    if target.exists() and zipfile.is_zipfile(target):
        return
    urllib.request.urlretrieve(URL_SLIDE_DEPLOY, target)
    if not zipfile.is_zipfile(target):
        raise RuntimeError("Unduhan slide deployment bukan file PPTX yang valid.")


def tambah_slide(prs: Presentation, data: dict) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = data["title"]
    body = slide.placeholders[101]
    body.text = data["body"]
    body.left = Inches(0.55)
    body.top = Inches(1.55)
    body.width = Inches(6.0 if data.get("image") else 12.0)
    body.height = Inches(5.1)
    for paragraph in body.text_frame.paragraphs:
        paragraph.font.size = Pt(20)
    if data.get("image"):
        image = ROOT / data["image"]
        if image.exists():
            slide.shapes.add_picture(
                str(image), Inches(6.8), Inches(1.55), width=Inches(6.0)
            )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="pantun-deck-") as folder:
        source = Path(folder) / "slide_deployment.pptx"
        ambil_deck_deployment(source)
        prs = Presentation(source)
        # Koreksi judul klaim perbandingan sesuai format bobot yang dipakai.
        perbandingan = prs.slides[5]
        perbandingan.placeholders[0].text = "Prompt dan parameter sama; kuantisasi berbeda"
        perbandingan.shapes[14].text = (
            "Seed tetap mengulang hasil pada runtime Ollama yang sama. "
            "Base Q4_K_M, fine-tuned F16; selisih tidak dapat diklaim semata akibat fine-tuning."
        )
        for data in SLIDES:
            tambah_slide(prs, data)
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        prs.save(OUTPUT)
    print(f"Deck utama: {OUTPUT} ({11 + len(SLIDES)} slide).")


if __name__ == "__main__":
    main()
