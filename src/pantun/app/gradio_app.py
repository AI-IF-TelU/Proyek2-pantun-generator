"""Demo UI: model dasar vs model fine-tuned berdampingan, lengkap dengan lencana cek rima.

Prompt dibangun oleh `pantun.prompts` dan output diperiksa oleh `pantun.rules`, sama persis
dengan evaluasi. Kedua kolom memakai parameter generasi yang sama dari `configs/eval.yaml`
(temperature, top_p, num_predict, seed) sehingga perbandingan adil.

Syarat: Ollama berjalan dan kedua model di configs/eval.yaml sudah tersedia.
Jalankan: python -m pantun.app.gradio_app   (buka http://127.0.0.1:7860)
"""

from __future__ import annotations

import argparse
import time

import requests

from pantun.eval.ollama_client import chat, model_tersedia
from pantun.paths import load_config, read_jsonl
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages, parse_output
from pantun.rules import HasilCek, cek_pantun

CFG = load_config("eval")
JUMLAH_CONTOH = 3


def opsi_generasi(suhu: float | None = None) -> dict:
    """Parameter generasi bersama; hanya temperature yang boleh diubah dari UI."""
    g = CFG["generasi"]
    return {
        "temperature": g["temperature"] if suhu is None else float(suhu),
        "top_p": g["top_p"],
        "num_predict": g["num_predict"],
        "seed": g["seed"],
        "timeout": CFG["ollama"]["timeout_detik"],
    }


def _sama_model(nama: str, tersedia: list[str]) -> bool:
    return nama in tersedia or f"{nama}:latest" in tersedia


def pesan_error(e: Exception, model: str) -> str:
    """Ubah exception dari Ollama menjadi pesan yang bisa ditindaklanjuti pengguna demo."""
    if isinstance(e, requests.ConnectionError):
        return ("❌ Ollama tidak bisa dihubungi. Buka aplikasi Ollama atau jalankan `ollama serve`, "
                "lalu coba lagi.")
    if isinstance(e, requests.Timeout):
        return (f"❌ `{model}` tidak menjawab dalam {CFG['ollama']['timeout_detik']} detik. "
                "Model mungkin masih dimuat; coba lagi atau naikkan `ollama.timeout_detik`.")
    if isinstance(e, requests.HTTPError) and e.response is not None and e.response.status_code == 404:
        petunjuk = (f"`ollama create {model} -f deploy/Modelfile`" if model == CFG["models"]["ft"]
                    else f"`ollama pull {model}`")
        return f"❌ Model `{model}` belum ada di Ollama. Jalankan {petunjuk}."
    return f"❌ Gagal memanggil Ollama (`{model}`): {e}"


def periksa(out: str, mode: str, sampiran: list[str] | None) -> tuple[list[str], HasilCek, bool]:
    """Parse output model lalu cek pantun utuh (sampiran pengguna + isi model untuk mode sampiran)."""
    baris, patuh = parse_output(out, mode)
    lengkap = (sampiran + baris) if sampiran else baris
    return lengkap, cek_pantun(lengkap), patuh


def lencana(cek: HasilCek, patuh: bool) -> str:
    def tanda(ok: bool) -> str:
        return "✅" if ok else "❌"

    rima = f" ({'-'.join(cek.rima)})" if cek.rima else ""
    suku = f" {cek.suku_kata}" if cek.suku_kata else ""
    return " · ".join([
        f"{tanda(cek.empat_baris)} 4 baris",
        f"{tanda(cek.rima_abab)} rima a-b-a-b{rima}",
        f"{tanda(cek.suku_kata_ok)} suku kata 8–12{suku}",
        f"{'✅' if patuh else '⚠️'} format bersih",
    ])


def _norm(baris: str) -> str:
    return " ".join("".join(c for c in baris.lower() if c.isalnum() or c.isspace()).split())


def mengulang_sampiran(lengkap: list[str], sampiran: list[str] | None) -> bool:
    """True jika 'isi' dari model hanyalah salinan sampiran pengguna (cek valid jadi tidak bermakna)."""
    if not sampiran or len(lengkap) < 2 * len(sampiran):
        return False
    isi = lengkap[len(sampiran):]
    return [_norm(b) for b in isi[:len(sampiran)]] == [_norm(b) for b in sampiran]


