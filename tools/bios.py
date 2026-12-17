#!/usr/bin/env python3
"""bios - opera a tela do PVE (BIOS MSI, GRUB, Memtest86+, console) pelo One-KVM sem gastar tokens com imagem.
Captura pelo MCP do One-KVM (HTTP), OCR local (tesseract) e teclado. Calibracao em data/bios-ui.json (voce pode editar).

  tela                          classifica a tela (bios|post|preta|sem-sinal|grub|memtest|pve|panic|desconhecida) + texto
                                + 'estado' da BIOS (bios_menu|bios_busca|bios_popup|bios_modal_f10|bios_modal_discard|bios_modal_alerta)
  ler                           itens visiveis da BIOS: nome, valor, selecionado
  tecla K [K ...] [--forcar]    ex.: f7  ctrl+f  down*5  enter  wait:800  texto:1.200  +
                                movimento (down*N...) e confirmacao (enter/esc/F*/ctrl+*) vao em chamadas separadas.
                                esc so em busca/popup/F10 (senao use --forcar); enter no Discard e recusado
  digitar TEXTO
  esperar ALVO [ALVO ...] [--timeout S] [--del]   ALVO = tipo de tela ou texto:REGEX; --del insiste no Delete no POST
  memtest [--min 15] [--label L]                  FALHOU no 1o erro, TRAVOU se o relogio parar, PASSOU apos N min
  buscar NOME                   Ctrl+F + NOME; lista os resultados
  setar NOME VALOR [--indice N] busca, seleciona, muda e confere (NOME/VALOR como em data/limits.json)
  aplicar LABEL [--mapa]        setar cada mudanca de runs/LABEL/proposta.json, na ordem; para no 1o erro; termina em revisar.
                                --mapa: teclas pelo mapa de data/bios-ui.json (so rotas calibradas; senao recusa antes de tocar)
  revisar LABEL [--permitir RX] F10: rola o resumo (down*4), le [de]->[para] e compara SO o valor novo com a proposta.
                                NAO confirma. rc!=0 se faltar item, linha ilegivel ou PROIBIDO
  perfil-salvar NOME [--passo P] [--confirmo]    roteiro F9 (NAO CALIBRADO): para e devolve foto em cada escolha
  perfil-carregar NOME [--passo P] [--confirmo]  roteiro F8 (NAO CALIBRADO)
  foto [ARQ]                    salva a captura (JPEG) para voce olhar so quando o OCR nao bastar

Saida: JSON. Sucesso: rc 0. Erro: rc != 0 e "erro". Toda captura fica em runs/_atual/telas/ultima.jpg.
Se o KVM falhar no meio de um envio de teclas, a tecla pode ter sido enviada: rode "tela" antes de repetir.
"""
import argparse, base64, difflib, itertools, json, os, re, subprocess, sys, time, unicodedata, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
RUNS, DATA, TELAS = ROOT + '/runs', ROOT + '/data', ROOT + '/runs/_atual/telas'
UI = json.load(open(DATA + '/bios-ui.json'))
LIM = json.load(open(DATA + '/limits.json'))['perm']
try:
    import cv2, numpy as np
except ImportError:
    print(json.dumps({'ok': False, 'erro': 'falta python3-opencv/python3-numpy (apt)'})); sys.exit(1)


def die(msg, code=1, **k):
    print(json.dumps({'ok': False, 'erro': msg, **k}, ensure_ascii=False, indent=1)); sys.exit(code)


def out(**k):
    print(json.dumps({'ok': True, **k}, ensure_ascii=False, indent=1))


