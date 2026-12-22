"""Analisis output model yang gagal: apakah penyebabnya data latih?

Membaca hasil evaluasi resmi (`reports/metrics/eval_<tag>.json`), jadi output mentah tidak dibutuhkan.
Tidak mengubah data atau skor resmi.

Prompt tema yang sama dengan seed yang sama menghasilkan pantun yang sama persis. Karena itu pola gagal
dihitung dari output UNIK, supaya satu pantun tidak terhitung berkali-kali.

Output:
  reports/metrics/analisis_gagal_data.json  -> angka untuk analisis_gagal_data.md

Jalankan: python -m pantun.data.analisis_gagal   (setelah pantun.eval.score)
"""

from __future__ import annotations

import json
import re
from collections import Counter

from pantun.data.label_tema import label_kata_kunci
from pantun.paths import load_config, read_jsonl, resolve, write_json
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA
from pantun.rules import SUKU_MAKS, SUKU_MIN, cek_pantun, kata_terakhir, rima, suku_kata

_RE_KATA = re.compile(r"[a-z]+")


def norm(baris: list[str]) -> str:
    return " ".join(_RE_KATA.findall(" ".join(baris).lower()))


def output_unik(detail: list[dict]) -> list[dict]:
    """Buang pantun yang sama persis (per mode); yang dipertahankan adalah kemunculan pertama."""
    terlihat, hasil = set(), []
    for d in detail:
        kunci = (d["mode"], norm(d["pantun"]))
        if kunci not in terlihat:
            terlihat.add(kunci)
            hasil.append(d)
    return hasil


def pola_gagal(detail: list[dict]) -> dict:
    """Hitung jenis kegagalan, panjang baris, dan pasangan rima yang cocok menurut jenis akhirannya."""
    jenis, panjang, pendek, meleset = Counter(), Counter(), Counter(), Counter()
    cocok, total = Counter(), Counter()
    vokal_sama = kata_sama = 0
    for d in detail:
        b = d["pantun"]
        cek = cek_pantun(b)
        if cek.valid:
            jenis["valid"] += 1
        elif not cek.empat_baris:
            jenis["bukan_empat_baris"] += 1
        elif not cek.rima_abab and not cek.suku_kata_ok:
            jenis["rima_dan_suku_kata"] += 1
        else:
            jenis["rima_saja" if not cek.rima_abab else "suku_kata_saja"] += 1
        if not cek.empat_baris:
            continue
        for i, x in enumerate(b, 1):
            panjang[f"baris_{i}"] += suku_kata(x) > SUKU_MAKS
            pendek[f"baris_{i}"] += suku_kata(x) < SUKU_MIN
        for i in (0, 1):
            a, z = rima(b[i]), rima(b[i + 2])
            akhiran = "vokal" if len(a) == 1 else "konsonan"
            total[akhiran] += 1
            cocok[akhiran] += a == z
            if a != z:
                meleset[f"baris_{i + 3}"] += 1
                vokal_sama += a[0] == z[0]
            else:
                kata_sama += kata_terakhir(b[i]) == kata_terakhir(b[i + 2])
    return {
        "n": len(detail),
        "jenis": dict(jenis),
        "baris_terlalu_panjang": dict(panjang),
        "baris_terlalu_pendek": dict(pendek),
        "pasangan_rima": {k: {"cocok": cocok[k], "total": total[k]} for k in sorted(total)},
        "rima_meleset_di": dict(meleset),
        "rima_meleset_vokal_sama": vokal_sama,
        "rima_cocok_dengan_kata_sama": kata_sama,
    }


def rima_kebetulan(detail: list[dict], train: list[list[str]]) -> dict[str, float]:
    """Perkiraan pasangan rima yang cocok jika rima baris 3 dan 4 dipilih acak menurut sebaran train."""
    sebaran = [Counter(rima(b[i]) for b in train) for i in (2, 3)]
    out: Counter = Counter()
    for d in detail:
        if len(d["pantun"]) == 4:
            for i in (0, 1):
                a = rima(d["pantun"][i])
                out["vokal" if len(a) == 1 else "konsonan"] += sebaran[i][a] / len(train)
    return {k: round(v, 1) for k, v in sorted(out.items())}


def skor_valid(detail: list[dict], ids: set[str]) -> dict:
    pilih = [d for d in detail if d["id"] in ids]
    valid = sum(d["valid"] for d in pilih)
    return {"valid": valid, "n": len(pilih), "persen": round(100 * valid / len(pilih), 1) if pilih else None}


def sampiran_train(train: list[dict]) -> list[list[str]]:
    """Pantun train utuh. Diambil dari mode sampiran karena di sana setiap pantun muncul tepat sekali."""
    return [r["messages"][1]["content"].split("\n")[1:] + r["messages"][2]["content"].split("\n")
            for r in train if r["meta"]["mode"] == MODE_SAMPIRAN]


