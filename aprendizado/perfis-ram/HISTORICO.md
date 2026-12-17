# Fichas históricas (somente consulta)

Vencedora atual: [s6200_v0](s6200_v0.md). Nada aqui deve ser reaplicado sem pedido.
Leitura em GB/s, 16 threads. "live" = Debian do pendrive; "PVE" = CT de bench. Gerado de `runs/`.

## s0-fabrica
Padrão de fábrica + plataforma, JEDEC 5600.

Proposta sobre dump-20261209-padrao-1.A93: Restore after AC Power Loss=Power On; SR-IOV Support=Enabled; IOMMU=Enabled; PCIe ARI Support=Enabled; PCIe ARI Enumeration=Enabled; Power Supply Idle Control=Typical Current Idle
- bench (PVE): **MEDIDO**; leitura 60.2, escrita 63.4 GB/s, latência 96.3 ns; picos DIMM 40.0 °C, Tctl 55.75 °C

## s0-expo
EXPO 6000 + SoC 1,20.

Proposta sobre s0-fabrica: AMD EXPO=Profile 1; CPU NB/SoC Voltage=1200
- bench (PVE): **MEDIDO**; leitura 65.2, escrita 69.5 GB/s, latência 87.2 ns; picos DIMM 39.5 °C, Tctl 56.0 °C
- quick (PVE): **PASSOU**; leitura 65.3, escrita 69.3 GB/s, latência 87.2 ns; picos DIMM 58.75 °C, Tctl 91.875 °C

## s1-timings
Passo intermediário de timings (antes do s1b).

Proposta sobre s0-expo: UCLK DIV1 MODE=UCLK=MEMCLK; High-Efficiency Mode=Enabled; Memory Timing Preset=Balance; tREFI=32767; Power Down Enable=Disabled; Memory Context Restore=Disabled
- bench (PVE): **MEDIDO**; leitura 72.3, escrita 76.7 GB/s, latência 75.1 ns; picos DIMM 40.5 °C, Tctl 56.5 °C

## s1b-mcrauto
UCLK=MEMCLK, HEM, Balance, tREFI 32767.

Proposta sobre s0-expo: AMD EXPO=Profile 1; CPU NB/SoC Voltage=1200; UCLK DIV1 MODE=UCLK=MEMCLK; High-Efficiency Mode=Enabled; Memory Timing Preset=Balance; tREFI=32767
- quick (PVE): **PASSOU**; leitura 71.7, escrita 75.9 GB/s, latência 75.9 ns; picos DIMM 59.25 °C, Tctl 92.75 °C

## s2-fclk
FCLK 2133.

Proposta sobre s1b-mcrauto: FCLK Frequency=2133
- bench (PVE): **MEDIDO**; leitura 72.8, escrita 76.6 GB/s, latência 74.0 ns; picos DIMM 40.25 °C, Tctl 56.125 °C
- quick (PVE): **PASSOU**; leitura 72.9, escrita 76.7 GB/s, latência 74.6 ns; picos DIMM 59.5 °C, Tctl 94.25 °C

## s3-fclk2200
Só proposta; sem medição registrada.

Proposta sobre s2-fclk: FCLK Frequency=2200

## s4-6200
Primeiro 6200.

Proposta sobre s2-fclk: DRAM Speed=6200; tRFC1=1270; tRFC2=681; tRFCSB=588
- bench (PVE): **MEDIDO**; leitura 74.2, escrita 77.7 GB/s, latência 73.8 ns; picos DIMM 42.25 °C, Tctl 56.75 °C
- quick (PVE): **FALHOU** — stressng-vm: erro de dados/computacao; picos DIMM 42.0 °C, Tctl 77.625 °C

## s5-soc1250
6200 com SoC 1,25 (SoC 1,20 falhou).

Proposta sobre s4-6200: CPU NB/SoC Voltage=1250
- quick (PVE): **PASSOU**; leitura 74.5, escrita 78.1 GB/s, latência 73.3 ns; picos DIMM 60.5 °C, Tctl 94.0 °C

## s6-fclk2200
Não mediu: POST travou no reboot.

Proposta sobre s5-soc1250: FCLK Frequency=2200

## s6-hash
Não medida; refeita depois como s8-hash.

Proposta sobre s5-soc1250: Address Hash Bank=Enabled; Address Hash CS=Enabled

## s7-rebase
s5 refeita após Clear CMOS; quick PASSOU, 74,6 GB/s.