def log(**k):
    os.makedirs(TELAS, exist_ok=True)
    with open(RUNS + '/_atual/bios.log', 'a') as f:
        f.write(json.dumps({'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), **k}, ensure_ascii=False) + '\n')


# ---------------- One-KVM: MCP por HTTP, sem passar pelo modelo ----------------
_ids, _last, _cfg = itertools.count(1), [0.0], {}


def kvm(tool, args, repetir, timeout=60):
    """repetir=False para teclas: erro de rede nao prova que a acao nao aconteceu."""
    if not _cfg:
        try:
            s = json.load(open(os.path.expanduser('~/.claude.json')))['projects'][ROOT]['mcpServers']['one-kvm']
            _cfg.update(url=s['url'], auth=s['headers']['Authorization'])
        except (OSError, KeyError, ValueError):
            die('MCP one-kvm nao configurado para este projeto (./install.sh)')
    body = json.dumps({'jsonrpc': '2.0', 'id': next(_ids), 'method': 'tools/call',
                       'params': {'name': tool, 'arguments': args}}).encode()
    ultimo_erro = ''
    for tent in range(5):
        time.sleep(max(0.0, 0.25 - (time.time() - _last[0])))      # 5 req/s no One-KVM
        req = urllib.request.Request(_cfg['url'], body, {'Authorization': _cfg['auth'], 'Content-Type': 'application/json',
                                                         'Accept': 'application/json, text/event-stream'})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                txt = r.read().decode()
        except Exception as e:
            _last[0] = time.time()
            if not repetir or tent == 4:
                die(f'KVM falhou ({e}); a acao pode ter acontecido: rode "tela" antes de repetir', 6)
            time.sleep(1 + tent); continue
        _last[0] = time.time()
        msg = None
        for l in txt.splitlines():
            l = l[5:].strip() if l.startswith('data:') else l.strip()
            if l.startswith('{'):
                msg = json.loads(l)
        res = (msg or {}).get('result') or {}
        err = json.dumps(msg.get('error')) if msg and 'error' in msg else \
            ' '.join(c.get('text', '') for c in res.get('content', [])) if res.get('isError') else ''
        if 'rate' in err.lower() or (repetir and 'fresh video frame' in err.lower()):
            ultimo_erro = err
            time.sleep(2 if 'rate' not in err.lower() else 1); continue                                  # recusado por taxa: nao executou
        if not msg or err:
            die(f'KVM: {err or "resposta vazia"}'[:400], 6)
        return res
    die(f'KVM: recusado ate esgotar as tentativas ({(ultimo_erro or "limite de taxa")[:200]})', 6)


def shot():
    for c in kvm('one_kvm_screenshot', {'quality': UI['jpeg_qualidade']}, True)['content']:
        if c.get('type') == 'image':
            img = cv2.imdecode(np.frombuffer(base64.b64decode(c['data']), np.uint8), cv2.IMREAD_COLOR)
            if img is not None:
                os.makedirs(TELAS, exist_ok=True); cv2.imwrite(TELAS + '/ultima.jpg', img)
                return img
    die('KVM nao devolveu imagem', 6)


def acoes(specs):
    a = []
    for s in specs:
        if s.startswith('wait:'):
            a.append({'type': 'wait', 'ms': int(s[5:])}); continue
        if s.startswith('texto:'):
            # a BIOS perde caracteres quando o KVM digita a string de uma vez (1a visita, 10/12):
            # letra a letra, com keypress e pausa curta; a busca da BIOS nao diferencia maiusculas
            for ch in s[6:]:
                if ch.isascii() and (ch.isalnum() or ch == ' '):
                    a.append({'type': 'keypress', 'keys': ['space' if ch == ' ' else ch.lower()],
                              'hold_ms': UI['hold_ms']})
                else:
                    a.append({'type': 'type', 'text': ch})
                a.append({'type': 'wait', 'ms': UI.get('espera_char_ms', 120)})
            a.append({'type': 'wait', 'ms': UI['espera_tecla_ms']}); continue
        k, _, n = s.rpartition('*') if re.search(r'\*\d+$', s) else (s, '', '1')
        for _ in range(int(n)):
            a.append({'type': 'type', 'text': k} if k in ('+', '-') else
                     {'type': 'keypress', 'keys': k.lower().split('+'), 'hold_ms': UI['hold_ms']})
            a.append({'type': 'wait', 'ms': UI['espera_tecla_ms']})
    return a


def _transicao(spec):
    """Tecla que muda a tela (enter, esc, F*, ctrl+*...): vai sozinha, com a tela estabilizada antes e depois."""
    if spec.startswith(('wait:', 'texto:')):
        return False
    k = spec.rpartition('*')[0] if re.search(r'\*\d+$', spec) else spec
    return k.lower() in UI.get('teclas_transicao', ['enter', 'esc']) or '+' in k.rstrip('+') and k.lower() != '+'


def grupos_teclas(specs):
    """Agrupa specs: movimentos/texto consecutivos juntos; cada tecla de transicao em grupo proprio."""
    g, cur = [], []
    for s in specs:
        if _transicao(s):
            if cur:
                g.append(cur); cur = []
            g.append([s])
        else:
            cur.append(s)
    if cur:
        g.append(cur)
    return g


def tecla(*specs):
    log(teclas=list(specs))
    for n, grupo in enumerate(grupos_teclas(specs)):
        if n:
            time.sleep(UI['espera_tela_ms'] / 1000)                  # estabiliza entre 'down*N' e 'enter'
        a = acoes(grupo)
        for i in range(0, len(a), 30):                               # lote <= 32 acoes e < 30 s
            kvm('one_kvm_execute_actions', {'actions': a[i:i + 30]}, False, timeout=90)
    time.sleep(UI['espera_tela_ms'] / 1000)


# ---------------- OCR ----------------
def _cinza(img, verde=False):
    """verde=True: canal verde (a faixa rosa da selecao vira escura e o texto branco continua claro)."""
    g = img[:, :, 1].copy() if verde else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return 255 - g if np.median(g) < 110 else g                      # tesseract le melhor texto escuro em fundo claro


def recorte(img, area):
    """area = fracoes (x0, y0, x1, y1) da imagem."""
    H, W = img.shape[:2]
    x0, y0, x1, y1 = area
    return img[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]


def ocr_texto(img, psm=6, escala=2.0, verde=False):
    """OCR em texto corrido (uma string por linha, em branco removidas): para caixas de texto como o diff do F10."""
    g = _cinza(img, verde)
    g = cv2.resize(g, None, fx=escala, fy=escala, interpolation=cv2.INTER_CUBIC) if escala != 1 else g
    r = subprocess.run(['tesseract', 'stdin', 'stdout', '--psm', str(psm), '-l', 'eng'],
                       input=cv2.imencode('.png', g)[1].tobytes(), capture_output=True, timeout=90)
    return [l.rstrip() for l in r.stdout.decode(errors='replace').splitlines() if l.strip()]


def ocr(img, verde=False):
    g = _cinza(img, verde)
    f = UI['ocr_escala']
    g = cv2.resize(g, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC) if f != 1 else g
    r = subprocess.run(['tesseract', 'stdin', 'stdout', '--psm', str(UI['ocr_psm']), '-l', 'eng', 'tsv'],
                       input=cv2.imencode('.png', g)[1].tobytes(), capture_output=True, timeout=90)
    ws = []
    for l in r.stdout.decode(errors='replace').splitlines()[1:]:
        c = l.split('\t')
        if len(c) >= 12 and c[11].strip() and float(c[10]) >= UI['ocr_conf_min']:
            x, y, w, h = (int(int(v) / f) for v in c[6:10])
            ws.append({'x': x, 'y': y, 'w': w, 'h': h, 't': c[11].strip()})
    return ws


def sel_banda(img):
    """Faixa rosa da linha selecionada (por cor, nao depende do OCR). Devolve (x, y, w, h) ou None. NAO CALIBRADO na
    pagina de itens: ajuste 'sel_rosa' em data/bios-ui.json olhando a foto."""
    c = UI.get('sel_rosa', {})
    H, W = img.shape[:2]
    m = _rosa(img)
    m[:int(c.get('y_min', 0.15) * H)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 25), np.uint8))
    _, _, st, _ = cv2.connectedComponentsWithStats(m)
    cand = [(int(a), int(x), int(y), int(w), int(h)) for x, y, w, h, a in st[1:]
            if w >= c.get('w_min', 0.2) * W and 10 <= h <= c.get('h_max', 0.12) * H and a >= 0.5 * w * h]
    return max(cand)[1:] if cand else None


def _palavras(img, colunas=None):
    if not colunas:
        return ocr(img)
    W = img.shape[1]; ws = []
    for x0, x1 in colunas:                                           # uma passada por coluna: a ajuda fica de fora
        ox = int(x0 * W)
        for w in ocr(img[:, ox:int(x1 * W)]):
            w['x'] += ox; ws.append(w)
    return ws


def linhas(img, colunas=None):
    """Agrupa palavras em linhas e colunas; marca a linha selecionada (faixa rosa; sem rosa, fundo destoante).
    Se a faixa rosa nao tem texto legivel, entra uma linha sintetica 'ilegivel' na posicao dela."""
    ws = _palavras(img, colunas)
    if not ws:
        return []
    ws.sort(key=lambda w: w['y'] + w['h'] / 2)
    mh = float(np.median([w['h'] for w in ws]))
    rows, cur = [], [ws[0]]
    for w in ws[1:]:
        if abs(w['y'] + w['h'] / 2 - np.mean([v['y'] + v['h'] / 2 for v in cur])) <= mh * 0.6:
            cur.append(w)
        else:
            rows.append(cur); cur = [w]
    rows.append(cur)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); H, W = g.shape
    fundo = int(np.bincount(g.ravel(), minlength=256).argmax())
    ax0, ay0, ax1, ay1 = (int(v * d) for v, d in zip(UI['area_itens'], (W, H, W, H)))
    res = []
    for r in rows:
        r.sort(key=lambda w: w['x'])
        segs = [[r[0]]]
        for w in r[1:]:
            p = segs[-1][-1]
            if w['x'] - (p['x'] + p['w']) > mh * UI['gap_coluna']:
                segs.append([w])
            else:
                segs[-1].append(w)
        y0, y1 = min(w['y'] for w in r), max(w['y'] + w['h'] for w in r)
        x0, x1 = min(w['x'] for w in r), max(w['x'] + w['w'] for w in r)
        pad = max(2, int(mh * 0.3))
        band = g[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
        bg = int(np.bincount(band.ravel(), minlength=256).argmax())
        cols = [{'x': s[0]['x'], 't': ' '.join(w['t'] for w in s)} for s in segs]
        res.append({'y': y0, 'yc': (y0 + y1) // 2, 'x': x0, 'cols': cols, 'texto': ' | '.join(c['t'] for c in cols),
                    'sel': abs(bg - fundo) >= UI['sel_delta'],
                    'item': ax0 <= x0 and x1 <= ax1 and ay0 <= y0 and y1 <= ay1})
    banda = sel_banda(img)
    if banda:
        bx, by, bw, bh = banda
        for r in res:
            r['sel'] = by - 2 <= r['yc'] <= by + bh + 2
        if not any(r['sel'] for r in res):
            res.append({'y': by, 'yc': by + bh // 2, 'x': bx, 'cols': [], 'texto': '', 'sel': True, 'item': True,
                        'ilegivel': True})
            res.sort(key=lambda r: r['yc'])
    return res


def itens(rows, W=1920):
    its = []
    for r in rows:
        if not r['item']:
            continue
        if not r['cols']:                                            # linha rosa sem texto legivel: so a posicao
            its.append({'nome': '?', 'valor': None, 'meio': [], 'sel': r['sel'], 'y': r['y'], 'ilegivel': True})
            continue
        c = r['cols']
        val = c[-1]['t'].strip('[] ') if len(c) > 1 and c[-1]['x'] > W * UI['valor_x_min'] else None
        its.append({'nome': c[0]['t'], 'valor': val, 'meio': [x['t'] for x in (c[1:-1] if val else c[1:])],
                    'sel': r['sel'], 'y': r['y']})
    return its


def classificar(img, rows):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    txt = '\n'.join(r['texto'] for r in rows)
    if g.mean() < 8 and g.std() < 8 and len(rows) < 2:
        return 'preta'
    for tipo, rx in UI['tipos'].items():
        if re.search(rx, txt, re.I | re.M):
            return tipo
    if (cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 1] > 120).mean() > 0.4 and len(rows) < 4:
        return 'sem-sinal'                                           # barras de cor do capturador
    return 'desconhecida'


