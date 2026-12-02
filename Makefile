# Pintasan perintah. Pengguna Windows tanpa `make`: salin perintah di kanan ke terminal.
PY ?= python

.PHONY: setup data audit test eval-base eval-ft score modelfile ollama-create app loss

setup:            ## pasang dependensi laptop + paket pantun
	$(PY) -m pip install -r requirements.txt && $(PY) -m pip install -e .

data:             ## pipeline data lengkap (Anggota 1)
	$(PY) -m pantun.data.download
	$(PY) -m pantun.data.clean
	$(PY) -m pantun.data.label_tema
	$(PY) -m pantun.data.build_jsonl
	$(PY) -m pantun.data.analyze

audit:            ## audit kualitas data + lembar cek manual 50 pantun (Anggota 1)
	$(PY) -m pantun.data.audit

test:             ## jalankan semua tes (wajib sebelum commit)
	$(PY) -m pytest -q

loss:             ## gambar kurva loss dari log training (Anggota 2)
	$(PY) -m pantun.train.plot_loss

modelfile:        ## buat deploy/Modelfile dari GGUF (Anggota 3)
	$(PY) -m pantun.deploy.make_modelfile

ollama-create: modelfile
	ollama create pantun-llama32 -f deploy/Modelfile

eval-base:        ## output model dasar (Anggota 4)
	$(PY) -m pantun.eval.generate --tag base

eval-ft:          ## output model fine-tuned (Anggota 4)
	$(PY) -m pantun.eval.generate --tag ft

score:            ## hitung metrik & tabel perbandingan (Anggota 4)
	$(PY) -m pantun.eval.score

app:              ## jalankan demo Gradio (Anggota 3)
	$(PY) -m pantun.app.gradio_app
