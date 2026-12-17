# O que já se sabe deste host (até 2026-12-10)

Ryzen 9 9950X3D · MSI MPG X870E EDGE TI WIFI · BIOS 1.A93 (AGESA 1.3.0.1d) · 2×64 GB G.Skill F5-6000J3444F64G
(dual-rank, chips Samsung 32 Gb, EXPO 6000 34-44-44-96 1,35 V) · PVE 9, kernel 7.0.14-30.
CCD0 = cpus 0-7,16-23 (96 MB de L3); CCD1 = 8-15,24-31.

## Fato central
**Nenhuma configuração passou em stress de 1 h até hoje.** Tudo abaixo é desempenho, não estabilidade.

## Medidas (medianas; leitura = 16 threads nos 2 CCDs)
| Data | Configuração | Leitura GB/s | Triad GB/s | Lat. CCD0/CCD1 ns | Estabilidade |
|---|---|---|---|---|---|
| 10/12 00:50 | **ATUAL**: EXPO 6000, FCLK 2133, HEM+Balance, tREFI 65535, tRFC EXPO, SoC 1,20, CO off | 74,0 | 50,5 | 73,2 / 77,6 | 100 GB: 191 s sem erro, parou por DIMM 60 °C |
| 10/12 00:12 | 6000, FCLK 2200, preset/tREFI Auto, CO off | 65,3 | 43,6 | 85,1 / 92,1 | não testada |
| 09/12 23:33 | 6000, FCLK 2200, Balance, tREFI 65535, PBO+CO | 74,3 | 50,4 | 72,7 / 77,1 | não testada |
| 09/12 22:39 | 6200, FCLK 2133, Balance, tREFI 32767, PBO+CO | 73,6 | 50,8 | 74,0 / 79,4 | **FALHOU em 14 s** |
| 09/12 21:48 | 6200, FCLK 2133, Balance, tREFI 65535, SoC 1,30 | 75,7 | 52,1 | 71,6 / 76,7 | não testada |
| 09/12 20:08 | 6200, FCLK 2133, preset Auto | 66,5 | 46,6 | 84,4 / 90,1 | não testada |
| 08/12 | 6000, tRFC 1100/600/500, SCL 4/4, tWR 54, tFAW 24, tREFI 65535, CO −25 | 76,5 | 52,0 | 72,3 / 77,1 | **FALHOU em 40 s**, host caiu |
| 07/12 23:27 | 6000, FCLK 2200, Balance, tREFI 65535, CO off | 76,4 | 51,7 | 72,6 / 77,1 | não testada |
| 07/12 | 6200, SoC 1,30, Balance, tREFI 65535, tRFC1 1200, CO, PBO | — | — | — | **oops no ZFS em 3 min, rpool com 26 erros de checksum** |
| 24/11 | 5600 JEDEC | ~51 | — | — | — |

A suíte atual roda no CT 9501 e reproduz o host: 74,3 / 50,8 / 72,2 / 77,6 na mesma BIOS.
Dumps de BIOS correspondentes em `data/dumps/` (use com `am5 bios diff`).

## O que isso ensina
- O preset **Balance + tREFI alto** é a grande alavanca: 65 → 74-76 GB/s. Preset em Auto anula o High-Efficiency Mode.
- **6200 não rendeu** mais que 6000 ajustado, e falhou. Só vale revisitar no fim.
- tREFI 32767 contra 65535: cerca de 2-3% de banda.
- FCLK muda a banda **por CCD** (~32 B × FCLK: 66-68 GB/s), pouco a soma dos dois, que é limitada pela DRAM.
- tRFC1 abaixo de 1228 (410 ns, valor JEDEC para chips de 32 Gb) é o principal suspeito das falhas de 08/12. Ganho medido: zero.
- Há ~3% sem explicação entre 07/12 (76,4) e a atual (74,0). Diferenças conhecidas: FCLK 2200→2133 e, na atual,
  `Address Hash Bank/CS = Disabled` e `BankSwapMode = Swap APU`, sem motivo registrado. Candidatos baratos de testar.
- CO/PBO nunca foram isolados da RAM. Ficam **desligados/Auto** para não confundir o diagnóstico.
- `AodSetupRpl@...` aparece com rótulos trocados no mapa: ignore essa variável ao interpretar diffs.
- A mesma opção existe em vários offsets; a ativa neste host é, em geral, `Setup@1426-1561` e `Setup@1711-1760`.

## Estado da plataforma a preservar
IOMMU Enabled, SR-IOV Enabled, PCIe ARI Enabled, Restore after AC Power Loss = Power On, Above 4G e Re-Size BAR Enabled,
PCI_E1 em x16, SVM Enabled. "Load Optimized Defaults" e Clear CMOS apagam isso: teria de ser refeito (a VM do servico de inferencia usa
passthrough de GPU).

## Entrada direta na BIOS (2026-12-10)
Foi armada e depois **desarmada** pelo assistente-vm: o primeiro boot da campanha vai ao PVE. Entre na BIOS com `./bin/am5 reboot-bios`.
