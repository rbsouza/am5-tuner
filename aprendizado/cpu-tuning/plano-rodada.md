# Próxima rodada (consenso Codex + Opus + agy, 14/12)
Criterio: rc=0 em tudo, zero erro de calculo/hardware; ganho < 0,5% em 32T = empate.
0. e2a (-5/-5): conferir W sustentado. ~162 W = resultado vale. Subiu para 200 W = Advanced soltou o limite;
   repetir com PBO Limits=Manual, PPT 162, TDC 120, EDC 180 antes de concluir qualquer coisa sobre CO.
1. cpu_nucleos.py (1 thread por nucleo, ~16 min).
2. CO um CCD por vez, passos de 5: 10/5 -> 10/10 -> 15/10 -> 15/15 ...; falhou = volta 5 no CCD alterado.
3. Eficiencia: CO aprovado com Config TDP 105W e depois 65W.
4. Velocidade: PBO Limits Manual ate PPT 200 (teto do limits.json); Thermal ate ~90 (bench aborta em 95,5);
   depois Boost Override +50..+200, repetindo o teste por nucleo a cada passo.
   Config TDP=Auto nao esta liberado.
5. Finalistas: validacao longa dos dois perfis, RAM, Memtest, salvar (slot 6 e pendrive).

Do agy (detalhe em plano-rodada-agy.md): carga leve no teste por nucleo e busca de erros mais ampla (feitos).
Divergencia: agy salta -5 -> -15 nos dois CCDs; mantido o passo de 5, um CCD por vez (Codex + Opus),
porque o rpool nao tem espelho. Pendente: y-cruncher por nucleo na validacao longa.

## Revisao (humano, 14/12): o SSD do PVE nao esta em uso durante os testes no live
Conferido: nvme0n1 sem montagem, live sem zfs. Vale o salto do agy: -5 -> -15 nos dois CCDs, depois passos
de 5, separando CCDs na falha. Antes de voltar ao PVE: recuo de 5 e validacao longa.
Cuidado: se o pendrive nao bootar, o PVE pode subir com ajuste nao validado.

## Triagem rapida (~5 min, `medir_cpu.sh <label> bench rapido`), ordem do humano 15/12
Cada mudanca: so o teste rapido; longo (45 min) apenas nas promissoras.
| rodada | yc-32t s | int64-32t | int64-1t ccd0/1 | W | 16 nucleos |
|---|---|---|---|---|---|
| e1b (teste completo) | 36,90 | 82377 | 4984/5123 | 162 | - |
| e2a CO -5 (completo) | 36,98 | 81151 | 4957/5095 | 162 | ok (ensaio) |
| e2b CO -15 (rapido) | 36,78 | 83355 | 4965/5112 | 162 | ok |
| e2c Advanced sem CO (rapido) | 37,02 | 79928 | 4888/5046 | 162 | ok |
Causa isolada: Advanced custa ate 3% vs Set Thermal Point 85; CO -15 recupera (+4,3% int64-32t, +130/+200 MHz por nucleo).
| e2d CO -25 (rapido) | 36,72 | 85090 | 5009/5152 | 162 | ok |
| (fabrica, completo) | 36,23 | 83782 | 4932/5082 | 200 | - |
| e2e CO -30 (rapido) | 36,58 | 86025 | 5019/5161 | 161 | ok |
CO -30 = promissor (limite do limits.json); precisa do teste longo.

