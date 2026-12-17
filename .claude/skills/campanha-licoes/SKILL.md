---
name: campanha-licoes
description: Regras do humano, resultados (s0-s18) e caminhos rapidos da campanha de RAM (entrar na BIOS, aplicar plano, reconstruir apos Clear CMOS, salvar perfil, subir o live e medir, recuperar POST). Valem ALEM da am5-tuner. Leia no inicio de toda sessao.
---

# Licoes da campanha (10-13/12/2026)

## Regras do humano (valem sobre as skills do nucleo)
- **Meta: >= 80 GB/s de leitura estavel** (12/12). "Expectativa abaixo de 80 eu nao quero nem testar."
- **Testar no Debian live pelo pendrive** (12/12): rpool intocado; boot #1 = pendrive, NVMe desabilitado no boot
  (autorizado so para isso; restaurar #1 = NVMe antes de voltar ao PVE). Digitar no console do live e permitido.
- **Decisao critica = Codex + agy + advisor antes de agir** (11/12: chegar a consenso e executar; bloqueio real -> hold
  e outro plano). Consenso nao amplia `data/limits.json` nem libera o proibido.
- **Perfil salvo sempre** (13/12: "Salve no pen-drive ao final. Sempre salve"): config aprovada vai para o Profile 2
  (ROM). Copia tambem no pendrive de boot, um `.ocb` por perfil (ver msi-mapa). Profile 1 (21/11) e do humano: nunca sobrescrever nem carregar sem ordem.
- **Ventoinha da CPU a 100%** (Smart Fan Disabled, 12/12); curva original anotada no diario (12/12 14:53) para restaurar.
- **DIMM ate 70 C** no runner (11/12); Tctl 95,5 mantido. Registrar a assinatura termica de todo teste.
- Laco curto (11/12): sem Memtest em retorno a base ou mudanca nao-RAM; Memtest 3-5 min antes do PVE so para RAM nova.
  No live o Memtest nao e necessario (rpool nao monta); o `quick` e o filtro real.
- **Comunicacao:** mensagens curtas: estado + o que precisa dele. Nada de narrar passo a passo. Bloqueado: UMA
  mensagem com o pedido exato e silencio (o hook de /goal repetindo nao e motivo para mandar "aguardando" de novo).
  O humano se irritou com: demora, narracao longa, falhas evitaveis, perfil nao salvo.

**Definitiva para 6200 (humano, 14/12): `s6200_v0`** (= s19, Profile 4). Ficha: `aprendizado/perfis-ram/s6200_v0.md`; as demais, so historico: `aprendizado/perfis-ram/HISTORICO.md`. `s6200_v1` (tREFI 65535, ventoinha) passou no longo em 14/12, sem ganho de banda (82,7): Profile 5.

## Resultados (leitura GB/s; quick = PASSOU/FALHOU)
| Label | Config (sobre a anterior aprovada) | Leitura | Estabilidade |
|---|---|---|---|
| s0-fabrica | F6 + plataforma, JEDEC 5600 | 60,2 | bench |
| s0-expo | EXPO 6000 + SoC 1,20 | 65,3 | quick ok |
| s1b-mcrauto | UCLK=MEMCLK, HEM, Balance, tREFI 32767 (MCR/PD Auto) | 71,7-72,3 | quick ok |
| s2-fclk | FCLK 2133 | 72,9 | quick ok |
| s4-6200 / s5-soc1250 | 6200 + tRFC 1270/681/588; SoC 1,20 falha, 1,25 passa | 74,5 | quick ok (s4 20 bits) |
| s8-hash | Address Hash Bank/CS Enabled | 74,0 | sem ganho |
| **s9-bankswap** | Hash Disabled + BankSwap Swap CPU (PVE 75,4 / live 76,1) | 75,4 | quick ok; `runs/baseline-s9.md` |
| s12 / s13 / s14 | 6400 1:1, ate SoC 1,30 / DRAM 1,40, primarios folgados | 84,7 / 80,7 / 80,0 | FALHOU (103 / 6 / 2 bits) |
| **s15-6200** | s9 + FCLK 2200, DRAM/VDDQ/VDDIO 1,40, tREFI 65535, tRTP 10, tRRDL 6, tFAW 16, tRDRDSCL/SD 6 | **83,0** | quick ok; full parcial 67 min ok; `runs/receita-s15.md` |
| s16-scl4 | s15 + tRDRDSCL 4 | 82,9 | FALHOU |
| **s17-final** | s15 com tREFI 32767 (reconstruido apos Clear CMOS) | **80,7** | quick ok (80,6), DIMM 47,5; Profile 2 |
| s18-refi50k | s15 com tREFI 50000 | **82,3** | quick ok, DIMM 49,25, Tctl 95; Profile 3. Definitivo escolhido: **s17** (Profile 2), por margem (codex+agy) |
| s17 verificacao 13/12 | s17, soprador desligado | 80,5 | stress-ng 60 min + SAT 45 min + VT3 20 min PASSOU, DIMM 60,25. `full` NAO aprovado: N63 leva Tctl a 95,5 (cooler ja a 100%). runs/live-s17-resto/resultado.md |
| s19-refi57k | s17 com tREFI 57500, soprador desligado | **82,7** | SAT 45 min + VT3 20 min PASSOU, DIMM 60,5 (s17 60,25: tREFI nao mudou a temperatura). Sem stress-ng 60 min nem N63. |
| **definitiva 13/12** | **s17** (Profile 2), consenso codex+agy | 80,2 | N63 sempre corta por Tctl 95,5 (cooler; nao e erro de RAM). runs/live-s17-n63c/conclusao.md |
| s21-refi65k | s17 com tREFI 65535, soprador desligado | 82,9 | **FALHOU**: stressapptest aos 25 min, 2 miscompares, DIMM 60,75. s19 (57500) passou o mesmo teste, mas fica perto da borda. |
| s24-sd5 | tREFI 57500 + tRDRDSD 5 | - | **NAO DA POST** (visor 00, LED DRAM); ciclo de energia nao recupera: so Clear CMOS (humano) + Profile 2. Depois o GRUB fica sem imagem: Enter as cegas sobe o live. s17 conferida: 80,1. |
| s25-lk / s26-rtp8 | s19 (tREFI 57500) + Latency Killer / + tRTP 8 e tRFC1 1228 | 82,3 / 82,4 | sem efeito sobre a s19 (82,7), dentro da variacao. So bench, sem teste longo. |
| s27-tras / s28-tras64 | s19 + tRAS 80/tRC 124; depois 64/108 | 82,3 / - | 80/124 sem ganho. **64/108 NAO DA POST** (visor 4A, LED DRAM): Clear CMOS. |
| s29-tccd | s19 + tCCD_L 14 | 82,8 (escrita 84,3, lat 70,1) | leitura sem ganho; escrita e latencia um pouco melhores; sem teste de estabilidade. |
| s30-bsm | s19 + BankSwapMode Disabled | 79,4 (escrita 58,1) | muito pior; manter Swap CPU. |
| **s19-longo-vent** (14/12) | s19 (tREFI 57500), ventoinha ligada | 82,5 (bench antes) | **PASSOU**: SAT 90 min (71,1 GB/s, 0 erros) + VT3 20 min, DIMM 51,75, Tctl 90,75, 0 erros de kernel. **Profile 4** (ROM). Sem stress-ng 60 min nem N63. |
Nao repetir: 6400 1:1 (3 reprovas), SoC < 1,25 a 6200, tRDRDSCL 4, Address Hash Enabled, MCR/Power Down Disabled
(travam o reboot), tRFC abaixo do EXPO. Teto pratico estimado pelos auxiliares para 2x64 GB nesta placa: ~80-84.

## Caminhos rapidos
**Entrar na BIOS.** Do GRUB do pendrive ou do console do live: `tools/kvm.py entrar-bios` (Ctrl+Alt+Del + Delete sem
parar; logica verificada em 13/12 ~04:20). Do PVE: `./bin/am5 reboot-bios` + `tools/kvm.py entrar-bios --sem-reboot`.
rc 2 (caiu no GRUB) = repetir. Nunca reiniciar o one-kvm por "sem-sinal" durante o POST (perde a janela do Delete);
so se o teclado ficar mudo (o restart recria o teclado USB).

**Aplicar um plano.** `./bin/am5 propose` (label unico; base com dump) -> lote (copie `tools/lotes/s17-de-fabrica.lote`
e ajuste; contagens a partir do valor ATUAL, ver `msi-mapa`) -> `tools/bios-lote.py <lote>` em segundo plano ->
foto do F10 conferida -> `tools/bios.py tecla enter --forcar`.

**Subir o live e medir.** `tools/live/subir.sh <label> bench quick` logo depois do Enter do F10. Live ja de pe com kit:
`--ja-no-ar`. IP do live 192.168.1.119; PVE 192.168.1.2; CT 9501 192.168.1.173.

Slots em 14/12: 1 = humano, 2 = s17, 3 = s18, 4 = s19 aprovada (clique 0.186, 0.309).

**Salvar perfil** (verificado 13/12). Depois que a config passou no quick, entrar na BIOS (o F9 grava a config ATIVA):
F9 -> cursor esta no Profile 1 (do humano: nao Enter) -> clicar Profile 2 (0.186, 0.228) -> Enter -> previa mostra 6200.
Pendrive de boot: FAT32 de 55,9 GB desde 14/12, salva varios perfis. Ver msi-mapa.

**Reconstruir apos Clear CMOS.** F8: Profile 2 bom? carregar e conferir o F10 inteiro. Senao: `propose` com
`--base dump-20261209-padrao-1.A93` e a lista inteira (`runs/s17-final/proposta.json`), `tools/bios-lote.py
tools/lotes/s17-de-fabrica.lote`, ventoinha e boot a mao (mouse), UM F10. Em 13/12 levou ~55 min feito a mao.

**Recuperar POST travado.** Ver `am5-recovery`: 64/65 parado -> humano corta a fonte 30 s; 2x seguidas -> Clear CMOS;
00 verde -> e imagem/midia, nao trava (`destravar`, Enter as cegas se for o GRUB do live).

## Licoes que custaram tempo
- Reboot a quente trava o POST com frequencia (9+ vezes em 3 dias), ate sem mudanca de RAM. Cada reboot custa risco:
  junte mudancas num F10, nao faca reboots extras, espere >= 10 min ocioso e DIMM <= 41 C depois de carga.
- O HID do KVM morre a cada reboot do host; a imagem fica presa depois de reboot. Reiniciar `one-kvm.service` resolve,
  mas no POST so se o HID ficar mudo (reiniciar por sem-sinal perdeu o Delete 3 vezes). Muitas "telas pretas" eram a
  BIOS/live ja de pe.
- `pgrep -f "<texto>"` acha o proprio shell que contem o texto: um script esperou a si mesmo por 1 h. Use `$!`/`wait`/PID.
- Comando longo no primeiro plano estoura 10 min e e movido/encerrado: lote de BIOS e testes sempre em segundo plano.
- `am5 propose` recusa label repetido e base sem dump (configs do live nao tem dump).
- `salvar_em` dos auxiliares aceita so `RELATORIO.md`, `runs/<label>/<nome>.md` ou `aprendizado/<nome>/<arq>.md`.
- `data/`, `bin/`, `.claude/` sao do humano: escrita negada. Proposta em `runs/` ou `aprendizado/` e pedir que ele aplique.
- KVM: `keypress` usa `keys: [..]`; `click` exige x,y; `wait` <= 5000 ms (`tools/kvm.py` valida antes).
- `CAMINHO.md` (gerado) nao enxerga os runs do live: a receita do melhor esta em `runs/receita-s15.md`.

## Ambiente
- Bench do PVE: `quick --mem-gb 90` (100 da OOM no CT). `wait-up --novo-boot` ao esperar reboot.
- Orange Pi 5 (KVM): gadget HID so pela USB-C (typec port0) em modo sink (`typec-sink.service`).
- VM 111 desligada na campanha; `onboot` volta no `campaign end`. Kernel do PVE 7.0.14-33.


Armadilha na BIOS: a busca "tRC" lista tRCDWR primeiro (tRC e o 3o); conferir sempre o F10. O live muda de IP a cada boot: tools/live/achar-ip.sh (por MAC).

## 17/12 — fechamento
Restam so Profile 1 (pre-campanha) e Profile 6 (cpu128_co25). Perfis 2-5 apagados a pedido do humano: onde as skills dizem "Profile 2", usar Profile 6.
Depois: Profile 1 tambem apagado a pedido do humano (copia: antes_campanha.ocb no pendrive). Resta so o Profile 6.
