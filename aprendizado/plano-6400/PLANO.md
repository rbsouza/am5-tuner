# Plano 6400 MT/s 1:1 (consenso Claude + Codex + Gemini, 14/12/2026)

Host: 9950X3D, MSI X870E EDGE TI (BIOS 1.A93), 2x64 GB G.Skill F5-6000J3444F64GX2 (Samsung 32Gb, 2R), soprador nas DIMMs.
Objetivo: leitura 16T estavel > 83 GB/s (ideal > 85). Referencia a 6200: s19 82,7 (s15 83,0).
Rodadas: `r1-codex.md`, `r1-agy.md` (propostas) e `r2-codex.md`, `r2-agy.md` (critica cruzada), nesta pasta.

**Leitura honesta:** 6400 reprovou 3/3 no quick (s12 103, s13 6, s14 2 erros, a frio, 1,40 V, tREFI 65535).
A Fase 1 so muda o que nunca foi tentado dentro dos limites (Relax, Gear Down, primarios/tWR/tRFC em ns, tREFI 32767).
Chance estimada (consenso): **POST 85%, quick 25% dado POST (~20% de a Fase 1 passar)**. A Fase 2 soma no maximo
~5,6 GB/s (estimativas); de uma Fase 1 em 73-80, so passa de 83 se a Fase 1 medir >= ~77,5. **Chance de > 83 estavel:
~10%** (avaliacao do Claude sobre os numeros dos consultores). > 85 estavel e improvavel (s12 instavel mediu 84,7).

## Fase 1: uma configuracao, um F10
Base: **F8 -> Profile 2 (s17)**, unico ponto de recuperacao apos Clear CMOS. Aplique o diff abaixo num F10 e confira
o F10 inteiro. Todos os itens estao DENTRO de `data/limits.json`.

| Nome na BIOS | s17 -> Fase 1 | Motivo |
|---|---|---|
| `DRAM Speed` | 6200 -> **6400** | alvo (MCLK = UCLK = 3200) |
| `FCLK Frequency` | 2200 -> **2133** | deu POST em s13/s14; tira carga do IF |
| `CPU NB/SoC Voltage` / `Override CPU NB/SoC Voltage` | 1,250 -> **1,275 V** | deu POST no s12; 1,300 fica para a Fase 1b |
| `Memory Timing Preset` | Balance -> **Relax** | folga subtimings ocultos (nunca testado aqui) |
| `Gear Down Mode` | Auto -> **Enabled** | comando mais robusto em 2R |
| `tCL` | Auto -> **38** | margem em ns acima do EXPO |
| `tRCDRD` e `tRCDWR` (tRCD da proposta) | Auto -> **48 / 48** | idem; s14 (46) falhou |
| `tRP` | Auto -> **48** | idem |
| `tRAS` / `tRC` | Auto -> **104 / 152** | tRC = tRAS + tRP; folgado |
| `tWR` | 60 (Balance) -> **96** | 30 ns; Relax nao e conhecido |
| `tRFC1` / `tRFC2` / `tRFCSB` | 1270/681/588 -> **1312/704/608** | 410/220/190 ns a 6400 (s12-s14) |
| `tRTP`, `tRRDL`, `tFAW` | 10 / 6 / 16 -> **Auto** | Auto com HEM = valores do Relax (folgados) |
| `tRDRDSCL`, `tRDRDSD` | 6 / 6 -> **Auto** | idem; tRDRDSD 5 ja travou POST |

Ficam como no s17: `tREFI` **32767** (s12-s14 usaram 65535), `DRAM Voltage` / `DRAM VDDQ Voltage` / `CPU VDDIO Voltage`
**1,400 V** (valor 24/7 do host; nao subir), EXPO Profile 1, HEM Enabled, UCLK=MEMCLK, BankSwapMode Swap CPU, Address Hash
Bank/CS Disabled, `Global VDDG CCD/IOD Voltage` Auto (o EXPO ja aplica 950 mV), VDDP/VPP/ODT/Nitro Auto, MCR e Power
Down Auto (Disabled trava reboot), plataforma, ventoinha 100% e boot pelo pendrive.

