#!/usr/bin/env python3
"""Teste OFFLINE de tools/bios.py: nao usa KVM, nao toca no host. Funcoes puras com dados sinteticos e imagens ja
salvas em runs/. Rode: python3 -I tools/test_bios_offline.py   (rc 0 = tudo certo)."""
import importlib.util, json, os, shutil, sys

AQUI = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(AQUI)
spec = importlib.util.spec_from_file_location('bios', AQUI + '/bios.py')
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

falhas, n = [], [0]


def ok(cond, msg):
    n[0] += 1
    if not cond:
        falhas.append(msg); print('FALHOU:', msg)


def cmp(mud, linhas_, **k):
    ent, ileg, _ = B.parse_f10(linhas_)
    return B.comparar_f10(mud, ent, ileg, **k)


# ---- parser [de]->[para] (inclui variantes de OCR vistas em runs/*/f10.jpg)
ent, ileg, ruido = B.parse_f10(['2026/12/11 3:59:36', 'UCLK DIV1 MODE: [Auto]~>[UCLK=MEMCLK]', 'tREFI: [Auto)->[32767 T]',
                                ' Override CPU NB/SoC Voltage: [Auto]->[1.2000 V)', 'Sand', '>»', 'Foo: bar baz sem seta'])
ok([e['nome'] for e in ent] == ['UCLK DIV1 MODE', 'tREFI', 'Override CPU NB/SoC Voltage'], f'parse nomes {ent}')
ok([e['para'] for e in ent] == ['UCLK=MEMCLK', '32767 T', '1.2000 V'], f'parse para {ent}')
ok(ileg == ['Foo: bar baz sem seta'] and 'Sand' in ruido, f'ilegiveis/ruido {ileg} {ruido}')

# ---- bug antigo: o valor pedido era procurado na linha inteira (de + para)
r = cmp({'CPU NB/SoC Voltage': '1200'}, ['Override CPU NB/SoC Voltage: [Auto]->[1.2500 V]'])
ok(r['faltam'] == ['CPU NB/SoC Voltage = 1200'], f'1250 nao pode casar 1200: {r}')
r = cmp({'CPU NB/SoC Voltage': '1250'}, ['CPU NB/SoC Voltage: [Auto]->[Override Mode]',
                                         'Override CPU NB/SoC Voltage: [Auto]->[1.2500 V]'])
ok(r['status'] == 'CONFERE' and not r['extras'], f'alias SoC + linha de modo: {r}')
r = cmp({'CPU NB/SoC Voltage': '1250'}, ['Override CPU NB/SoC Voltage: [1.2000 V]->[1.2500 V]'])
ok(r['status'] == 'CONFERE', f'1250 vs [1.2000 V]->[1.2500 V]: {r}')
r = cmp({'IOMMU': 'Disabled'} if 'Disabled' in B.LIM['IOMMU'].get('val', []) else {'Latency Killer': 'Disabled'},
        ['Latency Killer: [Disabled]->[Enabled]'])