def tampilkan(out: str, mode: str, sampiran: list[str] | None, latensi: float) -> str:
    lengkap, cek, patuh = periksa(out, mode, sampiran)
    status = "🟢 **Pantun valid**" if cek.valid else "🔴 **Belum memenuhi aturan pantun**"
    if mengulang_sampiran(lengkap, sampiran):
        status += ("  \n⚠️ **Model mengulang sampiran sebagai isi.** Status valid di atas tidak bermakna: "
                   "`parse_output` mengambil baris sampiran yang ditulis ulang model.")
    bagian = []
    if lengkap:
        n_sampiran = len(sampiran) if sampiran else 0
        bagian.append("\n".join(
            f"> {'*' + b + '*' if i < n_sampiran else b}  " for i, b in enumerate(lengkap)))
    else:
        bagian.append("_Tidak ada baris pantun yang bisa diambil dari output._")
    if sampiran:
        bagian.append("_Baris miring = sampiran dari pengguna; sisanya ditulis model._")
    bagian += [f"{status}  \n{lencana(cek, patuh)}", f"⏱️ {latensi:.1f} detik",
               "<details><summary>Output mentah</summary>\n\n```\n" + out.strip() + "\n```\n</details>"]
    return "\n\n".join(bagian)


def jalankan(model: str, mode: str, tema: str, s1: str, s2: str, suhu: float | None = None) -> str:
    """Satu kolom demo: validasi input → prompt → Ollama → parse → cek aturan → markdown."""
    model = (model or "").strip()
    if not model:
        return "⚠️ Pilih model dulu."
    sampiran = None
    if mode == MODE_SAMPIRAN:
        sampiran = [(s1 or "").strip(), (s2 or "").strip()]
        if not all(sampiran):
            return "⚠️ Isi kedua baris sampiran dulu."
    try:
        msgs = build_messages(mode, tema=(tema or "").strip() or None, sampiran=sampiran)
    except ValueError as e:
        return f"⚠️ {e}"
    mulai = time.perf_counter()
    try:
        out = chat(model, msgs, **opsi_generasi(suhu))
    except Exception as e:  # noqa: BLE001 - tampilkan error ke pengguna demo
        return pesan_error(e, model)
    return tampilkan(out, mode, sampiran, time.perf_counter() - mulai)


def pesan_memuat(model: str) -> str:
    return (f"⏳ **Sedang memuat model `{model}` dan membuat pantun…**  \n"
            "_Bisa ±1 menit: jika kedua model tidak muat bersamaan di GPU, Ollama memuat ulang "
            "model setiap kali kolom berganti. Jangan refresh halaman._")


def pesan_menunggu(model: str) -> str:
    return f"⏸️ Menunggu giliran: `{model}` dijalankan setelah kolom kiri selesai."


def bangkitkan(mode, tema, s1, s2, suhu, model_base, model_ft):
    """Model dijalankan bergantian (bukan paralel) agar keduanya tidak berebut VRAM.

    Generator: tiap `yield` memperbarui kedua kolom, jadi pengguna melihat status memuat
    sebelum jawaban model datang.
    """
    yield pesan_memuat(model_base), pesan_menunggu(model_ft)
    kiri = jalankan(model_base, mode, tema, s1, s2, suhu)
    yield kiri, pesan_memuat(model_ft)
    yield kiri, jalankan(model_ft, mode, tema, s1, s2, suhu)


def status_ollama() -> tuple[str, list[str]]:
    try:
        tersedia = model_tersedia()
    except Exception as e:  # noqa: BLE001
        return pesan_error(e, CFG["models"]["base"]), []
    bagian = [f"{'✅' if _sama_model(m, tersedia) else '❌'} `{m}`" for m in CFG["models"].values()]
    return "🟢 Ollama berjalan · " + " · ".join(bagian), tersedia