Proposta sobre dump-20261209-padrao-1.A93: Restore after AC Power Loss=Power On; SR-IOV Support=Enabled; IOMMU=Enabled; PCIe ARI Support=Enabled; PCIe ARI Enumeration=Enabled; Power Supply Idle Control=Typical Current Idle; AMD EXPO=Profile 1; CPU NB/SoC Voltage=1250; UCLK DIV1 MODE=UCLK=MEMCLK; High-Efficiency Mode=Enabled; Memory Timing Preset=Balance; tREFI=32767; FCLK Frequency=2133; DRAM Speed=6200; tRFC1=1270; tRFC2=681; tRFCSB=588
- quick (PVE): **PASSOU**; leitura 74.6, escrita 78.3 GB/s, latência 73.8 ns; picos DIMM 59.75 °C, Tctl 94.0 °C

## s8-hash
Address Hash ligado: sem ganho.

Proposta sobre s7-rebase: Address Hash Bank=Enabled; Address Hash CS=Enabled
- quick (PVE): **PASSOU**; leitura 74.0, escrita 77.6 GB/s, latência 73.9 ns; picos DIMM 60.25 °C, Tctl 93.625 °C

## s9-bankswap
Primeiro baseline (75,4 GB/s no PVE).

Proposta sobre s8-hash: Address Hash Bank=Disabled; Address Hash CS=Disabled; BankSwapMode=Swap CPU
- bench (PVE): **MEDIDO**; leitura 75.4, escrita 80.5 GB/s, latência 73.8 ns; picos DIMM 39.0 °C, Tctl 56.875 °C
- quick (PVE): **PASSOU**; leitura 75.2, escrita 80.5 GB/s, latência 74.0 ns; picos DIMM 59.75 °C, Tctl 94.875 °C

## s9-10min-semfan
Repetição da s9 sem ventoinha extra: PASSOU, 75,3.

- quick (PVE): **PASSOU**; leitura 75.3, escrita 80.6 GB/s, latência 74.1 ns; picos DIMM 52.5 °C, Tctl 93.75 °C

## s9-10min-comfan
Repetição da s9 com ventoinha extra: PASSOU, 75,2.

- quick (PVE): **PASSOU**; leitura 75.2, escrita 80.6 GB/s, latência 74.0 ns; picos DIMM 52.0 °C, Tctl 93.0 °C

## s10-rdscl
Adiada; nunca aplicada.

Proposta sobre s9-bankswap: tRDRDSCL=6; tRDRDSD=6

## s11-salto
Nunca aplicada (expectativa abaixo de 80).

Proposta sobre s9-bankswap: DRAM Speed=6400; CPU NB/SoC Voltage=1275; tRFC1=1312; tRFC2=704; tRFCSB=608; tRDRDSCL=6; tRDRDSD=6; tFAW=24

## s12-salto-max
6400: reprovada.

Proposta sobre s9-bankswap: DRAM Speed=6400; FCLK Frequency=2200; CPU NB/SoC Voltage=1275; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tREFI=65535; tRFC1=1312; tRFC2=704; tRFCSB=608; tRDRDSCL=6; tRDRDSD=6; tFAW=16; tRRDL=6; tRTP=10
- bench (live): **MEDIDO**; leitura 84.7, escrita 86.8 GB/s, latência 69.0 ns; picos DIMM 28.0 °C, Tctl 44.875 °C
- quick (live): **FALHOU** — stressng-vm: erro de dados/computacao; picos DIMM 28.75 °C, Tctl 59.375 °C

## s13-recuo
6400: reprovada.

Proposta sobre s9-bankswap: DRAM Speed=6400; CPU NB/SoC Voltage=1300; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tREFI=65535; tRFC1=1312; tRFC2=704; tRFCSB=608; tRRDL=8; tFAW=24
- bench (live): **MEDIDO**; leitura 80.7, escrita 86.8 GB/s, latência 69.0 ns; picos DIMM 27.75 °C, Tctl 44.875 °C
- quick (live): **FALHOU** — stressng-vm: erro de dados/computacao; picos DIMM 29.5 °C, Tctl 63.5 °C

## s14-prim
6400, primários folgados: reprovada.

