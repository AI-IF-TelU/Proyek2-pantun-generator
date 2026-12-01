"""SATU-SATUNYA sumber format prompt.

Dipakai oleh: build_jsonl (data training), generate (evaluasi), gradio_app (demo),
dan make_modelfile (SYSTEM di Ollama). Kalau format prompt saat training berbeda
dengan saat inferensi, kualitas model turun drastis. Jadi JANGAN menulis ulang
prompt di file lain; selalu impor dari sini.

Kalau file ini diubah setelah training, model harus di-training ulang.
"""

from __future__ import annotations

import re

SYSTEM_PROMPT = (
    "Kamu adalah penyair pantun Indonesia. Pantun terdiri dari 4 baris dengan rima a-b-a-b "
    "dan 8-12 suku kata per baris. Baris 1-2 adalah sampiran, baris 3-4 adalah isi. "
    "Jawab hanya dengan baris pantun, tanpa judul, nomor, atau penjelasan."
)

MODE_TEMA = "tema"
MODE_SAMPIRAN = "sampiran"
MODES = (MODE_TEMA, MODE_SAMPIRAN)


def prompt_tema(tema: str | None) -> str:
    if not tema or tema == "umum":
        return "Buatkan satu pantun."
    return f"Buatkan satu pantun bertema {tema.replace('_', ' ')}."


def prompt_sampiran(baris1: str, baris2: str) -> str:
    return (
        "Lanjutkan sampiran berikut dengan dua baris isi yang berima a-b-a-b:\n"
        f"{baris1}\n{baris2}"
    )


def build_messages(
    mode: str,
    *,
    tema: str | None = None,
    sampiran: list[str] | None = None,
    jawaban: str | None = None,
) -> list[dict]:
    """Bangun daftar pesan chat. `jawaban` diisi hanya untuk data training."""
    if mode == MODE_TEMA:
        user = prompt_tema(tema)
    elif mode == MODE_SAMPIRAN:
        if not sampiran or len(sampiran) != 2:
            raise ValueError("mode sampiran butuh tepat 2 baris sampiran")
        user = prompt_sampiran(*sampiran)
    else:
        raise ValueError(f"mode tidak dikenal: {mode}")
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user}]
    if jawaban is not None:
        msgs.append({"role": "assistant", "content": jawaban})
    return msgs


_RE_NOMOR = re.compile(r"^\s*(\d+[.)]|[-*•])\s*")
_RE_KUTIP = re.compile(r"^[\"'“”‘’*_]+|[\"'“”‘’*_]+$")


def _baris_puisi(baris: str) -> bool:
    b = baris.strip()
    if not b or b.endswith(":"):
        return False
    awal = b.lower()
    return not awal.startswith(("berikut", "tentu", "baik", "ini dia", "pantun", "sampiran", "isi", "catatan"))


def parse_output(teks: str, mode: str) -> tuple[list[str], bool]:
    """Ambil baris pantun dari output model.

    Return (baris, format_patuh). `format_patuh` = True jika output HANYA berisi
    baris pantun (tanpa teks tambahan) dengan jumlah baris yang tepat.
    """
    target = 4 if mode == MODE_TEMA else 2
    mentah = [b for b in teks.strip().splitlines() if b.strip()]
    bersih = [_RE_KUTIP.sub("", _RE_NOMOR.sub("", b)).strip() for b in mentah]
    puisi = [b for b in bersih if _baris_puisi(b)]
    format_patuh = len(mentah) == target and len(puisi) == target
    return puisi[:target], format_patuh