def estado_bios(img, rows, base=None):
    """Em que tela da BIOS estamos, para decidir se uma tecla e segura. Ordem importa: o F10 e o Discard desenham por
    cima da busca/menu. 'bios_popup' so e detectavel com 'base' (captura anterior ao popup): faixa rosa nova.
    Devolve bios_modal_f10|bios_modal_discard|bios_modal_alerta|bios_busca|bios_popup|bios_menu|desconhecida."""
    txt = '\n'.join(r['texto'] for r in rows)
    E = UI['estados']
    for est in ('bios_modal_f10', 'bios_modal_discard', 'bios_modal_alerta', 'bios_busca'):
        if re.search(E[est], txt, re.I | re.M | re.S):
            return est
    if base is not None and _faixa_nova(img, base):
        return 'bios_popup'
    return 'bios_menu' if re.search(UI['tipos']['bios'], txt, re.I | re.M) else 'desconhecida'


def _ver4(recortar=True):
    img = shot(); rows = linhas(img); tipo = classificar(img, rows)
    for _ in range(3):                      # o KVM mostra 'sem sinal' por instantes depois de uma tecla (visto na BIOS)
        if tipo != 'sem-sinal':
            break
        time.sleep(1.5); img = shot(); rows = linhas(img); tipo = classificar(img, rows)
    est = estado_bios(img, rows)
    bc = UI.get('busca_recorte') or {}
    if recortar and est == 'bios_busca' and bc.get('ativo'):     # lista da busca: recorta nome|valor e deixa a ajuda de fora
        r2 = linhas(img, [tuple(c) for c in bc['colunas']])
        if any(r['texto'] for r in r2):
            rows = r2
    return img, rows, tipo, est


def ver(recortar=True):
    return _ver4(recortar)[:3]


# ---------------- comparacao ----------------
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9.+=/]+', ' ', s).strip()


def mesmo_nome(a, b):
    a, b = norm(a), norm(b)
    return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= UI['nome_similaridade']


def em_volts(nome):
    return re.search(UI['numero']['em_volts'], nome) is not None


def valor_bate(nome, lido, alvo):
    if lido is None:
        return False
    l, a = norm(lido), norm(alvo)
    if a == 'auto':
        return l.startswith('auto')
    if 'min' in LIM.get(nome, {}):
        n = re.findall(r'\d+(?:\.\d+)?', l.replace('o', '0'))
        if not n:
            return False
        v = float(n[0]) * (1000 if em_volts(nome) and float(n[0]) < 10 else 1)
        return abs(v - int(alvo)) < 0.6
    return l == a                                                    # lista: exato, sem aproximar


def fmt(nome, valor):
    if norm(valor) == 'auto' or 'min' not in LIM.get(nome, {}):
        return valor
    return UI['numero']['tensao_formato'].format(v=int(valor) / 1000) if em_volts(nome) else str(int(valor))


# ---------------- BIOS ----------------
def _rosa(img):
    return cv2.inRange(img, (85, 0, 185), (205, 95, 255))                 # BGR do JPEG: rosa da linha selecionada


def _faixa_nova(img, base):
    """Faixa rosa que apareceu depois de abrir o popup (o OCR perde o texto dela). Devolve (y_centro, altura) ou None."""
    if img.shape != base.shape:
        return None
    n, _, st, _ = cv2.connectedComponentsWithStats(cv2.subtract(_rosa(img), _rosa(base)))
    c = [(float(a), y + h / 2.0, float(h)) for x, y, w, h, a in st[1:] if h >= 5 and w >= 2 * h and a > 0.5 * w * h]
    return None if not c else (lambda m: (float(m[1]), float(m[2])))(max(c))


def _botao_rosa(img):
    """Texto do botao com foco (rosa) de um modal (Yes/No, Ok/Cancel). None se nao achar o botao."""
    H, W = img.shape[:2]
    m = _rosa(img); m[:int(H * 0.5)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 9), np.uint8))
    _, _, st, _ = cv2.connectedComponentsWithStats(m)
    c = [(int(a), int(x), int(y), int(w), int(h)) for x, y, w, h, a in st[1:]
         if 20 <= h <= 0.12 * H and w >= 1.5 * h and w <= 0.4 * W and a >= 0.5 * w * h]
    if not c:
        return None
    _, x, y, w, h = max(c)
    return ' '.join(ocr_texto(img[y:y + h, x:x + w], psm=7, escala=2.0, verde=True)) or None


def esc_seguro(est):
    """Unico caminho para mandar Esc: so nos estados em que ele fecha algo sem risco (busca, popup, F10)."""
    if est not in UI['esc_seguro']:
        die(f'esc recusado no estado {est}: na pagina principal ele abre o Discard Changes and Exit', estado=est,
            foto=TELAS + '/ultima.jpg')
    tecla('esc')


def cancelar_discard():
    """'Discard Changes and Exit' abre com foco em Ok (= descartar tudo). Nunca Enter direto: left, confirmar Cancel."""
    tecla('left')
    botao = _botao_rosa(shot())
    if not botao or 'cancel' not in norm(botao):
        die('Discard: nao confirmei o foco em Cancel; NAO mandei enter (foco inicial e Ok = descartar tudo)', botao=botao,
            foto=TELAS + '/ultima.jpg')
    tecla('enter')
    img, rows, _, est = _ver4()
    if est == 'bios_modal_discard':
        die('Discard continua aberto depois do Cancel', foto=TELAS + '/ultima.jpg')
    return est


def garantir_menu():
    """Leva a BIOS ao estado bios_menu fechando, com a tecla segura de cada caso, busca/popup/F10/Discard/alerta."""
    for _ in range(5):
        img, rows, tipo, est = _ver4()
        if est == 'bios_menu':
            return img, rows
        if est in ('bios_busca', 'bios_modal_f10'):
            esc_seguro(est)
        elif est == 'bios_modal_discard':
            cancelar_discard()
        elif est == 'bios_modal_alerta':
            tecla('enter')                                           # "Invalid Input Range": Enter descarta o aviso
        else:
            die('nao estou na BIOS', tela=tipo, estado=est, linhas=[r['texto'] for r in rows][:20], foto=TELAS + '/ultima.jpg')
        time.sleep(1)
    die('nao consegui voltar ao menu da BIOS', foto=TELAS + '/ultima.jpg')