Proposta sobre s9-bankswap: DRAM Speed=6400; CPU NB/SoC Voltage=1300; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tREFI=65535; tRFC1=1312; tRFC2=704; tRFCSB=608; tRRDL=8; tFAW=24; tCL=36; tRCD=46; tRP=46
- bench (live): **MEDIDO**; leitura 80.0, escrita 86.9 GB/s, latência 69.8 ns; picos DIMM 27.5 °C, Tctl 44.25 °C
- quick (live): **FALHOU** — stressng-vm: erro de dados/computacao; picos DIMM 28.0 °C, Tctl 48.875 °C

## s15-6200
Primeira acima de 80. Apagada depois por Clear CMOS.

Proposta sobre s9-bankswap: FCLK Frequency=2200; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tREFI=65535; tRTP=10; tRRDL=6; tFAW=16; tRDRDSCL=6; tRDRDSD=6
- bench (live): **MEDIDO**; leitura 83.0, escrita 84.2 GB/s, latência 70.3 ns; picos DIMM 31.0 °C, Tctl 47.125 °C
- quick (live): **PASSOU**; leitura 83.0, escrita 84.1 GB/s, latência 70.2 ns; picos DIMM 46.25 °C, Tctl 92.75 °C

## s16-scl4
tRDRDSCL 4: reprovada.

Proposta sobre s9-bankswap: FCLK Frequency=2200; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tREFI=65535; tRTP=10; tRRDL=6; tFAW=16; tRDRDSCL=4; tRDRDSD=6
- bench (live): **MEDIDO**; leitura 82.9, escrita 84.1 GB/s, latência 70.2 ns; picos DIMM 31.25 °C, Tctl 47.5 °C
- quick (live): **FALHOU** — stressng-vm: erro de dados/computacao; picos DIMM 38.0 °C, Tctl 85.625 °C

## s17-refi32k
Só proposta; virou a s17-cmos / s17-final.

Proposta sobre s9-bankswap: FCLK Frequency=2200; DRAM Voltage=1400; DRAM VDDQ Voltage=1400; CPU VDDIO Voltage=1400; tRTP=10; tRRDL=6; tFAW=16; tRDRDSCL=6; tRDRDSD=6

## s17-cmos
Reaplicação após Clear CMOS; concluída como s17-final.

Diferença para a s6200_v0: tREFI=32767 (v0: 57500); Address Hash Bank=(auto) (v0: Disabled); Address Hash CS=(auto) (v0: Disabled)

## s17-final
Validada. Profile 2 da BIOS (reserva).

Diferença para a s6200_v0: tREFI=32767 (v0: 57500)
- bench (live): **MEDIDO**; leitura 80.7, escrita 82.1 GB/s, latência 72.4 ns; picos DIMM 30.5 °C, Tctl 45.25 °C
- quick (live): **PASSOU**; leitura 80.6, escrita 82.0 GB/s, latência 72.4 ns; picos DIMM 47.5 °C, Tctl 93.5 °C

## s17-resto
Teste estendido da s17.

- bench (live): **MEDIDO**; leitura 80.5, escrita 82.2 GB/s, latência 72.9 ns; picos DIMM 43.25 °C, Tctl 50.125 °C
- resto (live): **PASSOU**; picos DIMM 60.25 °C, Tctl 89.375 °C

## s17-full2
full cortado por temperatura.

- full (live): **TERMICO** — ycruncher-VT3-N63: Tctl 95.5C; leitura 80.4, escrita 82.1 GB/s, latência 72.9 ns; picos DIMM 58.0 °C, Tctl 95.5 °C

## s17-n63
y-cruncher N63 interrompido.

- n63 (live): **sem veredito (interrompido)**; picos DIMM 54.25 °C, Tctl 95.25 °C

## s17-n63b
N63 cortado por Tctl (cooler, não RAM).

- bench (live): **MEDIDO**; leitura 80.2, escrita 82.0 GB/s, latência 73.1 ns; picos DIMM 40.25 °C, Tctl 50.0 °C
- n63 (live): **TERMICO** — ycruncher-VT3-N63: Tctl 95.6C; picos DIMM 53.5 °C, Tctl 95.625 °C

## s17-n63c
N63 cortado por Tctl (cooler, não RAM).

- n63 (live): **TERMICO** — ycruncher-VT3-N63: Tctl 95.6C; picos DIMM 50.75 °C, Tctl 95.625 °C

## s17-posclear
s17 restaurada após Clear CMOS.

- bench (live): **MEDIDO**; leitura 80.1, escrita 82.0 GB/s, latência 73.0 ns; picos DIMM 34.5 °C, Tctl 49.125 °C

