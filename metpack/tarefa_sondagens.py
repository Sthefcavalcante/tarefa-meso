"""
tarefa_sondagens.py - Processamento das 3 radiossondagens (Piraí do Sul – PR e Planaltos PR/SC (08/08/2026))
Estação WMO 83840 — Curitiba — Aeroporto Afonso Pena (SBCT)
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from getsounding_wyoming import getsounding_wyoming
from skewt import skewt
from tcon_emanuel import tcon_emanuel

CASOS = [
    ('ESTÁVEL',  83840, (2026, 8, 4, 12)),
    ('NEUTRA',   83840, (2026, 8, 8, 0)),
    ('INSTÁVEL', 83840, (2026, 8, 8, 12)),
]
CORTE_EMANUEL = False

for regime, est, (a, m, d, h) in CASOS:
    rotulo = f'{regime}: {est} {d:02d}/{m:02d}/{a:04d} {h:02d}Z'
    # as saídas ficam dentro de metpack/, e não na pasta de onde o notebook é executado
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'emanuel_{a:04d}{m:02d}{d:02d}_{h:02d}')
    os.makedirs(pasta, exist_ok=True)
    data, header, status, fonte = getsounding_wyoming(est, a, m, d, h, pasta_saida=pasta)
    if status != 1:
        continue
    ok = np.all(np.isfinite(data[:, [0, 2, 4]]), axis=1)
    skewt(data[ok, 0], data[ok, 2], data[ok, 4] / 100.0, title=rotulo, savepath=os.path.join(pasta, 'skewt.png'))
    tcon_emanuel(pasta, rotulo, CORTE_EMANUEL)