def _resultado(it, nome):
    """Item da lista de busca que corresponde a NOME (a propria caixa '<texto> | N results found.' nao conta)."""
    return mesmo_nome(it['nome'], nome) and 'results found' not in (it['valor'] or '').lower()


def buscar(nome):
    garantir_menu()                                                   # fecha busca anterior/popup/modal pela tecla segura
    b = UI['busca']
    tecla(*b['abrir'])
    img, rows, tipo, est = _ver4()
    if est != 'bios_busca':                                           # foco em campo numerico: Ctrl+F nao abre a busca
        die('Ctrl+F nao abriu a busca (foco num campo numerico?). NAO digitei nada: texto em campo numerico ja zerou o '
            'SoC para Auto. Volte o foco a uma linha da pagina e repita.', estado=est, tela=tipo,
            linhas=[r['texto'] for r in rows][:20], foto=TELAS + '/ultima.jpg')
    tecla(*b['limpar']); tecla('texto:' + nome, *b['confirmar'])
    img, rows, tipo, est = _ver4()
    if est != 'bios_busca':
        die('a busca nao esta aberta depois de digitar', estado=est, foto=TELAS + '/ultima.jpg')
    return img, rows, [i for i in itens(rows, img.shape[1]) if _resultado(i, nome)]


def focar(nome, k, W):
    """Move o destaque ate o k-esimo item com esse nome. Devolve o item."""
    tecla(*UI['busca']['ir_resultados'])
    for _ in range(UI['max_passos']):
        img, rows, _ = ver(); its = itens(rows, W)
        alvos = [i for i, it in enumerate(its) if _resultado(it, nome)]
        sel = [i for i, it in enumerate(its) if it['sel']]
        if len(alvos) <= k:
            # unico resultado com a linha rosa sem texto legivel: pela posicao so pode ser ele
            cand = [i for i, it in enumerate(its) if 'results found' not in (it['valor'] or '').lower()]
            if k == 0 and len(cand) == 1 and its[cand[0]].get('ilegivel') and its[cand[0]]['sel']:
                return its[cand[0]]
            die('o resultado sumiu da tela', itens=its)
        if not sel:
            die('nao achei a linha destacada: ajuste sel_rosa/sel_delta/area_itens em data/bios-ui.json olhando a foto',
                foto=TELAS + '/ultima.jpg', itens=its)
        d = alvos[k] - sel[0]
        if d == 0:
            return its[alvos[k]]
        tecla(('down' if d > 0 else 'up') + ('*%d' % min(abs(d), 3)))
    die('nao consegui chegar ao item', itens=its)


def _val(it, rows):
    """Na tela de busca o painel de ajuda ocupa a ultima coluna: o valor do campo fica em 'meio'.
    (Mantida mesmo com o recorte de colunas 'busca_recorte': o recorte ainda nao foi conferido numa busca real.)"""
    if it and it.get('meio') and any('results found' in r['texto'].lower() for r in rows):
        return it['meio'][-1].strip('[] ')
    return it['valor'] if it else None


def _validar_limite(nome, valor):
    p = LIM.get(nome) or die(f'"{nome}" nao esta em data/limits.json')
    if norm(valor) != 'auto' and 'val' in p and valor not in p['val']:
        die(f'{nome}: permitido {p["val"]}')
    if 'min' in p and norm(valor) != 'auto' and not p['min'] <= int(valor) <= p['max']:
        die(f'{nome}={valor} fora de {p["min"]}..{p["max"]}')
    return p


def _conferir_fechado(base=None):
    """Depois de mudar um valor: sem popup aberto (faixa rosa nova) e sem aviso de faixa invalida."""
    img, rows, tipo, est = _ver4()
    if est == 'bios_modal_alerta':
        tecla('enter')
        die('a BIOS recusou o valor (aviso Invalid Input Range) e eu o dispensei com Enter', foto=TELAS + '/ultima.jpg')
    if base is not None and _faixa_nova(img, base):
        die('o popup de opcoes nao fechou; NAO mandei mais teclas', foto=TELAS + '/ultima.jpg')
    if est in ('bios_modal_f10', 'bios_modal_discard'):
        die(f'tela inesperada depois de mudar o valor: {est}', estado=est, foto=TELAS + '/ultima.jpg')
    return img, rows


def setar(nome, valor, indice=None):
    p = _validar_limite(nome, valor)
    img, rows, achados = buscar(nome)
    W = img.shape[1]
    if not achados:
        die('busca sem resultado com esse nome', itens=itens(rows, W), foto=TELAS + '/ultima.jpg')
    if len(achados) > 1 and indice is None:
        die('varios resultados com esse nome: repita com --indice N (0 = primeiro)', candidatos=achados)
    k = indice or 0
    it = focar(nome, k, W)
    antes = _val(it, ver()[1])
    if valor_bate(nome, antes, valor):
        log(setar=nome, valor=valor, ja_estava=True); return {'nome': nome, 'valor': valor, 'antes': antes, 'ja_estava': True}
    if 'val' in p or norm(valor) == 'auto' and 'min' not in p:
        escolher_lista(nome, valor, W)
    elif norm(valor) == 'auto':
        tecla(*(UI['numero']['auto'] or die('nao sei pôr Auto em campo numerico: faca pelo MCP uma vez e registre a sequencia '
                                              'em data/bios-ui.json numero.auto')))
    else:
        tecla(*[('texto:' + fmt(nome, valor)) if t == 'VALOR' else t for t in UI['numero']['teclas']])
    img, rows = _conferir_fechado()
    its = [i for i in itens(rows, W) if _resultado(i, nome)]
    depois = _val(its[k], rows) if len(its) > k else None
    log(setar=nome, valor=valor, antes=antes, depois=depois)
    if not valor_bate(nome, depois, valor):
        die('valor na tela nao confere depois da mudanca', nome=nome, pedido=valor, antes=antes, lido=depois,
            foto=TELAS + '/ultima.jpg')
    return {'nome': nome, 'valor': valor, 'antes': antes, 'lido': depois}


def _esc_popup(base):
    """Fecha o popup so se ele esta mesmo aberto (faixa rosa nova sobre a base)."""
    if _faixa_nova(shot(), base):
        tecla('esc')


def escolher_lista(nome, valor, W):
    base, rows0, _ = ver(False); antes = {norm(r['texto']) for r in rows0}
    tecla(*UI['lista']['abrir'])
    alvo_y = pitch = None
    for _ in range(UI['max_passos']):
        img, rows, _ = ver(False)                                    # popup: sem o recorte de colunas da busca
        ops = [r for r in rows if norm(r['texto']) not in antes and not r.get('ilegivel')]
        faixa = _faixa_nova(img, base)
        if alvo_y is None:                      # a posicao do alvo e lida uma vez: depois a faixa pode cobri-lo
            alvo = [r for r in ops if norm(r['texto']) == norm(valor)]
            if len(alvo) != 1 or not faixa:
                _esc_popup(base)
                die('nao li a lista de opcoes (popup)', opcoes=[r['texto'] for r in ops], faixa=faixa,
                    foto=TELAS + '/ultima.jpg')
            alvo_y = alvo[0]['yc']
            ys = sorted(r['yc'] for r in ops)
            difs = [b - a for a, b in zip(ys, ys[1:]) if b - a > 4]
            pitch = float(np.median(difs)) if difs else faixa[1] + 4
        if not faixa:
            _esc_popup(base); die('perdi a faixa rosa do popup', foto=TELAS + '/ultima.jpg')
        d = int(round((alvo_y - faixa[0]) / pitch))
        if d == 0:
            tecla(*UI['lista']['fechar'])
            return _conferir_fechado(base)                           # confirma que o popup fechou
        tecla(('down' if d > 0 else 'up') + '*%d' % min(abs(d), 3))
    _esc_popup(base); die('nao consegui escolher a opcao')