## s17-sem-soprador
s17 sem ventoinha nas DIMMs.

- bench (live): **MEDIDO**; leitura 80.1, escrita 82.0 GB/s, latência 73.0 ns; picos DIMM 34.75 °C, Tctl 47.75 °C
- quick (live): **PASSOU**; leitura 80.2, escrita 82.0 GB/s, latência 73.1 ns; picos DIMM 56.75 °C, Tctl 95.125 °C

## s18-refi50k
tREFI 50000. Profile 3 da BIOS.

Diferença para a s6200_v0: tREFI=50000 (v0: 57500)
- bench (live): **MEDIDO**; leitura 82.3, escrita 83.4 GB/s, latência 71.0 ns; picos DIMM 32.75 °C, Tctl 47.625 °C
- quick (live): **PASSOU**; leitura 82.3, escrita 83.5 GB/s, latência 71.0 ns; picos DIMM 49.25 °C, Tctl 95.0 °C

## s19-confirma
Reconferência da s19 (= s6200_v0).

- bench (live): **MEDIDO**; leitura 82.5, escrita 83.7 GB/s, latência 70.7 ns; picos DIMM 34.5 °C, Tctl 49.25 °C

## s20-refi62k
Só proposta; sem medição registrada.

Diferença para a s6200_v0: tREFI=62000 (v0: 57500)

## s21-refi65k
tREFI 65535 SEM ventoinha: 2 miscompares aos 25 min.

Diferença para a s6200_v0: tREFI=65535 (v0: 57500)
- bench (live): **MEDIDO**; leitura 82.9, escrita 84.0 GB/s, latência 70.3 ns; picos DIMM 37.5 °C, Tctl 49.875 °C
- resto (live): **FALHOU** — stressapptest: erro de dados/computacao; picos DIMM 60.75 °C, Tctl 61.25 °C

## s23-refi62258
tREFI 62258: teste interrompido.

Diferença para a s6200_v0: tREFI=62258 (v0: 57500)
- bench (live): **MEDIDO**; leitura 82.8, escrita 83.8 GB/s, latência 70.4 ns; picos DIMM 36.75 °C, Tctl 49.25 °C
- resto (live): **sem veredito (interrompido)**

## s24-sd5
tRDRDSD 5: NÃO DÁ POST (precisou Clear CMOS).

Diferença para a s6200_v0: tRDRDSD=5 (v0: 6)

## s25-lk
Latency Killer: sem efeito.

Diferença para a s6200_v0: Latency Killer=Enabled (v0: auto)
- bench (live): **MEDIDO**; leitura 82.3, escrita 83.6 GB/s, latência 70.2 ns; picos DIMM 34.25 °C, Tctl 49.0 °C

## s26-rtp8
tRTP 8 / tRFC1 1228: sem efeito.

Diferença para a s6200_v0: tRFC1=1228 (v0: 1270); tRTP=8 (v0: 10)
- bench (live): **MEDIDO**; leitura 82.4, escrita 83.7 GB/s, latência 70.8 ns; picos DIMM 34.5 °C, Tctl 49.25 °C

## s27-tras
tRAS 80 / tRC 124: sem ganho.

Diferença para a s6200_v0: tRAS=80 (v0: auto); tRC=124 (v0: auto)
- bench (live): **MEDIDO**; leitura 82.3, escrita 83.7 GB/s, latência 70.8 ns; picos DIMM 34.0 °C, Tctl 49.25 °C
- quick (live): **sem veredito (interrompido)**; picos DIMM 46.5 °C, Tctl 87.0 °C

## s28-tras64
tRAS 64 / tRC 108: NÃO DÁ POST (precisou Clear CMOS).

Diferença para a s6200_v0: tRAS=64 (v0: auto); tRC=108 (v0: auto)

## s29-tccd
tCCD_L 14: leitura igual; sem teste de estabilidade.

Diferença para a s6200_v0: tCCD_L=14 (v0: auto)
- bench (live): **MEDIDO**; leitura 82.8, escrita 84.3 GB/s, latência 70.1 ns; picos DIMM 34.25 °C, Tctl 49.375 °C

## s30-bsm
BankSwap Disabled: muito pior.

Diferença para a s6200_v0: BankSwapMode=Disabled (v0: Swap CPU)
- bench (live): **MEDIDO**; leitura 79.4, escrita 58.1 GB/s, latência 70.3 ns; picos DIMM 34.25 °C, Tctl 49.125 °C
