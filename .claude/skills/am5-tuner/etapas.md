# Ordem dos testes

Decisão do humano (10/12): **começar do padrão de fábrica** e avançar por **planos de várias mudanças**, estudados antes. Mudar uma
só coisa por vez fica para isolar uma falha. Valores fora de `data/limits.json` exigem o humano.

## Como montar um plano
1. Parta da melhor configuração **aprovada** (`./bin/am5 rank`), não da última tentada.
2. Junte de 2 a 6 mudanças que apontam para o mesmo objetivo e que você sabe explicar uma a uma. Escreva no `--why` a hipótese de
   cada uma e o ganho esperado.
3. Estude o plano com os auxiliares (`profundo=true`, Codex e Gemini). Advisor (Opus) só se o plano mexe em tensão ou
   velocidade/FCLK, ou se os auxiliares divergirem.
4. Planos que mexem em tensão **e** frequência ao mesmo tempo só depois que a frequência sozinha falhou.

## Quando um plano falha: bisseção
Memtest com erro, boot que não volta, `FALHOU` ou `CAIU`:
1. Volte à base (perfil OC TRABALHO ou SEGURO).
2. Divida o plano em duas metades; teste primeiro a metade com as mudanças mais agressivas.
3. Repita até sobrar uma mudança. Só ela fica reprovada nesse valor. Tente o valor intermediário ou a próxima etapa.
4. Registre a bisseção com `./bin/am5 note`: ela vira conhecimento (historico.md).

## Etapa 0 — Fábrica (obrigatória)
| # | Plano | Base | Observação |
|---|---|---|---|
| 0a `s0-fabrica` | **F6** na BIOS + os itens de `plataforma` de `data/limits.json` | `dump-20261209-padrao-1.A93` | JEDEC (~4800). É o chão absoluto e a referência de banda |
| 0b `s0-expo` | `AMD EXPO=Profile 1` + `CPU NB/SoC Voltage=1200` | `s0-fabrica` | o SoC em Auto com EXPO pode passar de 1,25 V; por isso fixo |
| 0c | se 0b falhar: 0b com `FCLK Frequency=2000` | `s0-fabrica` | |
| 0d | se 0c falhar: `DRAM Speed=5600`, EXPO desligado | `s0-fabrica` | falhou também = **parar e chamar o humano** (módulo, slot ou IMC) |

O F6 só é permitido aqui, no plano 0a, e uma vez. Depois dele, recupere-se pelos perfis OC, nunca por F6.

## Etapa 1 — O plano que já funcionou (ver historico.md)
| # | Plano sobre a base EXPO aprovada | Por quê |
|---|---|---|
| 1a | `FCLK Frequency=2133`, `UCLK DIV1 MODE=UCLK=MEMCLK`, `SoC/Uncore OC Mode=Enabled` | banda por CCD e controlador 1:1 |
| 1b | `High-Efficiency Mode=Enabled`, `Memory Timing Preset=Balance`, `tREFI=32767`, `Power Down Enable=Disabled`, `Memory Context Restore=Disabled` | a grande alavanca medida (65 → 74-76 GB/s) |

1a e 1b podem ir juntos se 0b passou limpo. Se falhar, bisseção começando por FCLK.

## Etapa 2 — Refinos (planos curtos, um objetivo por plano)
| # | Plano | Por quê | Cuidado |
|---|---|---|---|
| 2a | `tREFI=65535` | menos refresh | só com DIMM ≤ 50 °C no `quick` |
| 2b | `Address Hash Bank`, `Address Hash CS`, `BankSwapMode` → Auto | espalha acessos | o histórico tinha tudo desligado; nunca medido |
| 2c | `FCLK Frequency=2200` + `Global VDDG CCD/IOD Voltage=950` | banda por CCD | FCLK instável pode só **piorar** a banda: queda = reprovado |
| 2d | `Memory Timing Preset=Tighter`, depois `tRDRDSCL` 8 → 6 → 5 | leitura sequencial no mesmo bank group | veja na tela o valor que o Auto aplica e parta dele |
| 2e | `tRRDS`/`tFAW` (tFAW ≥ 4×tRRDS), `tRRDL` | mais ativações por janela | |

## Etapa 3 — Velocidade (só com as anteriores encerradas)
6200 falhou duas vezes, sempre junto com CO negativo ou tRFC baixo: nunca foi testado limpo.
- Plano: `DRAM Speed=6200` + `tRFC1=1270` `tRFC2=681` `tRFCSB=588` (mantém os ns do EXPO) + `UCLK DIV1 MODE=UCLK=MEMCLK`.
- Se falhar: SoC 1200 → 1250 no máximo; DRAM/VDDQ/VDDIO 1350 → 1400 no máximo, e só com DIMM < 50 °C.
- Teto teórico: +3,3%. Só vale com ganho > 2% sobre o melhor a 6000 **e** `full` aprovado.
- 6400 só se 6200 passar no `full` com folga (tRFC 1310/703/607). Improvável com 2×64 GB dual-rank.

## Fora da campanha
PBO, Curve Optimizer, boost override, LLC, tRFC abaixo do EXPO, UCLK=MEMCLK/2, SoC > 1,25 V.