def proposta(label):
    p = f'{RUNS}/{label}/proposta.json'
    return json.load(open(p)) if os.path.exists(p) else die('sem proposta para esse label (./bin/am5 propose)')


# ---------------- F10: o diff do resumo e o criterio de sucesso ----------------
_TS_F10 = re.compile(r'^\s*\d{4}/\d{1,2}/\d{1,2}\b')
_LINHA_F10 = re.compile(r'^\s*(?P<n>[^\[\(\{|]+?)\s*[:;]\s*[\[\(\{|]?\s*(?P<de>[^\]\)\}|]*?)\s*[\]\)\}|]?\s*'
                        r'[-~—–=]{1,3}\s*>\s*[\[\(\{|]?\s*(?P<para>[^\]\)\}|]*?)\s*[\]\)\}|]?\s*$')


def parse_f10(linhas_):
    """Linhas do diff -> (entradas [{nome, de, para, bruto}], ilegiveis, ruido). Tolera o OCR trocar [ ] por ( ) e '->' por '~>'.
    Linha sem '->' mas que parece diff (tem ':', '>' ou colchete e >= 6 letras/digitos) e ilegivel; o resto e ruido."""
    ent, ileg, ruido = [], [], []
    for l in linhas_:
        if not l.strip() or _TS_F10.match(l):
            continue
        m = _LINHA_F10.match(l)
        if m and m.group('n').strip() and m.group('para').strip():
            ent.append({'nome': m.group('n').strip(), 'de': m.group('de').strip(), 'para': m.group('para').strip(),
                        'bruto': l.strip()})
        elif len(re.sub(r'[^A-Za-z0-9]', '', l)) >= 6 and re.search(r'[:>\[\]]', l):
            ileg.append(l.strip())
        else:
            ruido.append(l.strip())
    return ent, ileg, ruido


def _chave(l):
    return re.sub(r'[^a-z0-9]+', '', l.lower())


def juntar_paginas(paginas):
    """Junta as paginas lidas na rolagem sem repetir linhas (chave = so letras/digitos; quase iguais, >= 0.95, tambem
    contam como repetidas: o OCR le a mesma linha com colchete diferente). Devolve (linhas, novas_por_pagina)."""
    vistas, tudo, novas = [], [], []
    for pg in paginas:
        n = 0
        for l in pg:
            k = _chave(l)
            if not k or any(k == v or (abs(len(k) - len(v)) <= 3 and difflib.SequenceMatcher(None, k, v).ratio() >= 0.95)
                            for v in vistas):
                continue
            vistas.append(k); tudo.append(l); n += 1
        novas.append(n)
    return tudo, novas


def _score_nome(a, b):
    a, b = norm(a), norm(b)
    return 1.0 if a == b else difflib.SequenceMatcher(None, a, b).ratio()


def _nome_igual(f10, alvo):
    return _score_nome(f10, alvo) >= UI['nome_similaridade']


def comparar_f10(mudancas, entradas, ilegiveis=(), ja_estavam=(), permitir=None):
    """Pura. So o valor NOVO ('para') conta; o 'de' nunca entra na comparacao. Devolve dict com ok/faltam/extras/
    ilegiveis/proibidos e status (CONFERE|DIVERGE|PROIBIDO). Extras legiveis NAO sao explicados aqui (olhar a foto)."""
    al_tab = UI.get('aliases_f10', {})
    usados, ok, faltam, motivos = set(), [], [], {}
    for nome, valor in mudancas.items():
        al = al_tab.get(nome, {})
        nomes = al.get('nomes', [nome])
        cands = sorted(((max(_score_nome(e['nome'], n) for n in nomes), i, e) for i, e in enumerate(entradas)
                        if i not in usados), key=lambda t: -t[0])
        cands = [(i, e) for sc, i, e in cands if sc >= UI['nome_similaridade']]
        item = f'{nome} = {valor}'
        if not cands:
            if nome in ja_estavam:
                ok.append({'nome': nome, 'valor': valor, 'f10': None, 'ja_estava': True})
            else:
                faltam.append(item); motivos[item] = 'nao aparece no diff'
            continue
        alvos = al.get('valores', {}).get(valor, [valor])
        bons = [(i, e) for i, e in cands if any(valor_bate(nome, e['para'], a) for a in alvos)]
        i, e = bons[0] if bons else cands[0]
        usados.add(i)
        if bons:
            ok.append({'nome': nome, 'valor': valor, 'f10': e['bruto']})
        else:
            faltam.append(item); motivos[item] = f'o diff mostra "{e["bruto"]}" (valor novo diferente)'
        for cn, cpara in al.get('acompanha', {}).items():            # ex.: linha do modo 'Override Mode' do SoC
            for j, c in enumerate(entradas):
                if j not in usados and _nome_igual(c['nome'], cn) and norm(c['para']) == norm(cpara):
                    usados.add(j)
    extras = [e['bruto'] for j, e in enumerate(entradas) if j not in usados]
    pro = []
    perm = re.compile(permitir, re.I) if permitir else None
    for rx in UI['f10']['proibidos']:
        for e in entradas:
            if re.search(rx, e['nome'], re.I) and not (perm and perm.search(e['nome'])):
                pro.append(e['bruto'])
        for l in ilegiveis:
            if re.search(rx, l, re.I) and not (perm and perm.search(l)):
                pro.append(l)
    pro = list(dict.fromkeys(pro))
    status = 'PROIBIDO' if pro else 'DIVERGE' if faltam or ilegiveis else 'CONFERE'
    return {'status': status, 'ok': ok, 'faltam': faltam, 'motivos': motivos, 'extras': extras,
            'ilegiveis': list(ilegiveis), 'proibidos': pro}


def ler_f10(label):
    """Com o F10 aberto: foto + OCR so da caixa do diff, rolando com down*4 ate a lista parar de mudar.
    Devolve (linhas_unicas, fotos, n_paginas, completo). Salva runs/<label>/f10-p1.jpg, f10-p2.jpg... (e f10.jpg = p1)."""
    f = UI['f10']
    os.makedirs(f'{RUNS}/{label}', exist_ok=True)
    paginas, fotos, completo = [], [], False
    for n in range(1, f['max_paginas'] + 1):
        img = shot()
        pg = ocr_texto(recorte(img, f['area_lista']), f['psm'], f['escala'])
        if not pg:                                                   # quadro vazio/barras de cor: tenta de novo uma vez
            time.sleep(1.5); img = shot(); pg = ocr_texto(recorte(img, f['area_lista']), f['psm'], f['escala'])
        arq = f'{RUNS}/{label}/f10-p{n}.jpg'; cv2.imwrite(arq, img); fotos.append(f'runs/{label}/f10-p{n}.jpg')
        if n == 1:
            cv2.imwrite(f'{RUNS}/{label}/f10.jpg', img)
        paginas.append(pg)
        tudo, novas = juntar_paginas(paginas)
        if n > 1 and novas[-1] == 0:
            completo = True; break                                   # a rolagem nao trouxe nada novo: fim da lista
        tecla(*f['rolar'])
    return tudo, fotos, len(paginas), completo