def contoh_input(n: int = JUMLAH_CONTOH) -> tuple[list[list[str]], list[list[str]]]:
    """Contoh siap klik dari prompt uji (sampiran berasal dari test set, tidak pernah dilatih)."""
    prompts = read_jsonl(CFG["file_prompt"])
    tema = [p["tema"] for p in prompts if p["mode"] == MODE_TEMA]
    tema_unik = list(dict.fromkeys(tema))
    luar = [p["tema"] for p in prompts if p["mode"] == MODE_TEMA and p.get("tema_di_luar_data")]
    pilih = tema_unik[:n] + [t for t in dict.fromkeys(luar) if t not in tema_unik[:n]][:1]
    contoh_tema = [[t.replace("_", " ")] for t in pilih]
    contoh_smp = [p["sampiran"] for p in prompts if p["mode"] == MODE_SAMPIRAN][:n]
    return contoh_tema, contoh_smp


def buat_ui():
    import gradio as gr  # impor di sini supaya tes logika tidak perlu memuat UI

    g = CFG["generasi"]
    contoh_tema, contoh_smp = contoh_input()
    with gr.Blocks(title="Generator Pantun") as ui:
        gr.Markdown("# 🪶 Generator Pantun\nBandingkan model **sebelum** dan **sesudah** fine-tuning "
                    "dengan prompt dan parameter yang sama.")
        with gr.Row():
            status = gr.Markdown()
            segarkan = gr.Button("Periksa Ollama", size="sm", scale=0)
        with gr.Row():
            model_base = gr.Dropdown([CFG["models"]["base"]], value=CFG["models"]["base"],
                                     label="Model sebelum (kiri)", allow_custom_value=True)
            model_ft = gr.Dropdown([CFG["models"]["ft"]], value=CFG["models"]["ft"],
                                   label="Model sesudah (kanan)", allow_custom_value=True)
        with gr.Row():
            mode = gr.Radio([MODE_TEMA, MODE_SAMPIRAN], value=MODE_TEMA, label="Mode")
            suhu = gr.Slider(0.1, 1.5, value=g["temperature"], step=0.1, label="Temperature")
        gr.Markdown(f"top_p {g['top_p']} · num_predict {g['num_predict']} · seed {g['seed']} "
                    "(dari `configs/eval.yaml`, sama untuk kedua model)")
        with gr.Group(visible=True) as grup_tema:
            tema = gr.Textbox(label="Tema", placeholder="mis. persahabatan; kosongkan untuk tema bebas")
            gr.Examples(contoh_tema, [tema], label="Contoh tema")
        with gr.Group(visible=False) as grup_sampiran:
            with gr.Row():
                s1 = gr.Textbox(label="Sampiran baris 1", placeholder="Pergi ke pantai untuk berenang,")
                s2 = gr.Textbox(label="Sampiran baris 2", placeholder="Habis berenang basah sekali,")
            gr.Examples(contoh_smp, [s1, s2], label="Contoh sampiran (dari test set)")
        tombol = gr.Button("Buat pantun", variant="primary")
        with gr.Row():
            with gr.Column():
                gr.Markdown("### Sebelum fine-tuning")
                out_base = gr.Markdown()
            with gr.Column():
                gr.Markdown("### Sesudah fine-tuning")
                out_ft = gr.Markdown()

        def muat_status():
            teks, tersedia = status_ollama()
            pilihan_b = list(dict.fromkeys([CFG["models"]["base"], *tersedia]))
            pilihan_f = list(dict.fromkeys([CFG["models"]["ft"], *tersedia]))
            return teks, gr.update(choices=pilihan_b), gr.update(choices=pilihan_f)

        ui.load(muat_status, None, [status, model_base, model_ft])
        segarkan.click(muat_status, None, [status, model_base, model_ft])
        mode.change(lambda m: (gr.update(visible=m == MODE_TEMA), gr.update(visible=m == MODE_SAMPIRAN)),
                    mode, [grup_tema, grup_sampiran])
        tombol.click(bangkitkan, [mode, tema, s1, s2, suhu, model_base, model_ft], [out_base, out_ft],
                     show_progress="minimal")
    return ui


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--share", action="store_true", help="buat link publik sementara (gradio.live)")
    ap.add_argument("--port", type=int, default=7860)
    args = ap.parse_args()
    buat_ui().launch(share=args.share, server_port=args.port)


if __name__ == "__main__":
    main()