**Fora de `limits.json` (NAO aplicar; so se o humano liberar):**
| Opcao | Proposta | Alternativa dentro | Quem pediu |
|---|---|---|---|
| `DRAM Voltage` / `DRAM VDDQ Voltage` 1,430 V | margem para 6400 (rascunho `runs/live-s14-prim/limits.proposto-145v.json`, nao vigente) | 1,400 V | Gemini |
| `VDDG Voltage Control` = Global (para VDDG 950/980 manual) | estabilizar IF | Auto (EXPO = 950) | Gemini |
| `VDDP Voltage` 1,050 V, `VDD MISC Voltage` 1,150 V | PHY / referencia VDDG | Auto | Gemini |
| `DDR5 Robust Training Mode` Enabled | treino mais profundo | Auto | Gemini |
| ODT/drive (`Processor ODT impedance` 48, `RTT_WR` RZQ/4, `RTT_PARK`/`DQS_RTT_PARK` RZQ/5, `RTT_NOM_RD` RZQ/6, `Dram DQ drive strengths` 40) | "Fase 1b" se o erro for so poucos bits no stress-ng vm | nenhuma | Gemini; Codex e Claude: so pedido ao humano, maior risco de POST |

## Criterio de avanco e de abandono
Tudo no Debian live (rpool desmontado), soprador ligado, DIMM <= 50 C; antes de cada reboot apos carga, 10 min ocioso
e DIMM <= 41 C.
- **Avanca para a Fase 2:** POST normal; `quick` (90 GB) com 0 erros + `stressapptest` 45 min com 0 erros e 0 MCE;
  bench registrado (esperado 73-80 GB/s nesta fase: Relax + tREFI 32767 custam banda).
- **Passou a Fase 1:** F9 na hora num perfil livre (Profile 4; conferir na tela, so o Profile 2 tem coordenada mapeada;
  Profile 1 e do humano, 2 = s17, 3 = s18). A cada passo aprovado da Fase 2, regravar o mesmo slot.
- **Fase 1b (uma vez, sem risco de POST novo):** se a Fase 1 deu POST e falhou so no quick/SAT, mesmo diff com
  `Override CPU NB/SoC Voltage` **1,300 V** (s13/s14 deram POST assim; teto AMD e de `limits.json`). Mesmos criterios.
- **Abandona 6400 e volta ao s17/s19 (F8 Profile 2):** POST travado (humano faz Clear CMOS), erro no quick, no SAT ou
  MCE na Fase 1b, ou Fase 2 terminar sem superar 83,0 estavel.
- **Aprova 6400 como definitiva:** mediana > 83,0 em 2 boots + boot a frio + quick, stress-ng vm 60 min, SAT 60 min e
  VT3 30 min com 0 erros (o corte do N63 em Tctl 95,5 e do cooler, nao conta como erro de RAM), Memtest 3-5 min antes
  do PVE. Perfil ja salvo no slot da Fase 1 (regravar se mudou).

## Fase 2: ajuste fino, um passo por F10
Cada passo: bench + quick + SAT 45 min com 0 erros; mantem so ganho repetivel; erro -> volta o passo; POST travado ->
Clear CMOS (humano) + F8 Profile 4 (ultimo passo aprovado). Ganhos sao estimativas dos consultores.

| # | Passo: inicial -> alvo | Ganho | Risco POST | Volta |
|---|---|---|---|---|
| 1 | `tREFI` 32767 -> 50000 | +0,8-1,7 | muito baixo | 32767 |
| 2 | `tREFI` 50000 -> 57500 | 0-0,5 | muito baixo | 50000 |
| 3 | `FCLK Frequency` 2133 -> 2200 | 0-1,5 (s13 -> s12: 80,7 -> 84,7 com outras mudancas) | baixo-medio | 2133 |
| 4 | `tRRDL` Auto -> 8 | 0-0,4 | baixo | Auto |
| 5 | `tFAW` Auto -> 24 | 0-0,5 | baixo | Auto |
| 6 | `tRDRDSCL` Auto -> 6 (nunca 4) | 0-1,0 | baixo-medio | Auto |
| 7 | so se a Fase 1b foi usada: `Override CPU NB/SoC Voltage` 1,300 -> 1,275 | 0 (menos calor/desgaste) | baixo | 1,300 |

Fora da Fase 2 por consenso: tREFI 65535 (s21 falhou aos 25 min), voltar a Balance (tWR 60), primarios 36-46-46
(s14 falhou), tRAS/tRC abaixo de 104/152 (64/108 travou POST), tRDRDSD 5, tRDRDSCL 4, tRFC abaixo de 1312.