def revisar(label, ja_estavam=(), permitir=None):
    """Abre o F10 (so se ainda nao estiver aberto), le o diff inteiro e compara com a proposta. NAO confirma, deixa o
    dialogo aberto. Devolve dict (status CONFERE|DIVERGE|PROIBIDO)."""
    pr = proposta(label)
    img, rows, tipo, est = _ver4()
    if est in ('bios_menu', 'bios_busca'):
        tecla(*UI['f10']['abrir']); img, rows, tipo, est = _ver4()
    if est != 'bios_modal_f10':                                      # f10 ja aberto: nao reaperta (fecharia/confirmaria)
        die('o dialogo do F10 nao abriu', tela=tipo, estado=est, linhas=[r['texto'] for r in rows][:20],
            foto=TELAS + '/ultima.jpg')
    ls, fotos, n, completo = ler_f10(label)
    ent, ileg, ruido = parse_f10(ls)
    r = comparar_f10(pr['mudancas'], ent, ileg, set(ja_estavam), permitir)
    if not completo and r['status'] == 'CONFERE':
        r['status'] = 'DIVERGE'
    log(revisar=label, status=r['status'], faltam=r['faltam'], extras=r['extras'], proibidos=r['proibidos'], paginas=n)
    nao = ' '.join(UI['f10']['nao'])
    r.update(linhas_do_dialogo=ls, foto=f'runs/{label}/f10.jpg', fotos=fotos, paginas=n, completo=completo, ruido=ruido,
             proximo=('Olhe as fotos f10-p*.jpg: confirme pelo MCP so se os EXTRAS fizerem sentido (efeitos de preset/EXPO) e '
                      'nada ficou ilegivel. O dialogo continua aberto.') if r['status'] == 'CONFERE' else
                     (f'NAO confirme. Dialogo aberto (estado bios_modal_f10): feche com {nao} (so neste estado), corrija o que '
                      'falta/proibido e rode de novo.') + ('' if completo else ' Rolagem incompleta (limite de paginas).'))
    return r


def memtest(minimo, label, timeout):
    t0, ultimo, parado, leituras = time.time(), None, 0, []
    while True:
        img, rows, tipo = ver(); txt = '\n'.join(r['texto'] for r in rows)
        if tipo != 'memtest':
            if time.time() - t0 > 180:
                die('a tela nao e o Memtest', 3, tela=tipo, linhas=[r['texto'] for r in rows][:20])
        else:
            num = lambda rx: (lambda m: int(re.sub(r'[Oo]', '0', m.group(1))) if m else None)(re.search(rx, txt, re.I))
            err = num(r'Errors?\s*[:|]?\s*([\dOo]+)')
            m = re.search(r'Time\s*[:|]?\s*(\d+):(\d\d):(\d\d)', txt, re.I)
            seg = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) if m else None
            leituras.append({'s': int(time.time() - t0), 'erros': err, 'tempo': seg, 'passo': num(r'Pass\s*[:|]?\s*([\dOo]+)')})
            if (err or 0) > 0 or re.search(UI['memtest_falha'], txt, re.I):
                if label:
                    os.makedirs(f'{RUNS}/{label}', exist_ok=True); cv2.imwrite(f'{RUNS}/{label}/memtest-falha.jpg', img)
                die('FALHOU', 5, erros=err, leituras=leituras[-5:], linhas=[r['texto'] for r in rows][:30])
            parado = parado + 1 if seg is not None and ultimo is not None and seg <= ultimo else 0
            ultimo = seg if seg is not None else ultimo
            if parado >= 4:
                die('TRAVOU: o relogio do Memtest parou', 5, leituras=leituras[-5:])
            if seg is not None and seg >= minimo * 60:
                if label:
                    os.makedirs(f'{RUNS}/{label}', exist_ok=True); cv2.imwrite(f'{RUNS}/{label}/memtest.jpg', img)
                log(memtest=label, status='PASSOU', segundos=seg)
                return out(status='PASSOU', segundos=seg, erros=err, leituras=leituras[-3:])
            if seg is None and len(leituras) >= 6 and all(l['tempo'] is None for l in leituras[-6:]):
                die('nao consigo ler o relogio/erros do Memtest: olhe a foto e ajuste o OCR', 3, foto=TELAS + '/ultima.jpg',
                    linhas=[r['texto'] for r in rows][:30])
        if time.time() - t0 > timeout:
            die('tempo esgotado no Memtest', 3, leituras=leituras[-5:])
        time.sleep(UI['memtest_intervalo_s'])


def esperar(alvos, timeout, insistir_del):
    t0, traj = time.time(), []
    while True:
        img, rows, tipo = ver(); txt = '\n'.join(r['texto'] for r in rows)
        if not traj or traj[-1][1] != tipo:
            traj.append((int(time.time() - t0), tipo))
        if tipo in alvos or any(a.startswith('texto:') and re.search(a[6:], txt, re.I) for a in alvos):
            return out(tela=tipo, segundos=int(time.time() - t0), trajeto=traj, linhas=[r['texto'] for r in rows][:25])
        if time.time() - t0 > timeout:
            die('tempo esgotado', 3, tela=tipo, trajeto=traj, linhas=[r['texto'] for r in rows][:25], foto=TELAS + '/ultima.jpg')
        if insistir_del and tipo in ('post', 'preta'):
            tecla('delete*3')
        time.sleep(UI['esperar_intervalo_s'])


# ---------------- modo mapa de teclas (aplicar --mapa) ----------------
# Contagens de 'down' medidas a partir de Auto (data/bios-ui.json -> mapa.<versao da BIOS>). Rota ausente ou marcada
# nao calibrada: o modo recusa ANTES de mandar qualquer tecla. Antes de cada Enter/digitacao a linha com foco e lida
# (faixa rosa + OCR do canal verde) e tem de ser a esperada; assim um 'down' perdido nao abre 'Memory Try It !'.
def mapa_da_bios():
    m = (UI.get('mapa') or {}).get(UI.get('bios_versao'))
    return m or die(f'sem mapa para a BIOS {UI.get("bios_versao")} em data/bios-ui.json')