## Depois da pesquisa (pesquisa-codex.md, pesquisa-agy.md, 15/12)
Concordam: CO com margem de 5 para o servidor (nunca no limite); Scalar 1X; boost fora do perfil 24/7;
Curve Shaper nao; eficiencia = Config TDP 105W (depois 65W); velocidade = PBO Limits Manual 185-200 W.
Proximas triagens: e2f boost +200 (em curso) -> 105W -> 65W -> 185/200 W -> finalistas no teste longo.
Atencao: PBO Limits Manual 200 W bate no teto do limits.json; Config TDP=Auto nao esta liberado.
Hipotese do agy, sem prova: travamento de reboot quente ligado ao modulo spd5118 (os testes usam esse sensor).
| e2f CO -30 + boost 200 (rapido) | 36,49 | 86174 | 5023/5164 | 161 | ok |
Boost +200: clock 1T igual, sem ganho. Descartado.
| e3a CO -30, Config TDP 105W = 142 W (rapido) | 36,67 | 83930 | 5020/5164 | 142 | ok |
142 W: -2,4% em int64-32t e +0,25% no tempo do yc contra 162 W, com -12% de potencia; 1T igual.
| e3b CO -30, Config TDP 65W = 88 W (rapido) | 38,90 | 65885 | 5038/5163 | 88 | ok |
88 W: -21,5% em int64-32t e +6% no tempo do yc contra 142 W; 748 bogo/s/W (142 W: 593; fabrica: 419). So CPU package.
| e4 CO -30, PBO Manual 200/160/225, 90 C, Config TDP 120W (rapido) | 36,49 | 86400 | 5030/5167 | 161 | ok |
e4: Config TDP (162 W) continua sendo o teto; os 200 W do PBO Limits nao valeram. Passar de 162 W exige
Config TDP = Auto (ou 170W) no limits.json, que hoje so libera 120W/105W/65W. EM HOLD ate o humano decidir.

## Validacao longa CO -30 (cpu-v1-co30, 15/12, ~40 min, PPT 162 W, 90 C)
PASSOU: 80 cargas (int64, int128, int64 25%, y-cruncher 100m, int128 2T nos 16 nucleos), rc 0,
menor clock 1T 5563 MHz. Nao cobre horas em ocioso nem carga sustentada 32T.

| Rodada | yc (s) | int64-32t | 1T CCD0/CCD1 | W int / yc | Tctl |
|---|---|---|---|---|---|
| e5 CO -30, Config TDP Auto, PBO Manual 200/160/225, 90 C (rapido) | 35,48-35,58 | 88515 | 5036/5185 | 181 / 151 | 80 |
e5: +5,7% em int64-32t e yc 2% mais rapido que a fabrica. Nao encostou nos 200 W (motivo nao identificado).

## Suite completa 200 W CO -30 (cpu-v2-200w, 15/12) x fabrica: MEDIDO, sem erro
int64-32t 88488 x 83782 (+5,6%); matrixprod-32t 27175 x 25909 (+4,9%); sustentado 600 s 26947 x 25693 (+4,9%),
166 W x 200 W, Tctl 76,5 x 95,4 (163 x 128 bogo/s/W, +27%); yc 2,5b 35,55 x 36,23 s; yc 1T 43,3/41,8 x 45,7/44,5 s.

## Suite completa 142 W CO -30 (cpu-v3-142w, 15/12) x fabrica: MEDIDO, sem erro
int64-32t 84718 x 83782 (+1,1%); matrixprod-32t 26366 x 25909 (+1,8%); sustentado 600 s 26239 x 25693 (+2,1%),
142 W x 200 W, Tctl 67,6 x 95,4 (185 x 128 bogo/s/W, +44%); yc 2,5b 36,66 x 36,23 s (-1,2%); yc 1T 43,3/41,7 s.

## Fechamento (consenso codex + agy, fechamento-*.md, 15/12)
Perfil 24/7 com CO -25/-25 (margem). Validar com cpu_ocioso.py (rajadas conferidas saindo do repouso).

## Etapa 1: curva de beneficio (/goal 15/12; curva-codex.md, curva-agy.md)
Criterio principal B = sqrt((S_int*E_int)*(S_yc*E_yc)), S = velocidade/fabrica, E = perf por watt NA TOMADA,
P_tomada = 1,23*P_pacote + 90 W (suposicao; conferir com 45 e 122 W). Anotar tambem E puro (criterio do Codex: 88 W).
Pontos (CO -30, Config TDP Auto, PBO Manual TDC 160 / EDC 225): 115 W, depois 102 ou 128 W conforme o vencedor.
Parar: lider cercado por vizinhos a <= 15 W e ganho < 1%. Depois CO -25 no escolhido e janela longa.

