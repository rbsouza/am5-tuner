# Resultados

## Configuração final
| Item | Valor |
|---|---|
| RAM | 6200 MT/s, UCLK = MEMCLK, FCLK 2200 MHz |
| Tensões | SoC 1,25 V · DRAM/VDDQ/VDDIO 1,40 V |
| Timings | tREFI 57500, tRDRDSCL/SD 6 (demais em `aprendizado/perfis-ram/`) |
| CPU | PPT 128 W, TDC 160 A, EDC 225 A, limite 90 °C, Curve Optimizer −25 nos dois CCDs |
| Ventoinha da CPU | rotação fixa |

## Desempenho
| | Leitura GB/s | Escrita GB/s | Latência CCD0/CCD1 ns |
|---|---|---|---|
| Fábrica (Proxmox) | 60,2 | | 96,3 / 101,4 |
| Final (Proxmox) | 82,2 | 82,7 | 70,8 / 74,6 |
| Final (Debian live) | 82,5 | 83,6 | 70,3 / 74,7 |

## Estabilidade
A mesma configuração de CPU passou uma janela de 5h43 (carga total, ocioso com rajadas, RAM) sem erros.
A medição final no Proxmox é só de desempenho, **não** de estabilidade. Nenhum teste prova estabilidade para sempre.

## Ressalvas
- Consumo é o do pacote da CPU (RAPL), não o da tomada.
- Os testes de CPU rodaram no Debian live.
- Os rótulos `sN` e `cpu-*` nos CSVs são as rodadas na ordem em que foram pensadas; há reprovadas no meio.