def plano_mapa(mudancas, mapa):
    """Pura. Devolve (passos, sem_rota). passos: ordenados como na pagina (nao como na proposta); submenu por ultimo."""
    passos, sem = [], []
    for nome, valor in mudancas.items():
        it = mapa['itens'].get(nome)
        if not it or it.get('nao_calibrado') is True:
            sem.append(f'{nome}: sem rota calibrada'); continue
        if it['tipo'] == 'lista':
            d = it['downs'].get(valor)
            if d is None:
                sem.append(f'{nome}={valor}: contagem de down NAO calibrada'); continue
            passos.append({'nome': nome, 'valor': valor, 'tipo': 'lista', 'linha': it['linha'], 'de': it['de'], 'downs': d,
                           'tela': it.get('valor_tela', {}).get(valor, [valor])})
        elif it['tipo'] == 'numero':
            passos.append({'nome': nome, 'valor': valor, 'tipo': 'numero', 'linha': it['linha'],
                           'submenu': it.get('submenu')})
        elif it['tipo'] == 'composto':
            d = it['modo']['downs']
            if norm(valor) == 'auto' or d is None:
                sem.append(f'{nome}={valor}: rota so calibrada para o modo Override'); continue
            passos.append({'nome': nome, 'valor': valor, 'tipo': 'composto', 'linha': it['linha'], 'de': it['de'],
                           'modo': it['modo']['nome'], 'downs': d, 'filho': it['filho']})
        else:
            sem.append(f'{nome}: tipo {it["tipo"]} desconhecido')
    ordem = {n: i for i, n in enumerate(mapa['ordem_aplicacao'])}
    passos.sort(key=lambda p: ordem.get(p['nome'], 999))
    return passos, sem


def linha_sel(img):
    """(nome, valor) da linha com a faixa rosa; (None, None) se nao ha faixa ou o OCR nao le. NAO CALIBRADO."""
    b = sel_banda(img)
    if not b:
        return None, None
    x, y, w, h = b
    g = img[max(0, y - 3):y + h + 3, x:x + w, 1]                    # canal verde: texto branco sobre rosa fica claro
    rs = [r for r in linhas(cv2.merge([g, g, g])) if r['cols']]
    if not rs:
        return None, None
    c = rs[0]['cols']
    return c[0]['t'], (c[-1]['t'].strip('[] ') if len(c) > 1 else None)


def _visivel(l, est):
    return 'se' not in l or norm(est.get(l['se'], '')) == norm(l['quando'])


def ancorar(linha, ordem, est, max_iter=10):
    """Leva o foco ate a linha `linha` (so up/down) e so devolve quando o nome lido na faixa rosa confere.
    Devolve o valor lido na linha. `ordem` = linhas da pagina de cima para baixo; `est` = valores ja conhecidos."""
    for _ in range(max_iter):
        img = shot()
        nome, val = linha_sel(img)
        if nome is None:
            die('nao li o nome da linha com foco (mapa: NAO calibrado); nao mandei Enter', foto=TELAS + '/ultima.jpg')
        vis = [l['nome'] for l in ordem if _visivel(l, est)]
        pos = [i for i, n in enumerate(vis) if mesmo_nome(n, nome)]
        if pos:
            est[next(n for n in vis if mesmo_nome(n, nome))] = val or ''
        if mesmo_nome(nome, linha):
            return val
        if not pos or not any(mesmo_nome(n, linha) for n in vis):
            die('linha com foco fora do mapa; nao mandei Enter', lida=nome, quero=linha, foto=TELAS + '/ultima.jpg')
        d = next(i for i, n in enumerate(vis) if mesmo_nome(n, linha)) - pos[0]
        tecla(('down' if d > 0 else 'up') + '*%d' % min(abs(d), 5))
    die('nao consegui ancorar na linha', quero=linha, foto=TELAS + '/ultima.jpg')


def entrar_pagina(mapa):
    img, rows = garantir_menu()
    E = mapa['entrar']
    if re.search(E['marca_pagina'], ' '.join(r['texto'] for r in rows), re.I):
        return 'ja_na_pagina'
    nome, _ = linha_sel(img)
    if not nome or not re.search(E['foco_inicial'], nome, re.I):
        die('nao estou na pagina Overclocking nem com o foco inicial do menu esquerdo; va a mao e repita', lida=nome,
            foto=TELAS + '/ultima.jpg')
    tecla(*E['mover'])
    nome, _ = linha_sel(shot())
    if not nome or not re.search(E['destino'], nome, re.I):
        die('o menu esquerdo nao parou em Overclocking; nao mandei Enter', lida=nome, foto=TELAS + '/ultima.jpg')
    tecla('enter')
    img, rows, _, _ = _ver4()
    if not re.search(E['marca_pagina'], ' '.join(r['texto'] for r in rows), re.I):
        die('a pagina Overclocking nao abriu', foto=TELAS + '/ultima.jpg')
    return 'entrou'


def _lista_mapa(p, est, ordem):
    val = ancorar(p['linha'], ordem, est)
    if val and any(norm(val) == norm(t) for t in p['tela']):
        return 'ja_estava'
    if not val or norm(val) != norm(p['de']):
        die(f'{p["nome"]}: a contagem de down so foi medida a partir de "{p["de"]}"; a tela mostra "{val}"',
            foto=TELAS + '/ultima.jpg')
    base = shot()
    tecla('enter')
    if not _faixa_nova(shot(), base):
        die(f'{p["nome"]}: o popup nao abriu (Enter fez outra coisa?)', foto=TELAS + '/ultima.jpg')
    tecla('down*%d' % p['downs'])
    tecla('enter')
    _conferir_fechado()
    nome, depois = linha_sel(shot())
    est[p['linha']] = depois or ''
    if depois and not any(norm(depois) == norm(t) for t in p['tela']):
        die(f'{p["nome"]}: depois da mudanca a tela mostra "{depois}"', pedido=p['valor'], foto=TELAS + '/ultima.jpg')
    return 'ok' if depois else 'nao_lido'


def _numero_mapa(nome_lim, linha, valor, est, ordem):
    val = ancorar(linha, ordem, est)
    if val and valor_bate(nome_lim, val, valor):
        return 'ja_estava'
    tecla('texto:' + fmt(nome_lim, valor)); tecla('enter')
    _conferir_fechado()
    _, depois = linha_sel(shot())
    if depois and not valor_bate(nome_lim, depois, valor):
        die(f'{nome_lim}: depois da mudanca a tela mostra "{depois}"', pedido=valor, foto=TELAS + '/ultima.jpg')
    return 'ok' if depois else 'nao_lido'


def aplicar_mapa(label):
    pr = proposta(label); mapa = mapa_da_bios()
    for n, v in pr['mudancas'].items():
        _validar_limite(n, v)
    passos, sem = plano_mapa(pr['mudancas'], mapa)
    if sem:
        die('modo mapa: faltam rotas calibradas; NADA foi enviado ao KVM (use aplicar sem --mapa para esses itens)',
            sem_rota=sem)
    ordem, est, ja, feitos, sub = mapa['linhas'], {}, set(), [], False
    entrada = entrar_pagina(mapa)
    for p in passos:
        if p['tipo'] == 'numero' and p.get('submenu') and not sub:
            S = mapa['submenus'][p['submenu']]
            ancorar(S['linha'], ordem, est)
            tecla('enter'); tecla('down*%d' % S['downs_ate_primeiro'])
            nome, _ = linha_sel(shot())
            if not nome or not mesmo_nome(nome, S['linhas'][0]['nome']):
                die('submenu: o foco nao esta na 1a linha esperada; nao digitei nada', lida=nome, esperada=S['linhas'][0]['nome'],
                    foto=TELAS + '/ultima.jpg')
            ordem, sub = S['linhas'], True                           # ficamos no submenu: o F10 abre dali (nunca Esc cego)
        if p['tipo'] == 'lista':
            r = _lista_mapa(p, est, ordem)
        elif p['tipo'] == 'numero':
            r = _numero_mapa(p['nome'], p['linha'], p['valor'], est, ordem)
        else:                                                        # composto: modo (lista) + campo numerico filho
            r = _lista_mapa({**p, 'tela': [p['modo']], 'valor': p['modo']}, est, ordem)
            est[p['linha']] = p['modo']
            r2 = _numero_mapa(p['nome'], p['filho'], p['valor'], est, ordem)
            r = 'ja_estava' if r == r2 == 'ja_estava' else (r2 if r2 != 'ja_estava' else r)
        if r == 'ja_estava':
            ja.add(p['nome'])
        feitos.append({'nome': p['nome'], 'valor': p['valor'], 'resultado': r})
        log(mapa=p['nome'], valor=p['valor'], resultado=r)
    return feitos, ja, entrada