## Teste de carga leve, CO -25 a 200 W (cpu-o1-co25, 15/12): PASSOU
36 etapas, sem aviso. Fase 1: 16 nucleos, 1422 rajadas conferidas (SHA/zlib/pbkdf2/pow) saindo do repouso;
fase 2: y-cruncher 100m 1T apos repouso, 16 nucleos, Spot Check Good; fase 3: 3 quedas 32T -> 0 -> rajadas (pico 80 C);
fase 4: repouso de 5 min. As 32 CPUs entraram no repouso fundo (>= 9933 vezes). Tctl max 80 C. Nao prova horas de uptime.

### Curva, rodada 1 (15/12): 115 W (CO -30), cpu-c1-115w
int64-32t 77562 @114,7 W; yc 36,82 s @109,8 W; 1T 5037/5181. Indice B (offset da tomada 45/90/122 W):
88 W 1,265/1,143/1,086; 115 W 1,300/1,224/1,186; 142 W 1,248/1,202/1,178; 162 W 1,187/1,159/1,144; 181 W 1,130/1,122/1,118.
115 W lidera nos tres offsets (so 0,7% sobre 142 W no pior). Conselheiros (curva-*-r1.md): proximo 128 W; 102 W so se 128 perder;
TDC/EDC fixos 160/225; desempate pelo mais rapido; finalistas com CO -25 e teste de ocioso.

### Curva, rodada 2 (15/12): 128 W (CO -30), cpu-c2-128w  (tools/curva.py calcula o indice)
int64-32t 81170 @127,6 W; yc 36,39 s @121,6 W. B (45/90/122): 128 W 1,272/1,216/1,187 contra 115 W 1,300/1,224/1,186.
Consenso Codex+agy (curva-*-r2.md): finalista 128 W (empate tecnico com 115 W, mais rapido, vizinhos a 13/14 W); sem 102 W.
yc 128 vs 142 W = ruido (ambos ~122 W: bate noutro teto). Proximo: 128 W com CO -25 (bench rapido) e janela longa.
Duracao da janela longa: Codex 18 h, agy 8-10 h; decisao: ~8 h (bench, nucleos, ocioso x5, endurance de RAM/CPU).

### Finalista com CO -25 (cpu-c3-128w-co25, 15/12): MEDIDO
128 W, CO -25: int64-32t 80023 @127,6 W; yc 36,59 s @121,7 W; 1T 5030/5164; B 1,246/1,191/1,163 (-30: 1,272/1,216/1,187).
Custo da margem: -1,4% em inteiros. Janela longa (tools/janela_longa.sh cpu-w1): bench completo, ocioso x5 (~3 h),
por nucleo 30 s, RAM+CPU full 90 GiB (~2h15). ~7 h, um boot, para na primeira falha.

## Etapa 2 (maior velocidade estavel), plano pos-conselheiros (etapa2-codex.md, etapa2-agy.md, 15/12)
Fatos: PPT/TDC/EDC ja no maximo liberado (200/160/225), Scalar so 1X, CO ate -30, Curve Shaper fora; o e5 (200 W, CO -30) usa
181 W em int64 e 151 W no yc (quem limita: TDC/EDC/V-F, nao identificado). O boost +200 (e2f) rodou preso a 162 W: nunca testado a 200 W.
Base de comparacao: e5/v2 (int64 88500, yc 35,55 s, 1T 5036/5185; repetibilidade entre e5 e v2: 0,03% / 0,06%).
Triagens (5 min cada), promissor = ganho >= 0,5% reproduzivel sem regressao nem stretching:
 s2a  CO -30/-30 + Boost +100, 200/160/225, 90 C
 s2b  (so se s2a ganhar) Boost +200
 s2c  CO assimetrico CCD0 -30 / CCD1 -25 e o inverso (so se houver instabilidade ou stretching em -30)
