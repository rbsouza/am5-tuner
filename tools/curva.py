#!/usr/bin/env python3
"""Indice de beneficio da curva de potencia (CPU). Uso: tools/curva.py label=PPT ...  ex.: tools/curva.py cpu-c1-115w=115
B = sqrt(S_int*E_int*S_yc*E_yc); S = velocidade/fabrica; E = S * P_tomada_fabrica/P_tomada; P_tomada = 1,23*P_pacote + resto.
Fabrica: int64-32t 83782 bogo/s a 199,3 W; yc 2,5b 36,23 s a 154,7 W. Resto da maquina: 45, 90 e 122 W (suposicao)."""
import json
import math
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I0, PI0, Y0, PY0 = 83782, 199.3, 36.23, 154.7
for arg in sys.argv[1:]:
    label, _, nome = arg.partition('=')
    r = json.load(open(f'{RAIZ}/runs/{label}/cpu-{label}.json'))
    d = {t['teste']: t for t in r['testes']}
    yc = [t for k, t in d.items() if k.startswith('yc-32t')]
    i, pi = d['int64-32t']['bogo_s'], d['int64-32t']['w_med']
    y, py = sum(t['yc_seg'] for t in yc) / len(yc), sum(t['w_med'] for t in yc) / len(yc)
    out = []
    for off in (45, 90, 122):
        f = lambda p: 1.23 * p + off
        si, sy = i / I0, Y0 / y
        ei, ey = si * f(PI0) / f(pi), sy * f(PY0) / f(py)
        out.append(f'B {math.sqrt(si * ei * sy * ey):.3f}')
    print(f'{nome or label:>8}  int {i:.0f}@{pi:.1f}W  yc {y:.2f}s@{py:.1f}W  1T {d["int64-1t-ccd0"]["bogo_s"]:.0f}/{d["int64-1t-ccd1"]["bogo_s"]:.0f}  '
          + '  '.join(out) + f'  [{r["status"]}]')
