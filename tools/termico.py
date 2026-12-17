#!/usr/bin/env python3
"""Assinatura termica dos testes.

  tools/termico.py run <perfil> <label> [args do am5 run]   roda o teste e amostra as temperaturas
  tools/termico.py resumo                                   regera runs/termico.md com todos os testes
"""
import csv, glob, json, os, subprocess, sys, time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SENSORES = ('dimm', 'tctl', 'ccd0', 'ccd1')
INTERVALO = 10


def ler_temps():
    try:
        r = subprocess.run(['./bin/am5', 'status'], cwd=RAIZ, capture_output=True, text=True, timeout=60)
        t = json.JSONDecoder().raw_decode(r.stdout[r.stdout.index('{'):])[0]['temps']   # depois do JSON vem o diario
        d = t.get('dimm') or []
        return {'dimm': max(d) if isinstance(d, list) and d else (d or None),
                **{k: t.get(k) for k in SENSORES[1:]}}
    except Exception:            # host ocupado ou fora: a amostra fica de fora, o teste segue
        return None


def run(args):
    perfil, label = args[0], args[1]
    pasta = os.path.join(RAIZ, 'runs', label)
    os.makedirs(pasta, exist_ok=True)
    nome = os.path.join(pasta, f'termico-{perfil}-{time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())}.csv')
    p = subprocess.Popen(['./bin/am5', 'run', perfil, label] + args[2:], cwd=RAIZ)
    t0 = time.time()
    with open(nome, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['seg', *SENSORES])
        while True:
            fim = p.poll() is not None
            t = ler_temps()
            if t:
                w.writerow([int(time.time() - t0), *[t[k] for k in SENSORES]])
                f.flush()
            if fim:
                break
            time.sleep(INTERVALO)
    print('termico:', os.path.relpath(nome, RAIZ))
    resumo()
    sys.exit(p.returncode)


def resumo():
    linhas = []
    for j in glob.glob(os.path.join(RAIZ, 'runs', '*', '*.json')):
        perfil = os.path.basename(j)[:-5]
        if perfil not in ('bench', 'quick', 'full', 'endurance'):
            continue
        d = json.load(open(j))
        r = d.get('res', d)
        pico = r.get('pico_c') or {}
        linhas.append((r.get('inicio', ''), os.path.basename(os.path.dirname(j)), perfil, r.get('status', ''),
                       [pico.get(k, '') for k in SENSORES]))
    out = ['# Assinatura termica', '', 'Picos por teste (graus C). Corte: DIMM 70, Tctl 95,5.', '',
           '| inicio (UTC) | teste | perfil | resultado | DIMM | Tctl | CCD0 | CCD1 |', '|---|---|---|---|---|---|---|---|']
    for ini, label, perfil, st, p in sorted(linhas):
        out.append(f'| {ini[:16]} | {label} | {perfil} | {st} | ' + ' | '.join(str(v) for v in p) + ' |')
    series = sorted(glob.glob(os.path.join(RAIZ, 'runs', '*', 'termico-*.csv')))
    if series:
        out += ['', '## Series (amostra a cada ~10 s)', '',
                '| arquivo | duracao (s) | sensor | inicio | media | pico | s ate o pico |', '|---|---|---|---|---|---|---|']
        for s in series:
            rows = list(csv.DictReader(open(s)))
            for k in SENSORES:
                v = [(int(r['seg']), float(r[k])) for r in rows if r.get(k)]
                if not v:
                    continue
                pico = max(v, key=lambda a: a[1])
                out.append(f'| {os.path.relpath(s, RAIZ)} | {v[-1][0]} | {k} | {v[0][1]:.1f} | '
                           f'{sum(x for _, x in v) / len(v):.1f} | {pico[1]:.1f} | {pico[0]} |')
    open(os.path.join(RAIZ, 'runs', 'termico.md'), 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'run':
        run(sys.argv[2:])
    elif sys.argv[1:] == ['resumo']:
        resumo()
    else:
        sys.exit(__doc__)