ok(r['status'] == 'DIVERGE', f'[Disabled]->[Enabled] nao casa Disabled: {r}')
r = cmp({'AMD EXPO': 'Profile 1'}, ['EXPO: [Disabled]->[Enabled]'])
ok(r['status'] == 'CONFERE', f'alias EXPO: {r}')
r = cmp({'tREFI': '32767', 'tRFC1': '1270'}, ['tREFI: [Auto]->[32767 T]', 'tRFC1: [Auto]->[1270 T]'])
ok(r['status'] == 'CONFERE', f'unidade T: {r}')
r = cmp({'tREFI': '32767'}, ['tREFI: [Auto]->[Auto]'])
ok(r['status'] == 'DIVERGE', f'para=Auto nao confere: {r}')
r = cmp({'IOMMU': 'Enabled'}, [])
ok(r['faltam'] == ['IOMMU = Enabled'], f'ausente = falta: {r}')
r = cmp({'IOMMU': 'Enabled'}, [], ja_estavam={'IOMMU'})
ok(r['status'] == 'CONFERE', f'ja_estava: {r}')
r = cmp({'IOMMU': 'Enabled'}, ['IOMMU: [Compatible Mode]->[Enabled]', 'Secure Boot: [Disabled]->[Enabled]'])
ok(r['status'] == 'PROIBIDO' and r['proibidos'], f'Secure Boot: {r}')
r = cmp({'IOMMU': 'Enabled'}, ['IOMMU: [Compatible Mode]->[Enabled]', 'Secure Boot: [Enabled]->[Disabled]'], permitir=r'Secure\s*Boot')
ok(r['status'] == 'CONFERE', f'--permitir: {r}')
r = cmp({'IOMMU': 'Enabled'}, ['IOMMU: [Compatible Mode]->[Enabled]', 'Boot Option #1: [x]->[y]'])
ok(r['status'] == 'PROIBIDO', f'Boot: {r}')
r = cmp({'IOMMU': 'Enabled'}, ['IOMMU: [Compatible Mode]->[Enabled]', 'Algo Esquisito: [Auto'])
ok(r['status'] == 'DIVERGE' and r['ilegiveis'], f'ilegivel: {r}')
r = cmp({'IOMMU': 'Enabled'}, ['IOMMU: [Compatible Mode]->[Enabled]', 'tWR: [Auto]->[60 T]'])
ok(r['status'] == 'CONFERE' and r['extras'] == ['tWR: [Auto]->[60 T]'], f'extra legivel nao e erro: {r}')

# ---- paginas da rolagem: sobreposicao + OCR com colchete diferente + fim quando nada novo
p1 = ['2026/12/11 3:59:36', 'tWR: [Auto]->[60 T]', 'tREFI: [Auto]->[32767 T]', 'tRTP: [Auto]->[12 T]']
p2 = ['tREFI: [Auto)->[32767 T]', 'tRTP: [Auto]->[12 T]', 'tRRDL: [Auto]->[10 T]']
p3 = ['tRRDL: [Auto]->[10 T)']
tudo, novas = B.juntar_paginas([p1, p2, p3])
ok(novas == [4, 1, 0] and len(tudo) == 5, f'dedup {novas} {tudo}')

# ---- teclas: movimento e confirmacao em chamadas separadas
ok(B.grupos_teclas(['down*5', 'enter']) == [['down*5'], ['enter']], 'grupos down/enter')
ok(B.grupos_teclas(['texto:abc', 'enter', 'down', 'down*2', 'esc']) == [['texto:abc'], ['enter'], ['down', 'down*2'], ['esc']], 'grupos texto')
ok(B.grupos_teclas(['ctrl+f', 'backspace*40']) == [['ctrl+f'], ['backspace*40']], 'grupos ctrl+f')

# ---- mapa: rota ausente = recusa; so rotas calibradas passam; ordem da pagina
mapa = B.mapa_da_bios()
reb = json.load(open(ROOT + '/runs/s7-rebase/proposta.json'))['mudancas'] if os.path.exists(ROOT + '/runs/s7-rebase/proposta.json') else {'IOMMU': 'Enabled', 'FCLK Frequency': '2133'}
passos, sem = B.plano_mapa(reb, mapa)
ok(any('IOMMU' in s for s in sem), f'plataforma sem rota: {sem}')
passos, sem = B.plano_mapa({'FCLK Frequency': '2200', 'DRAM Speed': '6000'}, mapa)
ok(len(sem) == 2 and not passos, f'2200 e 6000 nao calibrados: {sem}')
passos, sem = B.plano_mapa({'tREFI': '32767', 'DRAM Speed': '6200', 'AMD EXPO': 'Profile 1', 'CPU NB/SoC Voltage': '1250',
                            'Memory Timing Preset': 'Balance'}, mapa)