# ---------------- perfil OC (F9 salvar / F8 carregar): roteiro guiado, NAO CALIBRADO ----------------
def perfil(modo, nome, passo, confirmo):
    """Nenhuma tela de F9/F8 desta BIOS foi vista ainda: cada passo manda UMA tecla, devolve foto e para.
    Escolha de slot/pendrive/nome e navegacao na lista ficam com o operador (tecla/digitar + foto)."""
    P = UI['perfil_oc']
    if not re.fullmatch(r'[A-Za-z0-9]{1,8}', nome):
        die('nome de perfil: 1 a 8 letras/digitos ASCII (limite do FAT32/MSI NAO verificado; conservador)')
    foto = TELAS + f'/perfil-{modo}-{passo}.jpg'

    def parar(**k):
        img, rows, tipo, est = _ver4(); cv2.imwrite(foto, img)
        out(passo=passo, nao_calibrado=True, estado=est, linhas=[r['texto'] for r in rows if r['texto']][:25], foto=foto, **k)
    if passo == 'abrir':
        garantir_menu()                                              # F8/F9 so funcionam fora da busca
        tecla(P[modo]['tecla'])
        return parar(proximo=P[modo]['depois_de_abrir'])
    if not confirmo:
        die('olhe a foto do passo anterior e repita com --confirmo (este passo nao foi calibrado)')
    est = _ver4()[3]
    if est == 'bios_modal_discard':
        die('Discard Changes and Exit aberto: nada enviado (foco inicial e Ok = descartar)', foto=TELAS + '/ultima.jpg')
    if passo == 'nome':
        if modo != 'salvar':
            die('passo nome so existe em perfil-salvar')
        tecla('texto:' + nome)
        return parar(proximo='Confira o nome na foto; depois use --passo confirmar --confirmo.')
    if passo == 'confirmar':
        tecla('enter')
        return parar(proximo=P[modo]['depois_de_confirmar'])
    die('passo desconhecido (abrir|nome|confirmar)')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='c', required=True)
    s.add_parser('tela'); s.add_parser('ler')
    x = s.add_parser('tecla'); x.add_argument('k', nargs='+'); x.add_argument('--forcar', action='store_true')
    s.add_parser('digitar').add_argument('texto')
    x = s.add_parser('esperar'); x.add_argument('alvo', nargs='+'); x.add_argument('--timeout', type=int, default=900)
    x.add_argument('--del', dest='dele', action='store_true')
    x = s.add_parser('memtest'); x.add_argument('--min', type=int, default=15); x.add_argument('--label')
    x.add_argument('--timeout', type=int, default=3600)
    s.add_parser('buscar').add_argument('nome')
    x = s.add_parser('setar'); x.add_argument('nome'); x.add_argument('valor'); x.add_argument('--indice', type=int)
    x = s.add_parser('aplicar'); x.add_argument('label'); x.add_argument('--mapa', action='store_true')
    x = s.add_parser('revisar'); x.add_argument('label'); x.add_argument('--permitir', help='regex de nomes liberados do PROIBIDO (so plano 0a)')
    for c in ('perfil-salvar', 'perfil-carregar'):
        x = s.add_parser(c); x.add_argument('nome'); x.add_argument('--passo', default='abrir', choices=['abrir', 'nome', 'confirmar'])
        x.add_argument('--confirmo', action='store_true', help='ja olhei a foto do passo anterior')
    s.add_parser('foto').add_argument('arq', nargs='?')
    a = p.parse_args()
    if a.c == 'tela':
        img, rows, tipo = ver(); out(tela=tipo, estado=estado_bios(img, rows), linhas=[r['texto'] for r in rows if r['texto']],
                                     foto=TELAS + '/ultima.jpg')
    elif a.c == 'ler':
        img, rows, tipo = ver(); out(tela=tipo, itens=itens(rows, img.shape[1]))
    elif a.c == 'tecla':
        base_k = [re.sub(r'\*\d+$', '', k).lower() for k in a.k]
        if not a.forcar and ('esc' in base_k or 'enter' in base_k):
            _, _, tipo_tela, est = _ver4()
            if 'esc' in base_k and est not in UI['esc_seguro'] and tipo_tela != 'memtest':   # no Memtest, Esc = sair e reiniciar
                die(f'esc recusado no estado {est} (so em {UI["esc_seguro"]}); popup nao e detectavel aqui: olhe a foto e use --forcar',
                    estado=est, foto=TELAS + '/ultima.jpg')
            movs = [k for k in base_k if k in ('left', 'right')]
            if est == 'bios_modal_discard' and 'enter' in base_k and not (movs and base_k.index(movs[0]) < base_k.index('enter')):
                die('enter recusado no Discard Changes and Exit: o foco inicial e Ok (descarta tudo). Mande "left", confirme '
                    'Cancel na foto e so entao enter', estado=est, foto=TELAS + '/ultima.jpg')
        tecla(*a.k); img, rows, tipo = ver(); out(tela=tipo, linhas=[r['texto'] for r in rows][:25])
    elif a.c == 'digitar':
        tecla('texto:' + a.texto); out()
    elif a.c == 'esperar':
        esperar(a.alvo, a.timeout, a.dele)
    elif a.c == 'memtest':
        memtest(a.min, a.label, a.timeout)
    elif a.c == 'buscar':
        img, rows, achados = buscar(a.nome); out(resultados=achados, itens=itens(rows, img.shape[1]))
    elif a.c == 'setar':
        out(**setar(a.nome, a.valor, a.indice))
    elif a.c == 'aplicar':
        feitos, ja = [], set()
        if a.mapa:
            feitos, ja, entrada = aplicar_mapa(a.label)
        else:
            for n, v in proposta(a.label)['mudancas'].items():
                r = setar(n, v); feitos.append(r)
                if r.get('ja_estava'):
                    ja.add(n)
        rev = revisar(a.label, ja)                                   # F10 e o criterio de sucesso; sem confirmar Yes
        if rev['status'] != 'CONFERE':
            die(f'F10 {rev["status"]}: a proposta nao foi comprovada', 4 if rev['status'] == 'DIVERGE' else 7,
                aplicadas=feitos, **rev)
        out(aplicadas=feitos, **rev)
    elif a.c == 'revisar':
        rev = revisar(a.label, (), a.permitir)
        if rev['status'] != 'CONFERE':
            die(f'F10 {rev["status"]}', 4 if rev['status'] == 'DIVERGE' else 7, **rev)
        out(**rev)
    elif a.c in ('perfil-salvar', 'perfil-carregar'):
        perfil(a.c.split('-')[1], a.nome, a.passo, a.confirmo)
    elif a.c == 'foto':
        img = shot(); f = a.arq or TELAS + '/foto-%s.jpg' % time.strftime('%H%M%S'); cv2.imwrite(f, img); out(foto=f)


if __name__ == '__main__':
    main()