def main() -> None:
    cfg_all = load_config("data")
    cfg = cfg_all["analisis_gagal"]
    cfg_eval = load_config("eval")
    kk = cfg_all["label_tema"]
    prompts = {p["id"]: p for p in read_jsonl(cfg_eval["file_prompt"])}
    train = sampiran_train(read_jsonl(cfg_eval["file_train"]))
    dilihat = {norm(b[:2]) for b in train}

    def ids(syarat) -> set[str]:
        return {i for i, p in prompts.items() if syarat(p)}

    tema = ids(lambda p: p["mode"] == MODE_TEMA)
    sampiran = ids(lambda p: p["mode"] == MODE_SAMPIRAN)
    irisan = {i for i in sampiran if norm(prompts[i]["sampiran"]) in dilihat}
    luar = ids(lambda p: p.get("tema_di_luar_data"))

    def porsi(isi: list[list[str]]) -> dict:
        """Persen isi (baris 3-4) yang menyinggung hal tertentu, untuk membandingkan model dengan train."""
        label = Counter(label_kata_kunci(" ".join(b), kk["kata_kunci"], kk["tema_cadangan"],
                                         cfg_all["imbuhan"], kk.get("abaikan_frasa")) for b in isi)
        n = len(isi)
        out = {"n": n, "label_ramadan_lebaran": label["ramadan_lebaran"]}
        for kata in cfg["kata_dipantau"]:
            out[f"memuat_{kata}"] = sum(bool(re.search(rf"\b{kata}", " ".join(b).lower())) for b in isi)
        return out

    raw = resolve(cfg_all["sumber"]["file_raw"])
    if not raw.exists():
        raise SystemExit(f"{raw} belum ada; jalankan python -m pantun.data.download dulu.")
    kosakata = set(_RE_KATA.findall(raw.read_text(encoding="utf-8").lower()))
    kosakata |= {k for b in train for k in _RE_KATA.findall(" ".join(b).lower())}

    laporan = {
        "train": {
            "pantun": len(train),
            "lolos_rules": sum(cek_pantun(b).valid for b in train),
            "pasangan_rima_akhiran_vokal_persen": round(
                100 * sum(len(rima(b[i])) == 1 for b in train for i in (0, 1)) / (2 * len(train)), 1),
            "isi": porsi([b[2:] for b in train]),
        },
        "prompt_sampiran_beririsan_dengan_train": sorted(irisan),
        "model": {},
    }
    for tag in cfg_eval["models"]:
        detail = json.loads(resolve(f"reports/metrics/eval_{tag}.json").read_text(encoding="utf-8"))["detail"]
        unik = output_unik(detail)
        u_tema = [d for d in unik if d["mode"] == MODE_TEMA]
        semua = {d["id"] for d in unik}
        # Kata buatan model yang tidak pernah muncul di data; sampiran dari pengguna tidak ikut dihitung.
        asing = {}
        for d in unik:
            buatan = d["pantun"] if d["mode"] == MODE_TEMA else d["pantun"][2:]
            kata = [k for k in _RE_KATA.findall(" ".join(buatan).lower()) if k not in kosakata]
            if kata:
                asing[d["id"]] = kata
        laporan["model"][tag] = {
            "skor_resmi": {
                "semua": skor_valid(detail, tema | sampiran), "tema": skor_valid(detail, tema),
                "sampiran": skor_valid(detail, sampiran)},
            "output_tema_unik": len(u_tema),
            "skor_output_unik": {
                "semua": skor_valid(unik, semua), "tema": skor_valid(unik, tema & semua),
                "sampiran": skor_valid(unik, sampiran & semua)},
            "tema_dalam_label_unik": skor_valid(unik, (tema - luar) & semua),
            "tema_luar_label_unik": skor_valid(unik, luar & semua),
            "sampiran_tanpa_irisan": skor_valid(detail, sampiran - irisan),
            "pola_output_unik": pola_gagal(unik),
            "rima_cocok_jika_kebetulan": rima_kebetulan(unik, train),
            "pembuka_tema_unik": dict(Counter(d["pantun"][0].split()[0] for d in u_tema).most_common(3)),
            "isi_sampiran": porsi([d["pantun"][2:] for d in detail if d["mode"] == MODE_SAMPIRAN]),
            "kata_tidak_ada_di_data": asing,
        }

    write_json(cfg["file_output"], laporan)
    print(f"[ok] {cfg['file_output']}")
    for tag, m in laporan["model"].items():
        r, u = m["skor_resmi"]["semua"], m["skor_output_unik"]["semua"]
        print(f"  {tag:<5} resmi {r['valid']}/{r['n']} ({r['persen']}%) | output unik {u['valid']}/{u['n']} ({u['persen']}%)")


if __name__ == "__main__":
    main()
