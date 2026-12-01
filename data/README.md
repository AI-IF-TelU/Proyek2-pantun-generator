# data/

| Folder | Isi | Di-commit? |
|---|---|---|
| `raw/` | `sampiran.txt` asli dari sumber. **Jangan diedit.** | ❌ (unduh dengan `python -m pantun.data.download`) |
| `interim/` | hasil sementara: `pantun_bersih.jsonl`, `pantun_bertema.jsonl`, cache label LLM | ❌ |
| `processed/` | `train/val/test.jsonl`, input training | ✅ (dibutuhkan Colab) |
| `eval/` | `prompts_uji.jsonl`, prompt evaluasi | ✅ |

Skema tiap file: `docs/02_DATA_SPEC.md`.

## Sumber & lisensi

**Sampiran**: 7,8 ribu pantun Indonesia yang dikumpulkan dari berbagai sumber online.
- Repo: https://github.com/ir-nlp-csui/sampiran
- Hugging Face: https://huggingface.co/datasets/SEACrowd/sampiran
- Lisensi: **AGPL-3.0**. Turunan data (processed/) mengikuti lisensi yang sama; cantumkan sitasi di tutorial.

```bibtex
@article{siallagan2023pantun,
  title   = {Poetry Generation for Indonesian Pantun: Comparison Between SeqGAN and GPT-2},
  author  = {Siallagan, Emmanuella Anggi and Alfina, Ika},
  journal = {Jurnal Ilmu Komputer dan Informasi},
  volume  = {16}, number = {1}, pages = {59--67}, year = {2023},
  doi     = {10.21609/jiki.v16i1.1113}
}
```

Alternatif/tambahan: dataset pantun terstruktur di Mendeley Data (DOI 10.17632/xcnbn5rpzn); **cek lisensinya dulu**
sebelum dipakai, lalu catat keputusannya di `docs/03_DECISIONS.md`.