## Consenso e divergencias
| Item | Claude | Codex | Gemini | Final |
|---|---|---|---|---|
| Base | s17 | s9 -> s17 (r2) | s17 | **s17 (Profile 2)**, consenso |
| VDD/VDDQ/VDDIO | 1,40 | 1,35 -> 1,40 (r2) | 1,43 (fora) / 1,40 | **1,40**, consenso dentro dos limites |
| SoC | 1,275 | 1,275 | 1,300 | **1,275 na Fase 1, 1,300 so na Fase 1b** (divergencia: as duas deram POST a 6400; fica a menor tensao, como pede o criterio conservador, e 1,300 entra como segunda tentativa para nao abandonar 6400 com alavanca sobrando) |
| VDDG | Auto | Auto | 950/980 -> Auto (r2) | **Auto**, consenso |
| Relax + tWR 96 | sim | sim (r2) | sim | consenso |
| Primarios 38/48/48/104/152 | sim | sim | sim | consenso |
| tREFI Fase 1 / alvo | 32767 / 57500 | 32767 / 57500 | 32767 / 65535 -> 57500 (r2) | consenso |
| Gear Down Enabled | sim | sim | sim | consenso |
| Secundarios Auto na Fase 1 | sim | sim | sim | consenso |
| ODT/drive "Fase 1b" | pedido ao humano | pedido ao humano | pedido opcional (r2) | **fora do plano**, consenso |
| Fase 2: `tRDRDSD` Auto -> 6 e `tRRDS` Auto -> 4 | nao | nao | sim | **nao entram** (divergencia; mais conservador; tRDRDSD 6 a 6400 so no s12, que falhou) |
| Ordem da Fase 2 | tREFI, FCLK, tRRDL, tFAW, SCL | idem | SCL antes de tRRDL/tFAW | **ordem do Codex** (divergencia menor; SCL tem mais risco) |
| Chance POST / quick | 85% / 25% | 85% / 25% (r1: 75-90 / 10-30) | 85% / 25% (r1: 85-90 / 35-50) | consenso na r2 |
| Banda Fase 1 | 73-80 | 77-80 | 73-76 | **73-80** |
| Banda final 6400 | 82-84, incerta | > 85 improvavel | 83,5-84,8 | **~82-84; > 85 improvavel** |
| Abandono | 1o erro ou POST | idem | idem + N63 termico nao conta | consenso (com a ressalva do N63) |

Regra de desempate aplicada: 1o menor mudanca a partir de estado que ja deu POST neste host; 2o menor tensao.

## Fontes
Do host: `runs/s12-salto-max`, `runs/s13-recuo`, `runs/s14-prim` (propostas) e `runs/live-s12*`, `live-s13*`, `live-s14*`
(bench/quick), `runs/live-s15-6200`, `runs/live-s19-refi57k`, `runs/live-s21-refi65k`, `runs/s17-final/proposta.json`,
`runs/journal.jsonl` (linha 38: EXPO aplica VDDG 950, VDDP 950, VPP 1850; s24, s28: falhas de POST),
`data/map-1.A93.json` (Setup|1890 `VDDG Voltage Control`), `aprendizado/campanha-licoes/SKILL.md`.
Externas (citadas pelos consultores, nao conferidas uma a uma):
- G.Skill F5-6000J3444F64GX2-FX5: https://www.gskill.com/specification/165/396/1750123512/F5-6000J3444F64GX2-FX5-Specification
- Tom's Hardware, review 2x64 GB DDR5-6000 C34 (chegou a 6333 com 1,45 V): https://www.tomshardware.com/pc-components/ram/g-skill-trident-z5-neo-rgb-ddr5-6000-c34-2x64gb-review
- SkatterBencher #85, 9950X3D (regras SoC/VDDIO/VDDP): https://skatterbencher.com/2025/03/11/skatterbencher-85-ryzen-9-9950x3d-overclocked-to-5900-mhz/
- MSI X870E EDGE TI, especificacao (1DPC 2R 6400+): https://www.msi.com/Motherboard/MPG-X870E-EDGE-TI-WIFI/Specification
- AMD 9950X3D (2x2R oficial 5600): https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-9-9950x3d.html
- Chips and Cheese, limites do Infinity Fabric: https://old.chipsandcheese.com/2024/11/24/pushing-amds-infinity-fabric-to-its-limits/
- Overclock.net, AMD DDR5 OC 24/7: https://www.overclock.net/threads/amd-ddr5-oc-and-24-7-daily-memory-stability-thread.1800637/
- Overclock.net, AMD high capacity DDR5 (2R): https://www.overclock.net/threads/amd-high-capacity-ddr5-oc-dual-rank-dimms.1814674/
- Hardwareluxx, Ryzen DDR5 RAM OC: https://www.hardwareluxx.de/community/threads/ryzen-ddr5-ram-oc-thread.1324121/page-264
- Relato 2x64 GB 6400 1:1, FCLK 2100, SoC 1,265, DIMM 1,44 V: https://www.reddit.com/r/buildapc/comments/1jcxtuv/comment/ng0g9vi/
