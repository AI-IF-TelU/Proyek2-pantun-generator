"""Demo UI: model dasar vs model fine-tuned berdampingan, lengkap dengan lencana cek rima.

Syarat: `ollama serve` berjalan dan kedua model di configs/eval.yaml sudah tersedia.
Jalankan: python -m pantun.app.gradio_app   (buka http://127.0.0.1:7860)
"""

from __future__ import annotations

import argparse

import gradio as gr

from pantun.eval.ollama_client import chat
from pantun.paths import load_config
from pantun.prompts import MODE_SAMPIRAN, MODE_TEMA, build_messages, parse_output
from pantun.rules import cek_pantun

CFG = load_config("eval")


def _tampilkan(model: str, mode: str, tema: str, s1: str, s2: str, suhu: float) -> str:
    sampiran = [s1.strip(), s2.strip()] if mode == MODE_SAMPIRAN else None
    if mode == MODE_SAMPIRAN and not all(sampiran):
        return "⚠️ Isi kedua baris sampiran dulu."
    try:
        out = chat(model, build_messages(mode, tema=tema or None, sampiran=sampiran),
                   temperature=suhu, num_predict=CFG["generasi"]["num_predict"])
    except Exception as e:  # noqa: BLE001 - tampilkan error ke pengguna demo
        return f"❌ Gagal memanggil Ollama ({model}): {e}"
    baris, patuh = parse_output(out, mode)
    lengkap = (sampiran + baris) if sampiran else baris
    cek = cek_pantun(lengkap)
    lencana = " · ".join([
        f"{'✅' if cek.empat_baris else '❌'} 4 baris",
        f"{'✅' if cek.rima_abab else '❌'} rima a-b-a-b {('(' + '-'.join(cek.rima) + ')') if cek.rima else ''}",
        f"{'✅' if cek.suku_kata_ok else '❌'} suku kata {cek.suku_kata or ''}",
        f"{'✅' if patuh else '⚠️'} format bersih",
    ])
    return "**Output mentah:**\n\n```\n" + out.strip() + "\n```\n\n" + lencana


def bangkitkan(mode, tema, s1, s2, suhu):
    return (_tampilkan(CFG["models"]["base"], mode, tema, s1, s2, suhu),
            _tampilkan(CFG["models"]["ft"], mode, tema, s1, s2, suhu))


def buat_ui() -> gr.Blocks:
    with gr.Blocks(title="Generator Pantun") as ui:
        gr.Markdown("# 🪶 Generator Pantun\nBandingkan model **sebelum** dan **sesudah** fine-tuning.")
        with gr.Row():
            mode = gr.Radio([MODE_TEMA, MODE_SAMPIRAN], value=MODE_TEMA, label="Mode")
            suhu = gr.Slider(0.1, 1.5, value=CFG["generasi"]["temperature"], step=0.1, label="Temperature")
        tema = gr.Textbox(label="Tema", placeholder="mis. persahabatan, pendidikan, lebaran")
        with gr.Row(visible=False) as baris_sampiran:
            s1 = gr.Textbox(label="Sampiran baris 1", placeholder="Pergi ke pasar membeli tomat,")
            s2 = gr.Textbox(label="Sampiran baris 2", placeholder="Jangan lupa membeli kain,")
        tombol = gr.Button("Buat pantun", variant="primary")
        with gr.Row():
            with gr.Column():
                gr.Markdown(f"### Sebelum fine-tuning\n`{CFG['models']['base']}`")
                out_base = gr.Markdown()
            with gr.Column():
                gr.Markdown(f"### Sesudah fine-tuning\n`{CFG['models']['ft']}`")
                out_ft = gr.Markdown()

        mode.change(lambda m: (gr.update(visible=m == MODE_TEMA), gr.update(visible=m == MODE_SAMPIRAN)),
                    mode, [tema, baris_sampiran])
        tombol.click(bangkitkan, [mode, tema, s1, s2, suhu], [out_base, out_ft])
    return ui


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--share", action="store_true", help="buat link publik sementara (gradio.live)")
    ap.add_argument("--port", type=int, default=7860)
    args = ap.parse_args()
    buat_ui().launch(share=args.share, server_port=args.port)


if __name__ == "__main__":
    main()
