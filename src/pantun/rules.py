"""Aturan pantun: pengecek rima a-b-a-b, jumlah suku kata, dan jumlah baris.

Modul ini dipakai di SEMUA tahap (pembersihan data, evaluasi, UI demo),
jadi perubahan di sini memengaruhi hasil di mana-mana. Jalankan `pytest`
setiap kali mengubah file ini.

Catatan keterbatasan (wajib disebut di laporan):
- Rima dihitung dari ejaan, bukan fonetik. Contoh: "main" dihitung 1 suku kata
  karena "ai" dianggap diftong, padahal ma-in = 2.
- Kata serapan asing (mis. "spesial", "twitter") bisa salah hitung.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field

VOKAL = "aeiou"
SUKU_MIN = 8
SUKU_MAKS = 12

_RE_KATA = re.compile(r"[a-z]+")
_RE_RIMA = re.compile(r"[aeiou][^aeiou]*$")
_RE_DIFTONG = re.compile(r"(ai|au|oi|ei)(?=[^aeiou]|$)")


def kata_terakhir(baris: str) -> str:
    kata = _RE_KATA.findall(baris.lower())
    return kata[-1] if kata else ""


def rima(baris: str) -> str:
    """Bunyi akhir baris = vokal terakhir + konsonan sesudahnya.

    >>> rima("hingga kematian"), rima("paling asyik dilakukan")
    ('an', 'an')
    """
    kata = kata_terakhir(baris)
    if not kata:
        return ""
    m = _RE_RIMA.search(kata)
    return m.group(0) if m else kata[-2:]


def suku_kata(baris: str) -> int:
    """Perkiraan jumlah suku kata: hitung vokal, diftong (ai/au/oi/ei) dihitung satu."""
    total = 0
    for kata in _RE_KATA.findall(baris.lower()):
        kata = _RE_DIFTONG.sub("A", kata)
        total += sum(1 for ch in kata if ch in VOKAL or ch == "A")
    return total


@dataclass
class HasilCek:
    empat_baris: bool
    rima_abab: bool = False
    suku_kata_ok: bool = False
    rima: list[str] = field(default_factory=list)
    suku_kata: list[int] = field(default_factory=list)

    @property
    def valid(self) -> bool:
        return self.empat_baris and self.rima_abab and self.suku_kata_ok

    def to_dict(self) -> dict:
        d = asdict(self)
        d["valid"] = self.valid
        return d


def pecah_baris(teks: str) -> list[str]:
    return [b.strip() for b in teks.strip().splitlines() if b.strip()]


def cek_pantun(teks_atau_baris: str | list[str]) -> HasilCek:
    """Cek satu pantun. Terima string multi-baris atau list 4 baris."""
    baris = pecah_baris(teks_atau_baris) if isinstance(teks_atau_baris, str) else list(teks_atau_baris)
    if len(baris) != 4:
        return HasilCek(empat_baris=False)
    r = [rima(b) for b in baris]
    s = [suku_kata(b) for b in baris]
    return HasilCek(
        empat_baris=True,
        rima_abab=bool(r[0]) and bool(r[1]) and r[0] == r[2] and r[1] == r[3],
        suku_kata_ok=all(SUKU_MIN <= x <= SUKU_MAKS for x in s),
        rima=r,
        suku_kata=s,
    )