ok(not sem and [p['nome'] for p in passos] == ['AMD EXPO', 'DRAM Speed', 'Memory Timing Preset', 'CPU NB/SoC Voltage', 'tREFI'],
   f'ordem do plano {sem} {[p["nome"] for p in passos]}')
ok({p['nome']: p.get('downs') for p in passos}['DRAM Speed'] == 18, 'DRAM Speed 6200 = down*18')

# ---- faixa rosa por cor (sintetico: BGR rosa da selecao)
im = B.np.zeros((1080, 1920, 3), B.np.uint8); im[400:440, 100:1300] = (110, 0, 230)
ok(B.sel_banda(im) == (100, 400, 1200, 40), f'sel_banda sintetica: {B.sel_banda(im)}')
im[:] = 0; im[400:440, 100:300] = (110, 0, 230)
ok(B.sel_banda(im) is None, 'botao estreito nao e linha selecionada')

# ---- imagens salvas (precisam de tesseract; sem ele, pula)
if shutil.which('tesseract'):
    img = B.cv2.imread(ROOT + '/runs/s1-timings/f10.jpg')
    if img is not None:
        rows = B.linhas(img)
        ok(B.estado_bios(img, rows) == 'bios_modal_f10', f'estado F10 sobre a busca: {B.estado_bios(img, rows)}')
        ok(B.classificar(img, rows) == 'bios', f'classificar F10: {B.classificar(img, rows)}')
        ok(B.sel_banda(img) is None, f'F10 modal sem faixa de item: {B.sel_banda(img)}')
        ok('yes' in B.norm(B._botao_rosa(img) or ''), f'botao rosa: {B._botao_rosa(img)}')
        ls = B.ocr_texto(B.recorte(img, B.UI['f10']['area_lista']), B.UI['f10']['psm'], B.UI['f10']['escala'])
        ent, ileg, _ = B.parse_f10(ls)
        ok(len(ent) >= 10 and not ileg, f'diff do F10 real: {len(ent)} entradas, ilegiveis {ileg}')
        pr = json.load(open(ROOT + '/runs/s1-timings/proposta.json'))['mudancas']
        r = B.comparar_f10(pr, ent, ileg)
        ok(r['status'] == 'CONFERE' and any('tWR' in e for e in r['extras']), f'proposta s1-timings no F10 real: {r}')
        # a mesma tela, tratada como se o F10 nao estivesse aberto, nao e modal
        ok(B.estado_bios(img, [{'texto': 'Search'}, {'texto': '1 results found.'}]) == 'bios_busca', 'estado busca (sintetico)')
        ok(B.estado_bios(img, [{'texto': "You haven't searched"}, {'texto': 'Search'}]) == 'bios_busca', 'estado busca vazia')
        ok(B.estado_bios(img, [{'texto': 'Discard Changes and Exit'}, {'texto': 'Search'}]) == 'bios_modal_discard', 'estado discard')
    img = B.cv2.imread(ROOT + '/runs/s0-expo/f10.jpg')
    if img is not None:
        ls = B.ocr_texto(B.recorte(img, B.UI['f10']['area_lista']), B.UI['f10']['psm'], B.UI['f10']['escala'])
        ent, ileg, _ = B.parse_f10(ls)
        r = B.comparar_f10({'AMD EXPO': 'Profile 1', 'CPU NB/SoC Voltage': '1200'}, ent, ileg)
        ok(r['status'] == 'CONFERE' and not r['extras'], f's0-expo F10 real: {r}')
    img = B.cv2.imread(ROOT + '/runs/_atual/telas/ultima.jpg')
    if img is not None:
        rows = B.linhas(img)
        ok(B.estado_bios(img, rows) == 'desconhecida', f'console PVE nao e BIOS: {B.estado_bios(img, rows)}')
else:
    print('tesseract ausente: testes de imagem pulados')

print(f'{n[0]} verificacoes, {len(falhas)} falhas')
sys.exit(1 if falhas else 0)
