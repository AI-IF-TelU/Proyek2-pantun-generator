"""Regresi penilaian dan UI pada pengulangan sampiran yang dilaporkan Haikal."""

from pantun.app.gradio_app import periksa
from pantun.eval.score import nilai_output


SAMPIRAN = ['Gemuruh tubuh bukan kepalang,', 'Diasah lembing berkilat-kilat,']
ISI = ['Bunyi pedih mengguncang jiwa,', 'Mata memandang sang pemenang.']


def test_score_dan_ui_memakai_isi_setelah_sampiran_diulang():
    output = 'Sampiran:\n' + '\n'.join(SAMPIRAN) + '\nIsi:\n' + '\n'.join(ISI)
    row = {'id': 'uji-smp-003', 'mode': 'sampiran', 'sampiran': SAMPIRAN, 'output': output}
    hasil = nilai_output(row, set())
    baris, cek, patuh = periksa(output, 'sampiran', SAMPIRAN)
    assert hasil['pantun'] == baris == SAMPIRAN + ISI
    assert hasil['valid'] == cek.valid is False
    assert hasil['orisinal'] is False
    assert hasil['format_patuh'] == patuh is False


def test_score_tolak_output_yang_hanya_menyalin_sampiran():
    row = {'id': 'salinan', 'mode': 'sampiran', 'sampiran': SAMPIRAN,
           'output': '\n'.join(SAMPIRAN)}
    hasil = nilai_output(row, set())
    assert hasil['pantun'] == SAMPIRAN
    assert not hasil['empat_baris'] and not hasil['valid'] and not hasil['format_patuh']