Candidato final = melhor config (e5 se nada ganhar), validada com janela_longa.sh (~7 h). Se reprovar numa fase: recuar +5 no CCD culpado.
Para ir alem do teto (Scalar, PPT > 200, Curve Shaper) o humano teria de ampliar o limits.json.
- ocioso x5 (cpu-w1-ocioso) PASSOU 13:11
- nucleos 30 (cpu-w1-nucleos) PASSOU 13:49; fase ram comecou 13:50

## Janela longa cpu-w1 (128 W, CO -25/-25, TDC 160, EDC 225, Config TDP Auto, thermal 90): PASSOU em 15/12 (10:12-15:55 UTC, 5h43)
bench completo MEDIDO (sustentado 600 s 25011 @128 W Tctl 66, yc 36,5 s); ocioso x5 PASSOU (6958 rajadas, 36 etapas, 32 CPUs em repouso fundo);
nucleos 30 PASSOU (80 cargas); RAM+CPU full 90 GiB PASSOU (leitura 82,4 GB/s, pico Tctl 86 no SAT, DIMM 52); mesmo boot_id, 0 erros de kernel.

### s2a (15/12): 200/160/225, CO -30/-30, Boost +100 -> SEM GANHO
int64-32t 87553 @175,7 W (e5: 88515 @181,5; -1,1%); yc 35,43/35,57 s (e5 35,53: empate); 1T 5014/5160 (e5 5036/5185: -0,4%); Tctl 84-87 (yc).
cpuinfo_max_freq subiu a 5849 MHz (aplicou), mas nada rende mais: o teto e outro (corrente/V-F). s2b (+200) dispensado pelo criterio (<0,5%).
Observacao operacional (CORRIGIDA 15/12 17:25): apos o F10 da s2a o host ficou ~18 min sem video e so voltou com ciclo pela tomada; na 2a vez (reboot do live por ssh, para ENTRAR NA BIOS e desligar o Boost) travou de novo, e o 2o ciclo pela tomada (17:09) nao devolveu video em 15 min (host mudo: sem ping, sem sinal).
Hipotese anterior (GRUB do live esperando Enter) nao se sustenta: o host nao respondia. Suspeita: s2a (200 W + Boost +100 + CO -30) trava o POST/reinicio. PARADO conforme am5-recovery (2 ciclos feitos): precisa de Clear CMOS pelo humano.
Pos-recuperacao: carregar o perfil cpu128_co25 (ROM slot 6 se sobreviver; senao cpu128_co25.ocb do pendrive) e confirmar no F10 antes de qualquer teste. NAO repetir Boost +100.

## Pedido do humano (15/12): antes da etapa 2, medir a banda de RAM com RAM s6200_v0 + CPU cpu128_co25 e enviar o resultado (impacto da CPU na banda).
Ordem apos o Clear CMOS: carregar cpu128_co25 -> conferir F10 -> bench de RAM (live.py bench) e comparar com s6200_v0 -> ENVIAR ao humano -> so entao cpu-w2-200w-co30.
(Para referencia: janela cpu-w1 mediu leitura 82,4 GB/s, escrita 83,8, lat 70,7/74,7 ns com a CPU em 128 W/CO -25 no teste full.)

## 16/12 — FINAL
Profile 6 (cpu128_co25) aplicado e conferido: 6200, PPT 128, CO -25/-25, leitura 82,5 GB/s, 0 erros (runs/live-final-cpu128-co25/). Etapa 2 encerrada pelo humano.
00 + LED verde = GRUB sem imagem: Enter as cegas sobe o live (nao precisa Clear CMOS). Resumo do F10 rola arrastando a barra (x=0.7515), nao pela roda.
