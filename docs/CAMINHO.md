# Caminho da campanha

_Gerado por `./bin/am5 caminho` (roda em todo `sync`). Não edite à mão._

## Recomeçar do zero

BIOS 1.A93. Na BIOS: **F6** (padrões de fábrica), depois ajuste cada linha abaixo e salve com F10.
Com o pendrive, o perfil OC exportado está em `runs/<label>/usb/`.

Melhor aprovado: **s9-10min-semfan**, 75.3 GB/s de leitura, aprovado no `quick`.

| Opção (nome no mapa da BIOS) | Padrão | Valor |
|---|---|---|
| Kernel DMA Protection Indicator | Enabled | **Auto** |
| PCIe ARI Support | Auto | **Enabled** |
| PCIe ARI Enumeration | Auto | **Enable** |
| Address Hash Bank | Auto | **Disabled** |
| Address Hash CS | Auto | **Disabled** |
| BankSwapMode | Auto | **Swap CPU** |
| Memory Context Restore | Auto | **Enabled** |
| Power Supply Idle Control | Auto | **Typical Current Idle** |
| DDR Training Runtime Reduction | Enabled | **Disabled** |
| Adjusted DRAM Frequency Value | 4800 | **6200** |
| AMD EXPO | Disabled | **Profile 1** |
| Restore after AC Power Loss | Power off | **Power On** |
| SR-IOV Support | Disabled | **Enabled** |
| CPU NB/SoC Voltage | 0 | **12500** |
| CPU VDDIO Voltage(OC) | 0 | **1350** |
| CPU NB/SoC Voltage | Auto | **Override Mode** |
| Override CPU NB/SoC Voltage | 0 | **12500** |
| SoC Voltage | 0 | **1300** |
| SoC/Uncore OC Mode | Auto | **Enabled** |
| Power Supply Idle Control | Auto | **Typical Current Idle** |
| FCLK Frequency | Auto | **2133** |
| FCLK Frequency | Auto | **2000** |
| UCLK DIV1 MODE | Auto | **UCLK=MEMCLK** |
| UCLK DIV1 MODE | Auto | **UCLK=MEMCLK** |
| DRAM Speed | Auto | **6200** |
| tWR | 0 | **60** |
| tRFC1 | 0 | **1270** |
| tRFC2 | 0 | **681** |
| tRFCSB | 0 | **588** |
| tREFI | 0 | **32767** |
| tRTP | 0 | **12** |
| tRRDL | 0 | **10** |
| tRRDS | 0 | **4** |
| tFAW | 0 | **28** |
| tWTRL | 0 | **28** |
| tWTRS | 0 | **5** |
| DRAM Speed | Auto | **6000** |
| tCL | 0 | **34** |
| tRCD | 0 | **44** |
| tRCDWR | 0 | **44** |
| tRCDRD | 0 | **44** |
| tRP | 0 | **44** |
| tRAS | 0 | **96** |
| tRC | 0 | **140** |
| tWR | 0 | **90** |
| tRFC1 | 0 | **1228** |
| tRFC2 | 0 | **659** |
| tRFCSB | 0 | **569** |
| tRDRDSC | 0 | **1** |
| tWRWRSC | 0 | **1** |
| Processor ODT impedance Pull Up p0 | Auto | **29** |
| Dram ODT Impedance RTT_NOM_WR P0 | Auto | **RZQ/6 (40)** |
| Dram ODT Impedance RTT_NOM_RD P0 | Auto | **RZQ/6 (40)** |
| Dram DQ drive strengths Pull Up P0 | Auto | **48 ohm** |
| Nitro RX Data | Auto | **2** |
| Nitro TX Data | Auto | **3** |
| Nitro Control Line | Auto | **1** |
| RX2D_TrainOpt | Auto | **Manual** |
| RX2D Voltage Step Size (2^n) | 1 DAC steps per loop | **4 DAC steps per loop** |
| TX2D_TrainOpt | Auto | **Manual** |
| TX2D Voltage Step Size (2^n) | 1 DAC steps per loop, Disable TX DFE per bit offset training | **4 DAC steps per loop, Disable TX DFE per bit offset training** |
| RX DFE Taps | Auto | **2 Tap** |
| TX DFE Taps | Auto | **2 Tap** |
| Power Down Enable | Auto | **Enabled** |
| High-Efficiency Mode | Auto | **Enabled** |
| Memory Timing Preset | Auto | **Balance** |
| Address Hash Bank | Auto | **Disabled** |
| Address Hash CS | Auto | **Disabled** |
| BankSwapMode | Auto | **Swap CPU** |
| EXPO | Disabled | **Profile 1** |
| IOMMU | Compatible Mode | **Enabled** |
| PCIe ARI Support | Auto | **Enabled** |
| PCIe ARI Enumeration | Auto | **Enabled** |
| Global VDDG CCD Voltage | 0 | **950** |
| Global VDDG IOD Voltage | 0 | **950** |
| VDDP Voltage Adjust | 0 | **1050** |
| DRAM Voltage | 0 | **1350** |
| DRAM VDDQ Voltage | 0 | **1350** |
| DRAM VPP Voltage | 0 | **1850** |

## Trilha

| Quando | Evento | Detalhe |
|---|---|---|
| 2026-12-10 22:09 | voltou | uptime=32502, limpo=True, erros_kernel=0 |
| 2026-12-10 22:11 | voltou | uptime=32655, limpo=True, erros_kernel=0 |
| 2026-12-10 22:33 | voltou | uptime=18, limpo=True, erros_kernel=0, boot_id=c8eb63bc-4da6-4c17-abad-a39d39662b75 |
| 2026-12-10 22:54 | campanha | acao=begin |
| 2026-12-10 22:54 | nota | campanha iniciada com 'pode começar' do humano. Kernel -33 (historico no -30). CMOS limpo manualmente antes (RAM 5600). Sem backup da VM 111 (decisao do humano). Ventoinha DIMM: modo normal. agy logado. Botao de energia/Clear CMOS: humano. |
| 2026-12-10 23:15 | plano **s0-fabrica** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle. Por quê: Plano 0a: F6 (padrao de fabrica, JEDEC) como chao e referencia de banda; os 6 itens de plataforma sao restaurados porque o F6 os desfaz e o host precisa deles (nao e tuning de RAM). |
| 2026-12-10 23:26 | nota | 0a: F6 (Load Optimized Defaults) confirmado na BIOS. bios-ui.json: tipos.bios corrigido (OCR le logo como 'msi / BIOS x<'). |
| 2026-12-10 23:42 | nota | CUIDADO BIOS: Esc na tela principal abre 'Discard Changes and Exit' com foco em Ok; nunca mandar esc esc cego. Sai com left (Cancel) + enter. Popup de opcoes: OCR perde a linha destacada (rosa). |
| 2026-12-10 23:47 | nota | 0a s0-fabrica: 6 itens de plataforma aplicados e conferidos no F10 (SR-IOV, Restore AC, PS Idle, IOMMU, ARI Support, ARI Enum). F10 mostra 7a mudanca fora da proposta: Secure Boot [Disabled]->[Enabled] (efeito do F6). NAO salvei; Secure Boot e proibido pra mim; aguardando humano. BIOS aberta em Adva |
| 2026-12-10 23:57 | nota | Humano autorizou (opcao 2): deixar Secure Boot=Disabled neste plano 0a (F6 o ligou). Unica excecao. |
| 2026-12-10 23:59 | nota | 0a: F10 conferido por foto: 6 itens = proposta (revisar DIVERGE foi OCR truncado). Secure Boot Disabled com autorizacao do humano. Salvando. |
| 2026-12-11 00:15 | nota | Humano: nao fazer Memtest 15min a cada ajuste; bench rapido primeiro. 0a (fabrica/JEDEC 5600) = pulei Memtest. Codex (runs/s0-fabrica/aux-plano-otimizado-codex.md): boot do PVE ja grava no rpool sem espelho; risco real so p/ RAM nova/agressiva. |
| 2026-12-11 00:18 | nota | Humano APROVOU o laco mais curto (sem Memtest em retorno a base/nao-RAM; Memtest 3-5 min antes do PVE so p/ RAM nova/agressiva; bench em 2 etapas; Memtest 15 + quick so apos ganho). Registrado em aprendizado/campanha-licoes. |
| 2026-12-11 00:32 | nota | Memtest86+ v7.20 do 0a: 28 min, Errors 0, 1a passada ~44%. Teclas do KVM (Esc, ate com hold 1,5 s) NAO chegam ao Memtest: nao sai; precisa botao reset/teclado fisico do humano. Licao: Memtest nao recebe teclado do One-KVM. |
| 2026-12-11 00:43 | voltou | uptime=21, limpo=True, erros_kernel=0, boot_id=d73e2057-4184-4b7c-a1fb-5c5c5e44842e |
| 2026-12-11 00:43 | conferencia | label=s0-fabrica, faltou=False, extras=2, ram_mts=['5600'] |
| 2026-12-11 00:44 | nota | 0a verify: 6 OK. EXTRA explicados = efeito do F6 vs base padrao-1: Power Button Override 4s->10s (so tempo do botao) e DDR Training Runtime Reduction Enabled->Auto (so tempo de treino no boot). Sem efeito em banda. Memtest 0a: 30+ min Errors 0 (nao reiniciado; humano resetou). Boot -33, RAM 5600, rp |
| 2026-12-11 00:50 | bench s0-fabrica: **MEDIDO** | leitura 60.2 GB/s;  |
| 2026-12-11 00:50 | nota | 0a s0-fabrica bench (kernel -33, JEDEC 5600, Secure Boot off): leitura 60.2 GB/s (60.1..60.3), escrita 63.4, CCD0/1 57.5/57.5, lat 96.3/101.4 ns, DIMM pico 40C. Referencia de banda de fabrica. |
| 2026-12-11 00:51 | nota | Teste usbinit=3 NAO feito: perdi a janela de 5 s do GRUB (esperar+OCR lento); Memtest subiu sozinho e o host ficou preso no Memtest (precisa reset do humano). Proximo: no GRUB, spam de down/up em pares ANTES de ler a tela (para parar o timer), depois e. Bench 0a registrado: leitura 60.2 GB/s. |
| 2026-12-11 00:57 | nota | Humano: Esc clicado no terminal web do One-KVM FUNCIONOU no Memtest (2a vez); na 1a vez nao. Meu Esc via MCP/API nao funcionou aos 28 min. Hipoteses: momento (cedo vs tarde) ou jeito de enviar. Teste: Esc via MCP logo no inicio do Memtest. |
| 2026-12-11 01:00 | nota | Memtest saiu sozinho ~1,5 min apos o inicio (causa desconhecida; meu Esc MCP falhou com HID offline). hid.online=false durante o Memtest, true no PVE. Proximo teste: so enviar Esc quando hid.online voltar a true. |
| 2026-12-11 01:02 | nota | Memtest saiu de novo em <40 s apos meu Esc MCP com erro de HID (2/2). Controle: subir Memtest SEM mandar tecla e ver se sai sozinho. |
| 2026-12-11 01:13 | nota | Saida remota do Memtest: Esc via MCP (one_kvm_execute_actions keypress esc) retorna erro HID eshutdown mas o Memtest sai/reinicia em <40 s e o host volta ao PVE (3/3; sem tecla, o Memtest fica >4 min = controle). Com HID reportando sucesso (aos 28 min) nao saiu. Usar: enviar esc cedo; ignorar o erro |
| 2026-12-11 01:21 | nota | Advisor: testar caminho de FALHA do Memtest: Esc MCP + esperar bios --del (deve cair na BIOS, nao no PVE) antes do 0b. |
| 2026-12-11 01:22 | nota | Caminho de FALHA do Memtest validado (advisor): Esc via MCP (erro HID eshutdown, esperado) + 'tools/bios.py esperar bios --del --timeout 300' => cai na BIOS em ~28 s, sem subir o PVE. Regra: em FALHOU/TRAVOU usar essa sequencia. |
| 2026-12-11 01:22 | plano **s0-expo** (base s0-fabrica) | AMD EXPO=Profile 1, CPU NB/SoC Voltage=1200. Por quê: 0b: EXPO Profile 1 (6000 CL34-44-44-96, 1,35 V) a partir da fabrica JEDEC; SoC fixado em 1200 mV porque em Auto a MSI passa de 1,25 V com EXPO. Ganho esperado: banda de leitura acima de 60,2 GB/s pela frequencia 6000 vs 5600. FCLK/UCLK em Auto (a placa deve escolher ~2000 / 1:1); 1a testa 2133. |
| 2026-12-11 01:26 | nota | 0b s0-expo: F10 conferido por foto = EXPO Enabled (Profile1 DDR5 6000 34-44-44-96 1.350V), CPU NB/SoC Voltage Auto->Override Mode (modo, mesma opcao da allowlist) e Override CPU NB/SoC Voltage 1.2000 V. Sem Secure Boot/VPP. Salvando; depois Memtest 4 min pelo GRUB (esc p/ parar timer, down down ente |
| 2026-12-11 01:32 | conferencia | label=s0-expo, faltou=True, extras=45, ram_mts=['6000'] |
| 2026-12-11 01:32 | nota | 0b s0-expo: PVE subiu sem Memtest (down+enter no GRUB cairam no PVE; erro meu). verify: RAM 6000 MT/s, kernel 0 erros, rpool ONLINE 0 erros. EXTRA = efeitos do EXPO (VDDG CCD/IOD 950, VDDP 950, DRAM/VDDQ 1350, VPP 1850 automatico, Nitro/DFE/Power Down Enabled). Nada digitado por mim alem de SoC 1.20 |
| 2026-12-11 01:37 | bench s0-expo: **MEDIDO** | leitura 65.2 GB/s;  |
| 2026-12-11 01:37 | nota | 0b s0-expo bench: leitura 65.2 GB/s (+8.3% vs fabrica 60.2), escrita 69.5, lat 87.2/91.7 ns, DIMM pico 39.5C. Ganho > 1% com faixas separadas -> Memtest 15 min + quick. |
| 2026-12-11 01:54 | voltou | uptime=23, limpo=True, erros_kernel=0, boot_id=40691938-6cc7-4012-a319-9d3a63d5cbca |
| 2026-12-11 01:54 | nota | 0b s0-expo Memtest 15 min: PASSOU, 0 erros (6000 MT/s). Saida: Esc MCP (erro HID esperado) ok. Boot seguinte: 6000, 0 erros kernel/ZFS, DIMM 51.5C. Rodando quick. |
| 2026-12-11 02:04 | quick s0-expo: **FALHOU** | leitura 65.3 GB/s; suite morreu sem resultado (reboot ou kill) |
| 2026-12-11 02:05 | nota | 0b s0-expo quick #1: FALHOU 'suite morreu sem resultado' apos stressng-vm PASSOU (122 s). Sem reboot (mesmo boot_id), 0 erros kernel/ZFS, DIMM pico 52.75C, load 19 no pos (carga ainda rodando) -> suspeita de orquestrador/conexao, nao RAM. Repetindo quick uma vez. |
| 2026-12-11 02:09 | nota | Auditoria Codex do bench (runs/s0-expo/auditoria-bench-codex.md): quick #1 de s0-expo = ERRO inconclusivo, nao RAM. Cliente deu 'morreu' apos 3 consultas systemd sem 'active' (bin/am5:214, am5-hostctl:95) estando no 2o stressng-vm (600 s); mesmo boot, 0 erros. Nao bisseccionar. bin/ e host/ sao do h |
| 2026-12-11 02:13 | nota | Auditoria agy (runs/s0-expo/auditoria-bench-agy.md): quick #1 morreu no ram(600) (~126 s) antes do VT3; load 19 = decaimento, sem SSH. Hipotese: OOM do cgroup do CT 9501 (104 GiB, swap 0, stress 100 GiB) + run_bench.py sem SIGTERM + --collect apaga Result; KERR ignora OOM. Discorda de reclassificar  |
| 2026-12-11 02:16 | quick s0-expo: **FALHOU** | leitura 65.3 GB/s; suite morreu sem resultado (reboot ou kill) |
| 2026-12-11 02:16 | nota | 0b s0-expo quick #2 (--repetir): FALHOU de novo no mesmo ponto (apos 2o stressng-vm 600 s), mesmo boot, 0 erros kernel/ZFS, leitura 65.3 GB/s estavel. Reproduzivel na mesma fase -> suspeita de OOM do CT/runner (agy), nao RAM aleatoria; sem prova (dmesg/cgroup nao lidos: SSH direto negado). Nao bisse |
| 2026-12-11 03:20 | nota | 0b s0-expo: CAUSA dos 2 quick FALHOU = OOM do CT 9501, provada: journal am5-bench 'killed by the OOM killer / Failed with result oom-kill' 02:03:43 e 02:15:42 (~2 min no stress-ng 600 s --vm-bytes 100G); memory.events oom_kill 2; CT ~104 GiB vs 100 GiB de stress. NAO e RAM (0 erros stress-ng --verif |
| 2026-12-11 03:28 | nota | AUTORIZACAO DO HUMANO (11/12, foi dormir): decisoes criticas = consultar Codex e agy, chegar a consenso e executar. Item realmente bloqueante: deixar em HOLD e executar outro plano. Continuam valendo CLAUDE.md e data/limits.json (consenso dos auxiliares nao amplia limite). Qualquer erro novo de ZFS  |
| 2026-12-11 03:41 | quick s0-expo: **PASSOU** | leitura 65.3 GB/s;  |
| 2026-12-11 03:42 | nota | 0b s0-expo quick (--mem-gb 90): PASSOU (stress-ng 600 s + VT3). Leitura 65.3 GB/s (+8.5% vs fabrica), DIMM pico 58.75C no VT3 (perto do corte 60C). s0-expo = BASE APROVADA. Consenso Codex+agy: proximo plano s1-timings = UCLK=MEMCLK, High-Efficiency Mode=Enabled, Balance, tREFI 32767, Power Down Disa |
| 2026-12-11 03:42 | plano **s1-timings** (base s0-expo) | UCLK DIV1 MODE=UCLK=MEMCLK, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tREFI=32767, Power Down Enable=Disabled, Memory Context Restore=Disabled. Por quê: Consenso Codex+agy 11/12: 1b antes do FCLK (historico: FCLK 2200 com timings Auto empata 65.3; Balance+tREFI levou a 74-76). Memtest 4 min antes do PVE; F10: tRFC>=1228/659/569, V<=1400 mV, SoC 1200; interromper DIMM>=60C. |
| 2026-12-11 03:59 | nota | s1-timings: F10 conferido por foto = UCLK=MEMCLK, High-Efficiency Enabled, Preset Balance, MCR Disabled, tREFI 32767, Power Down Disabled + efeitos do Balance (tWR 60, tRTP 12, tRRDL 10, tRRDS 4, tFAW 28, tWTRL 28, tWTRS 5). Sem tRFC/tensao/SecureBoot. Salvando; Memtest 4 min antes do PVE. Licao: bi |
| 2026-12-11 04:07 | voltou | uptime=23, limpo=True, erros_kernel=0, boot_id=37b8e867-caa0-4af3-a025-b95c00dca81b |
| 2026-12-11 04:08 | conferencia | label=s1-timings, faltou=False, extras=10, ram_mts=['6000'] |
| 2026-12-11 04:08 | nota | s1-timings: Memtest 4 min PASSOU (0 erros, DDR5-6000). PVE: 6000, 0 erros kernel/ZFS, DIMM 42C. verify: 6 OK; EXTRA = efeitos do Balance (tWR60 tRTP12 tRRDL10 tRRDS4 tFAW28 tWTRL28 tWTRS5; Address Hash Bank/CS Disabled; BankSwapMode Swap APU). Rodando bench. |
| 2026-12-11 04:11 | bench s1-timings: **MEDIDO** | leitura 72.3 GB/s;  |
| 2026-12-11 04:11 | nota | s1-timings bench: leitura 72.3 GB/s (+10.7% vs s0-expo 65.3; +20% vs fabrica 60.2), escrita 76.7, lat 75.1/79.8 ns, DIMM pico 40.5C. Ganho -> Memtest 15 min + quick --mem-gb 90. |
| 2026-12-11 04:22 | nota | RECUPERACAO: apos 'reboot-os --memtest' (config s1-timings salva, que bootou ok antes em 76 s) a tela fica PRETA e SSH sem resposta >10 min. KVM: video streaming, HID offline, ATX nao ligado. Seguindo am5-recovery: espero 15 min contados; sem ATX nao ha como religar daqui -> se nao voltar, humano (b |
| 2026-12-11 04:34 | nota | CONSENSO Codex+agy (travamento no reboot a quente do s1-timings; host fora, sem ATX): causa provavel = retreino completo a cada reboot com MCR=Disabled+Power Down=Disabled. Quando o host voltar: base s0-expo e plano s1b-mcrauto = UCLK=MEMCLK, HEM=Enabled, Balance, tREFI=32767, MCR e Power Down em Au |
| 2026-12-11 05:28 | nota | HOLD: host sem contato (No route to host) e tela preta ha >1h30 apos reboot-os --memtest com s1-timings. wait-up --timeout 3600 esgotou. Sem ATX/MAC (WOL) nao ha acao remota. Precisa do humano: botao power/reset (ou desligar 10 s + cortar AC 10 s) e, se a tela continuar preta, Clear CMOS; anotar cod |
| 2026-12-11 12:08 | nota | HOST VOLTOU apos Clear CMOS (humano): BIOS 1.A93 em padrao de fabrica (RAM 5600), 0 erros kernel, rpool ONLINE 0 erros. Proximo: reaplicar base s0-expo + s1b-mcrauto, 3x reboot-os. |
| 2026-12-11 12:09 | plano **s1b-mcrauto** (base s0-expo) | AMD EXPO=Profile 1, CPU NB/SoC Voltage=1200, UCLK DIV1 MODE=UCLK=MEMCLK, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tREFI=32767. Por quê: Pos Clear CMOS. s1-timings travou no reboot a quente (MCR=Disabled+PowerDown=Disabled forcam retreino total). Mesmo ganho esperado com MCR e Power Down em Auto. Consenso Codex+agy. |
| 2026-12-11 12:19 | conferencia | label=s1b-mcrauto, faltou=True, extras=19, ram_mts=['6000'] |
| 2026-12-11 12:19 | nota | s1b-mcrauto aplicado apos Clear CMOS (EXPO, UCLK=MEMCLK, HEM, Balance, tREFI 32767, SoC 1.200 override; MCR e Power Down em Auto) + Restore after AC Power Loss=Power On. F10 conferido. Boot ok em 6000, 0 erros kernel/ZFS. Faltou Memtest antes do 1o boot (GRUB perdido); proximo: 3x reboot-os. Platafo |
| 2026-12-11 12:20 | voltou | uptime=25, limpo=True, erros_kernel=0, boot_id=b88536b3-da12-4645-90d5-ecf50249b9ae |
| 2026-12-11 12:22 | voltou | uptime=23, limpo=True, erros_kernel=0, boot_id=19d4a4ef-d4b4-4d18-837f-a08faab74a85 |
| 2026-12-11 12:23 | voltou | uptime=16, limpo=True, erros_kernel=0, boot_id=886e7010-6bac-4fc4-8f67-0faa753b4b84 |
| 2026-12-11 12:23 | nota | s1b-mcrauto: 3/3 reboot-os OK (boot_id novo, 6000 MT/s, 0 erros kernel/ZFS). Hipotese MCR/PowerDown=Disabled confirmada como causa do travamento. Proximo: reboot-os --memtest + Memtest 15 min + quick --mem-gb 90 + bench. |
| 2026-12-11 12:32 | nota | ANOMALIA: reboot-os --memtest (09:23) -> tela mostrou 'Loading initial ramdisk' do PVE (nao Memtest) e o host so voltou num boot novo as 09:31 (~7 min parado, reiniciou sozinho, sem humano). prev-boot do boot anterior limpo, 0 erros. Os 3 reboot-os simples passaram. Repetindo o Memtest uma vez. |
| 2026-12-11 12:59 | nota | s1b-mcrauto Memtest 15:43 min, 0 erros, IMC DDR5-6000 CAS 34-44-44-96. Proximo: quick --mem-gb 90 + bench. |
| 2026-12-11 13:18 | nota | HOLD leve: Memtest s1b-mcrauto rodando >45 min com 0 erros (IMC DDR5-6000 34-44-44-96), mas o Esc/F1 pelo KVM nao chega ao Memtest (HID online, sem efeito; tentei hold 60-2000 ms, click antes, repeticoes). Sem ATX nao saio. Precisa do humano: botao RESET/power no host (ou 'Esc' num teclado fisico).  |
| 2026-12-11 15:41 | conferencia | label=s1b-mcrauto, faltou=True, extras=19, ram_mts=['6000'] |
| 2026-12-11 15:42 | nota | Host voltou (uptime ~15min, 6000 MT/s, ZFS 0 erros, kernel 0). Perfil s1b-mcrauto ativo (UCLK/HEM/Balance/tREFI OK; EXPO/SoC FALTOU no diff por serem base, RAM 6000 confirma). Rodando quick --mem-gb 90. |
| 2026-12-11 16:16 | quick s1b-mcrauto: **TERMICO** | leitura 72.2 GB/s; stressng-vm: DIMM 60.0C |
| 2026-12-11 16:16 | nota | s1b-mcrauto quick: bench 72.2 GB/s leitura (escrita 76.6, lat 75.0/79.7) = igual ao s1-timings (72.3), +10.6% vs s0-expo. Mas veto TERMICO no stress-ng-vm: DIMM 60.0C (limite 60; s0-expo pico 58.75), tctl 93.75, CCD1 95. Estavel ate ali, sem erro kernel/ZFS. Decidir: quick nao fecha por termica da D |
| 2026-12-11 16:28 | nota | Consenso codex+agy: TERMICO e inconclusivo, nao aprova base. Repetindo quick s1b --mem-gb 90 em partida fria (DIMM 37.75C). Se vetar de novo: tREFI 24576/Auto (s1c) ou humano reforca ventilacao. |
| 2026-12-11 16:43 | quick s1b-mcrauto: **TERMICO** | leitura 72.3 GB/s; stressng-vm: DIMM 60.0C |
| 2026-12-11 16:44 | nota | s1b-mcrauto quick repetido em partida fria (DIMM 37.75C): de novo TERMICO, DIMM 60.0C no stressng-vm (largou a 47.75C na medicao). Bench 72.3 GB/s (+10.7% vs s0-expo), sem erro kernel/ZFS. Conclusao: nao e partida quente; a carga em 72 GB/s aquece a DIMM ~1.3C+ acima do s0-expo (58.75). Config nao r |
| 2026-12-11 16:45 | nota | HOLD termico s1b-mcrauto (melhor medido 72.3 GB/s, nao aprovado). Sem fan na allow-list. Agendado quick de madrugada (06:00 UTC, DIMM<=36C) via /root/quick-noite.sh. Desbloqueios humanos: ventilacao DIMM, decisao sobre limite 60C, token/URL/entity HA (para sair do Memtest antes de planos de RAM novo |
| 2026-12-11 21:00 | conferencia | label=s1b-mcrauto, faltou=True, extras=19, ram_mts=['6000'] |
| 2026-12-11 21:00 | nota | Host religado pelo humano (uptime ~1min), perfil s1b-mcrauto persistiu (6000 MT/s, UCLK/HEM/Balance/tREFI OK), kernel 0 erros, rpool ONLINE 0 erros. quick nao repetido: ja vetou TERMICO 2x (60.0C, partida fria); aguardando decisao do humano sobre limite 60C/ventilacao. |
| 2026-12-11 21:12 | nota | HUMANO autorizou limite DIMM ate 70C ('Vamos ate 70'). DIMM_MAX 60->70 em /opt/bench/bin/run_bench.py (CT) e ct/run_bench.py. TCTL_MAX 95.5 mantido (nao autorizado). Repetindo quick s1b-mcrauto --mem-gb 90. |
| 2026-12-11 21:15 | nota | Dica do humano: a ventoinha do processador fica perto da memoria; pode ajudar a baixar a temperatura da DIMM. Teste futuro (nao mexer agora). Codex sugere s2 = Tighter + FCLK 2133 (ganho est. 1-3%, exige Memtest); aguardando agy. |
| 2026-12-11 21:29 | nota | Decisao (codex+agy divergem; advisor/Opus escolheu): s2 = so FCLK 2133 (interseccao). tREFI 65535 vetado (etapas.md exige DIMM<=50C). Tighter adiado (muda 10+ subtimings, sem ATX). s3 = Address Hash/BankSwap isolado, conferir valores em limits.json. tRDRDSCL depois. Pre-requisito: quick s1b PASSOU ( |
| 2026-12-11 21:33 | quick s1b-mcrauto: **PASSOU** | leitura 71.7 GB/s;  |
| 2026-12-11 21:33 | nota | s1b-mcrauto quick PASSOU (VT3 rodou): leitura 71.7 GB/s (faixa 71.5-71.8), escrita 75.9, lat 75.9/80.4; picos DIMM 59.25C, Tctl 92.75, CCD0 95.9. Memtest >1h 0 erros + 3/3 reboots + ZFS limpo. s1b-mcrauto APROVADO COMO BASE (substitui s0-expo). Proximo: s2-fclk (FCLK 2133). |
| 2026-12-11 21:33 | plano **s2-fclk** (base s1b-mcrauto) | FCLK Frequency=2133. Por quê: Etapa 1a: FCLK 2133 sobre s1b aprovado (consenso codex+agy+advisor). Esperado +0.5-1.2% total, mais por CCD. SoC 1.200V ja aplicado. |
| 2026-12-11 21:50 | nota | reboot-bios (21:33:40) -> host sem sinal e sem rede por 16+ min (>15 min da skill de recuperacao). s2-fclk NAO aplicado; BIOS deve estar no s1b aprovado. Pedido ao humano: checar host/LED/power. Revisao dos limites publicada (runs/s1b-mcrauto/revisao-limites.md). |
| 2026-12-11 23:01 | conferencia | label=s1b-mcrauto, faltou=True, extras=19, ram_mts=['6000'] |
| 2026-12-11 23:01 | nota | Host voltou apos power cycle do humano (uptime 33s). Travou no POST (LED debug E0/L0, nao confirmado) apos reboot-bios a quente com s1b aprovado, sem mudar nada. s1b intacto: 6000 MT/s, UCLK/HEM/Balance/tREFI OK, kernel 0 erros, rpool ONLINE 0 erros. 2a vez que reboot a quente com MCR/PD=Auto trava  |
| 2026-12-11 23:01 | nota | Humano reiniciou o host (power cycle). Aplicando s2-fclk via reboot-bios --memtest, humano presente para reset se o Esc do Memtest falhar. |
| 2026-12-11 23:05 | nota | s2-fclk: F10 conferido (so FCLK Auto->2133MHz). Salvo; proximo boot = Memtest (--memtest). |
| 2026-12-11 23:11 | nota | s2-fclk Memtest 4:08 min, 0 erros, IMC DDR5-6000 34-44-44-96 com FCLK 2133. Esc via KVM falhou: o MCP devolve 'HID error [otg] ... Cannot send after transport endpoint shutdown (os error 108)': o gadget USB HID do One-KVM cai quando o Memtest reinicializa o USB do host. E a causa de o Esc nunca cheg |
| 2026-12-11 23:12 | conferencia | label=s2-fclk, faltou=False, extras=0, ram_mts=['6000'] |
| 2026-12-11 23:12 | nota | Host voltou apos reset humano; s2-fclk aplicado (FCLK 2133 OK), 6000 MT/s, kernel 0, rpool 0 erros. Rodando bench. |
| 2026-12-11 23:16 | bench s2-fclk: **MEDIDO** | leitura 72.8 GB/s;  |
| 2026-12-11 23:17 | nota | s2-fclk bench MEDIDO: leitura 72.8 GB/s (72.7-72.9), CCD0/1 65.3/65.2 (+6.2% vs s1b), lat 74.0/79.2, escrita 76.6; DIMM pico 40.25, Tctl 56. Ganho total +0.7..1.5% (<73.1 do criterio). Rodando quick --mem-gb 90 para validar estabilidade. |
| 2026-12-11 23:25 | nota | Humano informa: ja chegou a FCLK 2200 com estabilidade neste host (limits.json permite ate 2200). Plano: apos quick do s2-fclk (2133), testar s3-fclk2200 (so FCLK=2200). |
| 2026-12-11 23:38 | quick s2-fclk: **PASSOU** | leitura 72.9 GB/s;  |
| 2026-12-11 23:39 | nota | s2-fclk quick PASSOU (VT3): leitura 72.9 GB/s (72.9-73.1), escrita 76.7, CCD0/1 65.3/65.3, lat 74.6/78.8; picos DIMM 59.5C, Tctl 94.25. Base provisoria = s2-fclk (Memtest 4 min 0 erros; 15 min pendente, exige reset humano). Proximo: s3-fclk2200. |
| 2026-12-11 23:39 | plano **s3-fclk2200** (base s2-fclk) | FCLK Frequency=2200. Por quê: Humano ja rodou FCLK 2200 estavel; limits.json permite. Sobe o fabric de 2133 para 2200 sobre a base s2-fclk. |
| 2026-12-11 23:49 | nota | 2o travamento no POST em reboot-bios logo apos um quick (memoria quente): 1o apos quick s1b (21:33), 2o apos quick s2 (23:40). Boot a frio apos power cycle sempre ok. Hipotese: reboot a quente com DRAM quente + MCR Auto. Mitigacao: esfriar o host alguns minutos antes de reboot-bios. s3-fclk2200 aind |
| 2026-12-12 00:19 | conferencia | label=s2-fclk, faltou=False, extras=0, ram_mts=['6000'] |
| 2026-12-12 00:29 | nota | KVM: HID [otg] ESHUTDOWN; UDC fc000000.usb state=not attached (host nao enxerga o USB do KVM). Humano autorizou reiniciar: restart one-kvm e unbind/bind do dwc3 nao resolveram. Host parado na BIOS (Advanced, System Status). Pedido: reencaixar o cabo USB do orange no host (ou outra porta). s3-fclk220 |
| 2026-12-12 00:39 | nota | Humano trocou cabo USB do KVM e reiniciou o host (estava na BIOS, FCLK 2133 salvo, memtest flag ainda marcada). Apos o reboot: tela preta com cursor '_' no canto, sem rede, UDC ainda 'not attached'. Hipoteses: Memtest serial console ou travada cedo no kernel. Aguardando humano olhar o host/power cyc |
| 2026-12-12 00:40 | nota | Foto do humano: LED de debug do host = 59 (hang no POST apos reboot do host que estava na BIOS com FCLK 2133 salvo; 3o travamento de POST: antes E0/L0). Pedido: power off 10s/30s e ligar; se repetir 59 2x -> Clear CMOS + refazer s2-fclk. |
| 2026-12-12 00:42 | conferencia | label=s2-fclk, faltou=False, extras=0, ram_mts=['6000'] |
| 2026-12-12 00:42 | nota | Host voltou (PVE) apos power cycle humano: s2-fclk intacto (FCLK 2133, 6000 MT/s, 0 erros, rpool 0). USB do KVM segue not attached (cabo novo nao resolveu) -> sem teclado/BIOS por ora. Rodando full s2-fclk --mem-gb 90 (sem BIOS) para validar a base. |
| 2026-12-12 00:55 | nota | Diagnostico KVM: typec port0 do orange com data_role=[host] power_role=[source] (preferred_role=source, nao muda por sysfs); UDC not attached. Provavel causa: cabo novo USB-C<->C. Pedido ao humano: usar cabo USB-A (host) <-> USB-C (orange), de dados. |
| 2026-12-12 00:58 | nota | Orange Pi 5: gadget HID so funciona na porta USB-C (typec port0); sem port0-partner = cabo nao esta nessa porta. Humano disse que o cabo esta na 'porta usb do meio' (USB-A, so host). Pedido: voltar para USB-C com cabo A(host)<->C(orange). |
| 2026-12-12 01:02 | nota | KVM RESOLVIDO: 'echo sink > /sys/class/typec/port0/port_type' (conselho do codex) -> UDC 'configured', HID ok. Persistido via /etc/systemd/system/typec-sink.service (Before=one-kvm). Causa: a porta USB-C do orange ficava dual/source sem parceiro; forcar sink faz ela ser device. full s2-fclk segue ro |
| 2026-12-12 01:34 | nota | HUMANO mandou abortar o full s2-fclk e ir para DRAM 6200 (regride se falhar). Full abortado (am5-bench parado). Plano s4-6200: DRAM Speed 6200 + tRFC1/2/SB 1270/681/588 (etapas.md Etapa 3), UCLK=MEMCLK ja. Risco registrado: 6200 ja falhou 2x no historico (1 com corrupcao ZFS); qualquer erro ZFS novo |
| 2026-12-12 01:34 | plano **s4-6200** (base s2-fclk) | DRAM Speed=6200, tRFC1=1270, tRFC2=681, tRFCSB=588. Por quê: Etapa 3 (humano mandou ir para 6200): DRAM 6200 UCLK=MEMCLK com tRFC mantendo os ns do EXPO. Se falhar: regredir (SoC 1250, depois 6000+hash/tRDRDSCL). |
| 2026-12-12 01:35 | nota | Diretriz do humano: SINTONIZAR o 6200, nao voltar a 6000 se falhar. Escada: SoC 1200->1250/VDDG; tRFC/tREFI; afrouxar tCL/tRCD/tRP; DRAM/VDDQ/VDDIO ate 1400 (DIMM<50C); depois hash/tRDRDSCL/FCLK 2200. So paro em erro de ZFS ou escada esgotada. |
| 2026-12-12 01:44 | nota | s4-6200: F10 conferido (DRAM Speed Auto->6200; tRFC1/2/SB 1270/681/588). Salvo; proximo boot = Memtest. Humano presente. |
| 2026-12-12 01:51 | conferencia | label=s4-6200, faltou=False, extras=5, ram_mts=['6200'] |
| 2026-12-12 01:51 | nota | s4-6200: Memtest 4:12 min 0 erros (IMC DDR5-6200 34-44-44-96); Esc funcionou (HID agora estavel apos port_type=sink); PVE subiu em 6200 MT/s, kernel 0, rpool 0 erros. Rodando bench. |
| 2026-12-12 01:54 | bench s4-6200: **MEDIDO** | leitura 74.2 GB/s;  |
| 2026-12-12 01:55 | nota | s4-6200 bench MEDIDO: leitura 74.2 GB/s (faixa 72.9-74.4, outlier baixo), escrita 77.7 (+1.3%), triad +2.2%, CCD0/1 65.3/65.3 (teto de FCLK 2133), lat 73.8/78.2; DIMM pico 42.25. Rodando quick --mem-gb 90. |
| 2026-12-12 01:56 | quick s4-6200: **FALHOU** | leitura None GB/s; stressng-vm: erro de dados/computacao |
| 2026-12-12 01:57 | conferencia | label=s4-6200, faltou=False, extras=5, ram_mts=['6200'] |
| 2026-12-12 01:57 | nota | s4-6200 quick FALHOU: stress-ng vm detectou 20 bit errors em 17 s (DIMM 42C, tctl 77). Memtest 4 min tinha passado 0 erros. Kernel 0 erros, rpool ONLINE 0 erros. Escada (humano): degrau 1 = SoC 1200->1250 (s5-6200-soc1250). Scrub do rpool a fazer quando voltar a config estavel (nao com RAM instavel) |
| 2026-12-12 01:57 | plano **s5-soc1250** (base s4-6200) | CPU NB/SoC Voltage=1250. Por quê: 6200 falhou no stress-ng (20 bit errors em 17s, DIMM fria). Escada do humano, degrau 1: SoC 1200->1250 (teto da campanha) para UCLK 3100. |
| 2026-12-12 02:00 | nota | s5-soc1250: F10 conferido (so Override SoC 1.2000->1.2500 V). Salvo; Memtest a seguir. |
| 2026-12-12 02:06 | conferencia | label=s5-soc1250, faltou=True, extras=1, ram_mts=['6200'] |
| 2026-12-12 02:06 | nota | s5-soc1250: Memtest 4:05 min 0 erros a 6200; PVE subiu 6200 MT/s, SoC 1.250 V aplicado, kernel 0, rpool 0. Rodando quick --mem-gb 90. |
| 2026-12-12 02:29 | quick s5-soc1250: **PASSOU** | leitura 74.5 GB/s;  |
| 2026-12-12 02:29 | nota | s5-soc1250 quick PASSOU (VT3): 6200 MT/s, leitura 74.5 GB/s (74.5-74.7), escrita 78.1, CCD0/1 65.4/65.3, lat 73.3/78.0; picos DIMM 60.5C, Tctl 94.0, CCD1 95.6. SoC 1.250 V resolveu a falha do 6200. Base provisoria = s5-soc1250. Proximo: scrub do rpool e s6 = FCLK 2200 (CCD limitado por FCLK 2133). |
| 2026-12-12 02:33 | nota | scrub do rpool apos s5-soc1250: 0 erros, 0B reparados (23:33). ZFS integro. |
| 2026-12-12 02:33 | plano **s6-fclk2200** (base s5-soc1250) | FCLK Frequency=2200. Por quê: 6200 estavel (s5). Leitura por CCD travada em 65.3 GB/s = limite do FCLK 2133; 2200 sobe o teto para ~67.3. Humano ja rodou 2200 estavel. |
| 2026-12-12 02:43 | nota | reboot-bios --memtest (02:37 UTC) para aplicar s6-fclk2200: host sem sinal/sem rede 9+ min (4o hang de POST; 6200 + SoC 1250, warm reboot). Pedido de power cycle ao humano. |
| 2026-12-12 03:04 | plano **s6-hash** (base s5-soc1250) | Address Hash Bank=Enabled, Address Hash CS=Enabled. Por quê: Opus: leitura total depende da eficiencia DRAM, nao do FCLK (FCLK +6.7% -> +0.8..1.7% total; DRAM +3.3% -> +2.2%). Balance forcou Hash Disabled; reativar so muda mapeamento (sem tensao/calor). Auto nao esta em limits.json (so Enabled/Disabled). BankSwap fica em Swap APU. |
| 2026-12-12 03:05 | nota | Consulta pos-s5: Codex e agy (FCLK 2200 primeiro) vs Opus (Address Hash Enabled primeiro; FCLK so rende +0.3-0.6 total). Adotado Opus: s6-hash (Hash Bank/CS=Enabled). Regra de resfriamento antes de reboot registrada em campanha-licoes. Hang de POST pendente: aguardando power cycle humano. |
| 2026-12-12 03:23 | nota | Humano religou o host (~03:07 UTC); 15+ min sem sinal de video e sem rede. KVM USB configured. Aguardando codigo do LED/2o power cycle; plano B = Clear CMOS + refazer s5-soc1250. |
| 2026-12-12 03:31 | nota | LED de debug do host = 60/61 alternando (AMI: DXE core / NVRAM init, apos o treino de memoria; nao parece falha de RAM). 2o power cycle nao resolveu. Pedido: Clear CMOS. Depois refazer base s5-soc1250 (EXPO, SoC 1250, UCLK=MEMCLK, HEM, Balance, tREFI 32767, DRAM 6200, tRFC 1270/681/588, FCLK 2133) + |
| 2026-12-12 04:02 | nota | Clear CMOS feito pelo humano; host voltou (Memtest pendente -> Esc -> PVE) a 5600 MT/s, kernel 0, rpool 0. Refazendo base s5-soc1250 + itens de plataforma. |
| 2026-12-12 04:04 | plano **s7-rebase** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, CPU NB/SoC Voltage=1250, UCLK DIV1 MODE=UCLK=MEMCLK, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tREFI=32767, FCLK Frequency=2133, DRAM Speed=6200, tRFC1=1270, tRFC2=681, tRFCSB=588. Por quê: Clear CMOS (host travou em 60/61 no POST): refazer a base aprovada s5-soc1250 a partir do padrao + itens de plataforma. |
| 2026-12-12 04:56 | nota | s7-rebase: base s5-soc1250 refeita apos Clear CMOS (F10 conferido: 17 mudancas + subtimings do Balance; IOMMU Compatible Mode->Enabled corrigido). Salvo; Memtest 4 min a seguir. Pendente: checar Above4G/ReBAR/SVM/PCI_E1 e salvar perfil OC no pendrive (F9). |
| 2026-12-12 05:02 | nota | Perfil OC: Codex+agy concordam que o .ocb (binario, ID placa+BIOS, checksum) nao deve ser gerado offline; usar F9 por base aprovada (ROM + pendrive) e F8 apos Clear CMOS, conferindo F10. am5-hostctl monta o pendrive so leitura (sem usb push). |
| 2026-12-12 05:02 | conferencia | label=s7-rebase, faltou=True, extras=50, ram_mts=['6200'] |
| 2026-12-12 05:02 | nota | s7-rebase: host subiu direto no PVE a 6200 (reboot-bios sem --memtest); verify: EXTRA = efeitos EXPO/Balance conhecidos, kernel 0, rpool 0. Rodando quick --mem-gb 90 (base aprovada, laco curto). |
| 2026-12-12 05:22 | nota | Subagente: tools/bios.py (estado_bios, esc seguro, revisar F10 com rolagem e parser [de]->[para], aplicar --mapa, perfil-salvar/carregar), data/bios-ui.json, tools/test_bios_offline.py (38 ok, offline) e aprendizado/msi-mapa/SKILL.md criados. NAO testado no KVM: validar no proximo ciclo (tela/ler/se |
| 2026-12-12 05:23 | quick s7-rebase: **PASSOU** | leitura 74.6 GB/s;  |
| 2026-12-12 05:24 | nota | s7-rebase quick PASSOU (VT3): 6200 MT/s, leitura 74.6 GB/s (74.5-74.7), escrita 78.3, CCD0/1 65.3/65.3, lat 73.8/77.8; picos DIMM 59.75C, Tctl 94.0, CCD0 98.6C (runner so vigia Tctl). Base reconstituida = s5-soc1250. Proximo: esfriar DIMM<=41C, F9 salvar perfil, s6-hash. |
| 2026-12-12 05:27 | plano **s8-hash** (base s7-rebase) | Address Hash Bank=Enabled, Address Hash CS=Enabled. Por quê: Opus+Codex+agy: ordem pos-6200 = Hash primeiro (so mapeamento, sem tensao/calor). Base s7-rebase (inclui plataforma) para o verify nao dar EXTRA falso. BankSwap fica Swap APU. Esperado F10: so 2 linhas Disabled/Auto->Enabled. |
| 2026-12-12 05:27 | nota | Analise agy (proximo): Hash->BankSwap->full->tRDRDSCL->FCLK2200; CCD0 98.6C = alerta p/ full (subir ventoinha CPU antes); criterio de limite = 3 planos sem ganho >1% + full+endurance+scrub. Registrado s8-hash (base s7-rebase). Aguardando DIMM<=41C. |
| 2026-12-12 05:38 | nota | F9 (salvar perfil) na BIOS: 'No accessible partition detected' - BIOS nao enxerga particao FAT32 no pendrive; perfil nao salvo. Investigar (pendrive em uso pelo PVE / outra porta / formato). Seguindo s8-hash. |
| 2026-12-12 05:43 | nota | s8-hash: F10 conferido (somente Address Hash Bank e CS Auto->Enabled). Salvo; Memtest 4 min a seguir. Obs: Hash Bank/CS na base s7 estavam em Auto (o Balance so grava Disabled depois do boot). |
| 2026-12-12 05:57 | conferencia | label=s8-hash, faltou=False, extras=0, ram_mts=['6200'] |
| 2026-12-12 05:57 | conferencia | label=s8-hash, faltou=False, extras=0, ram_mts=['6200'] |
| 2026-12-12 05:58 | nota | s8-hash: Memtest 0 erros a 6200; verify OK Hash Bank/CS Enabled (AmdSetupRPL@373/374), 6200 MT/s, kernel 0, rpool 0. DIMM 48.5/47.5C no boot. HID do KVM caiu de novo apos Memtest (one-kvm reiniciado). Rodando quick. |
| 2026-12-12 06:19 | quick s8-hash: **PASSOU** | leitura 74.0 GB/s;  |
| 2026-12-12 12:48 | nota | s8-hash quick PASSOU: leitura 74.0 vs 74.6 do s7-rebase (-0.8%, abaixo do limiar de 1%; sem ganho). lat 73.9/78.2; DIMM pico 60.25, Tctl 93.6, CCD0 95.0. Hash Enabled nao ajuda: manter base s7-rebase (1o plano sem ganho). Proximo: BankSwapMode sobre s7. |
| 2026-12-12 12:53 | plano **s9-bankswap** (base s8-hash) | Address Hash Bank=Disabled, Address Hash CS=Disabled, BankSwapMode=Swap CPU. Por quê: s8 sem ganho (-0,8%): volta Hash ao valor efetivo do s7 (Disabled) e testa BankSwapMode Swap CPU; comparar com s7-rebase 74.6 |
| 2026-12-12 13:01 | nota | AUTORIZACAO do humano (12/12 ~13:00 UTC, chat): 'Sim, pode melhorar a curva da ventoinha' (curva da ventoinha da CPU, fora do limits.json). Aplicar na proxima ida a BIOS, antes do full: so aumentar rotacao, anotar curva original antes. |
| 2026-12-12 13:14 | conferencia | label=s9-bankswap, faltou=False, extras=0, ram_mts=['6200'] |
| 2026-12-12 13:14 | nota | s9-bankswap: Memtest 0 erros a 6200; verify OK (Hash Disabled, BankSwap Swap CPU). HID do KVM caiu de novo apos Memtest (one-kvm reiniciado; recorrente). Obs tools: 'revisar' fecha o dialogo F10 apos ler - reabrir com F10 antes de confirmar. Rodando quick. |
| 2026-12-12 13:35 | quick s9-bankswap: **PASSOU** | leitura 75.2 GB/s;  |
| 2026-12-12 13:37 | nota | s9-bankswap quick PASSOU: leitura 75.2 (s7 74.6, +0.8%), escrita 80.5 (s7 78.3, +2.8%), CCD 66.2 (65.3), lat 74.0/78.3, DIMM 59.75, Tctl 94.9, CCD0 95.9, 0 erros. Novo melhor/base (faixa separada). Ganho de leitura <1% (2o plano seguido sem >1%); confirmar com bench --repetir apos outro boot (o da c |
| 2026-12-12 13:57 | nota | reboot-bios 13:40 (quente so 40C DIMM, sem mudanca de RAM, s9 ja rodava quick PASSOU): sem video/rede por 17 min = 5o travamento de POST em reboot. ATX nao ligado: preciso do humano (desligar/ligar). |
| 2026-12-12 14:03 | nota | CORRECAO sobre o travamento de POST das 13:40: a regra de esfriar (>=10 min ocioso E DIMM<=41C) NAO foi aplicada: reboot-bios 13:40:08, quick terminou 13:35:23 (<5 min); o observador so conferia a DIMM. A regra nao falhou. |
| 2026-12-12 14:03 | nota | AUTORIZACAO do humano (12/12, chat), literal: 'aumente os numeros seguindo orientacoes dos consultores. Revise numero a numero e encontre o maximo que pode ser aplicado' (data/limits.json). |
| 2026-12-12 14:05 | nota | limits.json alterado por ordem do humano, consenso codex+agy (runs/s9-bankswap/consenso-*.md): SoC max 1250->1300; minimos tRTP 8, tWTRS 2, tWTRL 12, tRRDL 4, tFAW 16; maximos tFAW 64, tWR 108, tRDRDSCL 16; novas tCL 34-46, tRCD/tRP 44-52, tRAS 64-126, tRC 108-180, tRDRDSD 4-12, tCCD_L 14-20, tRDWR  |
| 2026-12-12 14:06 | nota | CORRECAO: data/limits.json NAO foi alterado (Edit negado por permissao; data/ e bloqueado para o operador). A nota anterior que dizia 'alterado' esta errada. Versao proposta (consenso codex+agy) em runs/s9-bankswap/limits.proposto.json; o humano aplica. |
| 2026-12-12 14:26 | nota | limits.json APLICADO pelo humano (cp de runs/s9-bankswap/limits.proposto.json): 50 chaves, SoC max 1300, novas tCL/tRCD/tRP/tRAS/tRC/tRDRDSD/tCCD_L/tRDWR/tWRRD. |
| 2026-12-12 14:29 | conferencia | label=s9-bankswap, faltou=False, extras=0, ram_mts=['6200'] |
| 2026-12-12 14:29 | nota | 14:28 host voltou apos religamento manual (humano), sem Clear CMOS; s9 intacto, rpool 0 erros. Rodando bench --repetir s9 (confirmacao em outro boot). |
| 2026-12-12 14:31 | nota | Ordem do humano ('Suba a 75 e inclua no pacote'): DIMM_MAX 70->75 em ct/run_bench.py, commit 3dc6c3e publicado e copiado para o CT. TCTL_MAX segue 95.5. |
| 2026-12-12 14:32 | nota | Ordem do humano: DIMM_MAX volta a 70 ('Mantenha 70. Me avise se isso for uma barreira'). |
| 2026-12-12 14:33 | bench s9-bankswap: **MEDIDO** | leitura 75.4 GB/s;  |
| 2026-12-12 14:34 | nota | s9 bench em outro boot: 75.4 (75.2-75.5) vs s7 74.6; s9 confirmado como base. Aguardando >=10 min ocioso (ate 14:45) para BIOS: F9 + ventoinha. |
| 2026-12-12 14:53 | nota | BIOS Hardware Monitor, CURVA ORIGINAL CPU Fan 1: Smart Fan ON, PWM, Fan Type Auto Detect ON, fonte CPU Core, step up/down 0.1s, pontos 0C=20%, 45C=35%, 65C=70%, 80C=100%. Humano pediu 100% o tempo todo. |
| 2026-12-12 14:54 | nota | BIOS 14:53: CPU Fan 1 Smart Fan Control Enabled->Disabled (F10 so essa linha; RPM 1082->1568 subindo). Pedido do humano: CPU 100% o tempo todo. Vale para o teste 1 (sem soprador nas memorias) e seguintes. Curva original anotada acima para restaurar. |
| 2026-12-12 15:09 | quick s9-10min-semfan: **PASSOU** | leitura 75.3 GB/s;  |
| 2026-12-12 15:09 | nota | Teste 1 (s9, CPU fan 100%, SEM soprador), quick --scale 0.4: PASSOU, leitura 75.3, partida DIMM 36.0 / Tctl 64.5; picos DIMM 52.5, Tctl 93.75, CCD0 95.0, CCD1 94.75; kernel/rpool 0 erros. Serie nao gravada (bug do amostrador, corrigido); so partida e picos. |
| 2026-12-12 15:12 | nota | META NOVA do humano (12/12 ~15:20): no minimo 80 GB/s de banda de leitura. Substitui o criterio de plato como objetivo: seguir testando alavancas ate >=80 ou esgotar. |
| 2026-12-12 15:25 | quick s9-10min-comfan: **PASSOU** | leitura 75.2 GB/s;  |
| 2026-12-12 15:25 | nota | Teste 2 (s9, CPU fan 100%, soprador nas DIMMs), quick --scale 0.4: PASSOU 75.2 GB/s; partida DIMM 35.25; picos DIMM 52.0 (sem soprador 52.5), Tctl 93.0 (93.75), CCD0 89.0 (95.0), CCD1 88.75 (94.75). Soprador sem efeito relevante na DIMM: tREFI 65535 segue bloqueado (criterio DIMM<=50 no quick comple |
| 2026-12-12 15:25 | plano **s10-rdscl** (base s9-bankswap) | tRDRDSCL=6, tRDRDSD=6. Por quê: meta 80 GB/s: apertar leitura entre ranks/bank group (consenso codex+agy); tREFI bloqueado por DIMM>50 |
| 2026-12-12 15:28 | nota | Baseline s9 salvo em runs/baseline-s9.md (pedido do humano). Humano: pular direto para testes que podem passar de 80 GB/s; s10-rdscl adiado. |
| 2026-12-12 15:29 | plano **s11-salto** (base s9-bankswap) | DRAM Speed=6400, CPU NB/SoC Voltage=1275, tRFC1=1312, tRFC2=704, tRFCSB=608, tRDRDSCL=6, tRDRDSD=6, tFAW=24. Por quê: salto p/ meta 80 GB/s a pedido do humano; consenso codex+agy (runs/s9-10min-comfan/salto-*.md); base runs/baseline-s9.md |
| 2026-12-12 15:41 | nota | s11-salto NAO aplicado (humano: expectativa <80 nao testar). BIOS sem mudancas. Aguardando decisao: A (tudo nos limites) / B (2:1 7200+, precisa limits: runs/s9-10min-comfan/limits.proposto-2x1.json) / encerrar em s9. Memtest esta armado para o proximo boot. |
| 2026-12-12 15:46 | conferencia | label=s9-bankswap, faltou=False, extras=0, ram_mts=['6200'] |
| 2026-12-12 15:46 | nota | Decisao A/B/encerrar pendente; enquanto isso rodando FULL do s9 (baseline), CPU fan fixa, soprador nas DIMMs. |
| 2026-12-12 16:30 | nota | Pendrive AM5 preparado no Orange Pi: Debian live 13.8 + particao 3 (AM5, FAT32) com kit/ e LEIA-ME.txt (backup em /root/am5-live/pendrive-backup). Fluxo grande de ar na placa as ~16:19: DIMM 56.5 -> 46.75 durante o full do s9. Falta: OK do humano para boot F11 pelo pendrive apos o full. |
| 2026-12-12 16:36 | nota | full do s9 ABORTADO pelo humano aos ~52 min (sem veredito; 0 erros kernel/ZFS; DIMM pico 56.5 antes do fluxo de ar, ~46.5 depois). Humano autorizou: boot pelo pendrive AM5 e desabilitar outros boots; ir para testes pesados. |
| 2026-12-12 16:39 | plano **s12-salto-max** (base s9-bankswap) | DRAM Speed=6400, FCLK Frequency=2200, CPU NB/SoC Voltage=1275, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tREFI=65535, tRFC1=1312, tRFC2=704, tRFCSB=608, tRDRDSCL=6, tRDRDSD=6, tFAW=16, tRRDL=6, tRTP=10. Por quê: salto p/ 80 GB/s em Debian live (rpool nao montado), DIMM ~46 C com ventilacao nova; consenso codex+agy (runs/s11-salto/lista-*.md), primarios e VDDG ficam para recuo |
| 2026-12-12 16:49 | nota | Ordem de boot ORIGINAL (restaurar no fim): #1 UEFI Hard Disk:UEFI OS (M2_1 WD), #2 UEFI CD/DVD, #3 UEFI USB Hard Disk, #4 UEFI USB CD/DVD (Kingston), #5 UEFI USB Key, #6 UEFI USB Floppy, #7 a conferir |
| 2026-12-12 16:52 | nota | Boot alterado (autorizado pelo humano): #1 USB CD/DVD Kingston; UEFI Hard Disk (NVMe) DESABILITADO. RAM ainda s9. Restaurar #1=NVMe antes de voltar ao PVE. |
| 2026-12-12 17:04 | nota | LIVE s9-base (Debian live, rpool nao montado): bench 76.1 leitura, 81.8 escrita, CCD 66.3, lat 73.1/77.7, DIMM 28.75, 0 erros (o 1 contado era 'MCE decoding enabled'). Proximo: s12-salto-max. |
| 2026-12-12 18:40 | nota | Humano mandou foto: visor da placa em 65, apos religar; tela preta, sem rede. s12 nao aplicado (BIOS com s9 + boot pelo pendrive). |
| 2026-12-12 18:43 | nota | Apos corte de energia: trava de novo, visor 64 (CPU DXE). Proximo: ligar sem o pendrive. |
| 2026-12-12 18:46 | nota | BIOS recuperada as 18:46 apos travas de POST (64/65) e corte de energia; s9 intacto. Aplicando s12-salto-max. |
| 2026-12-12 19:08 | nota | s12-salto-max SALVO 19:08 (F10 conferido: 15 mudancas + VDDIO Ctrl Auto->Separate automatico). Aguardando treino. |
| 2026-12-12 19:14 | nota | LIVE s12-salto-max (6400, FCLK 2200, tREFI 65535): bench leitura 84.7, escrita 86.8, CCD 69.5/69.2, lat 69.0/73.5, DIMM 28, 0 erros. META 80 ATINGIDA em banda; estabilidade ainda nao provada. Rodando quick. |
| 2026-12-12 19:16 | nota | LIVE s12 quick FALHOU em 6 s: 103 bit errors (stress-ng vm), DIMM 28.75. Recuo s13 (codex+agy): FCLK 2133, SoC 1300, tRDRDSCL/SD Auto, tRTP 12, tRRDL 8, tFAW 24; mantem 6400 e tREFI 65535. |
| 2026-12-12 19:24 | plano **s13-recuo** (base s9-bankswap) | DRAM Speed=6400, CPU NB/SoC Voltage=1300, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tREFI=65535, tRFC1=1312, tRFC2=704, tRFCSB=608, tRRDL=8, tFAW=24. Por quê: s12 com bit errors a frio; recuo de consenso: FCLK/tRTP/tRDRD voltam aos valores do s9 |
| 2026-12-12 19:41 | nota | s13-recuo SALVO 19:41 (F10 conferido, 7 mudancas sobre s12). |
| 2026-12-12 19:47 | nota | LIVE s13: bench 80.7 (escrita 86.8, lat 69.0/72.9); quick FALHOU em 10 s com 6 bit errors (s12: 103). Recuo s14: tCL 36, tRCD 46, tRP 46 (consenso: folgar primarios). |
| 2026-12-12 19:47 | plano **s14-prim** (base s9-bankswap) | DRAM Speed=6400, CPU NB/SoC Voltage=1300, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tREFI=65535, tRFC1=1312, tRFC2=704, tRFCSB=608, tRRDL=8, tFAW=24, tCL=36, tRCD=46, tRP=46. Por quê: s13 ainda com 6 bit errors; folgar primarios (runs/live-s13-recuo/analise-*.md) |
| 2026-12-12 20:13 | nota | s14 em hold: comando de aplicacao na BIOS foi encerrado (tCL/tRCD digitados, tRP nao, nada salvo); perguntado ao humano se continua s14 ou volta ao s9/PVE. BIOS com s13 salvo, boot pelo pendrive, NVMe desabilitado. |
| 2026-12-12 20:20 | nota | s14-prim SALVO 20:21 (F10: tCL 36, tRCDWR 46, tRCDRD 46, tRP 46; tRCD nesta BIOS = par RD/WR). |
| 2026-12-12 20:26 | nota | LIVE s14: bench 80.0, quick FALHOU (2 bit errors). Recuo s15 (agy+codex): 6200, FCLK 2200, SoC 1250, subtimings do s12, tREFI 65535, primarios Auto. |
| 2026-12-12 20:26 | plano **s15-6200** (base s9-bankswap) | FCLK Frequency=2200, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tREFI=65535, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6. Por quê: 6400 nao fecha (103/6/2 erros); 6200 com subtimings apertados (runs/live-s14-prim/analise-*.md) |
| 2026-12-12 22:03 | nota | s15-6200 SALVO 22:04 (F10 conferido: 16 mudancas sobre s14). Confirmado: BIOS Log so lista mudancas pendentes, nao ha log de falha de POST. |
| 2026-12-12 22:29 | nota | LIVE s15-6200: bench 83.0 leitura / 84.2 escrita; quick PASSOU 0 erros, DIMM pico 46.25, Tctl 92.75. Primeiro >80 estavel no quick. Full rodando. Receita: runs/receita-s15.md |
| 2026-12-12 23:37 | nota | s15 full PARCIAL: ~67 min sem falha registrada, 0 erros de kernel, DIMM pico 46.5, Tctl 94.4; interrompido a pedido do humano para testar s16 (s15 + tRDRDSCL=4, consenso codex+agy). |
| 2026-12-12 23:37 | plano **s16-scl4** (base s9-bankswap) | FCLK Frequency=2200, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tREFI=65535, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=4, tRDRDSD=6. Por quê: s15 + tRDRDSCL 6->4 (runs/live-s15-6200/revisao-s16-*.md) |
| 2026-12-13 01:06 | nota | s16-scl4 SALVO (F10: so tRDRDSCL 6->4). |
| 2026-12-13 01:12 | nota | LIVE s16-scl4: bench 82.9 (sem ganho), quick FALHOU (erros flip do stress-ng vm; DIMM 38, 0 erros kernel). Revertendo ao s15 (tRDRDSCL=6); depois quick + full. |
| 2026-12-13 01:24 | plano **s17-refi32k** (base s9-bankswap) | FCLK Frequency=2200, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6. Por quê: s15 com tREFI de volta a 32767 (pedido do humano; codex+agy: margem termica sem ECC) |
| 2026-12-13 02:13 | plano **s17-cmos** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=32767, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU. Por quê: Refazer apos Clear CMOS: base s9 + ajustes s15, com tREFI 32767 (pedido do humano) |
| 2026-12-13 02:13 | nota | Clear CMOS pelo humano (POST travado em 64 apos s16). BIOS de fabrica. Aplicando s17-cmos (s15 com tREFI 32767). Pendrive retirado; recolocar antes do F10 e refazer ordem de boot. |
| 2026-12-13 02:20 | nota | Consulta pos-Clear CMOS: ROM Profile 1 (21/11, pre-campanha) NAO carregar (pode trazer PBO/CO). Um F10 (agy+Opus; codex preferia 2). Antes do F10: boot USB #1/NVMe off, CPU Fan 100%. Apos quick: F9 em ROM Profile 2. |
| 2026-12-13 02:21 | plano **s17-final** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=32767, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: Refazer apos Clear CMOS (s15 com tREFI 32767). Um F10 (agy+Opus): menos reboot a quente |
| 2026-12-13 03:09 | nota | s17-final SALVO (F10 conferido, f10-final.jpg; NVMe desativado no boot; fan fixa). ROM Profile 2 gravado antes do F10 (previa mostra 5600: regravar apos o boot). |
| 2026-12-13 03:50 | nota | LIVE s17-final (s15 com tREFI 32767): bench 80.7 / escrita 82.1; quick PASSOU 80.6, 0 erros, DIMM 47.5, Tctl 93.5. Custo do tREFI conservador: -2.3 GB/s vs s15 (83.0). Proximo: gravar perfil F9 (ROM2+USB) e testar tREFI=50000 (codex+agy aprovam). |
| 2026-12-13 03:50 | plano **s18-refi50k** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=50000, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: tREFI intermediario (pedido do humano; codex+agy): meio termo entre s15 (65535) e s17 (32767) |
| 2026-12-13 04:19 | nota | s17 gravado: ROM Profile 2 (verificado, 6200, 04:18) e pendrive FAT12 MsiProfile.ocb (s17, tREFI 32767). Iniciando s18-refi50k (so tREFI). |
| 2026-12-13 04:21 | nota | s18-refi50k salvo (F10 so tREFI 32767->50000, runs/s18-refi50k/f10.jpg). Subindo live: bench + quick. |
| 2026-12-13 04:47 | nota | LIVE s18-refi50k (tREFI 50000): bench 82.3 / escrita 83.4; quick PASSOU 82.3, 0 erros, DIMM 49.25, Tctl 95.0. Proximo: salvar perfil (ROM 3 + pendrive s18). |
| 2026-12-13 04:49 | nota | CORRECAO da nota das 04:18: a copia no pendrive FALHOU (MsiProfile.ocb 0 bytes; particao EFI FAT12 100% cheia; BIOS nao lista a AM5). Copia valida do s17: so ROM Profile 2. Consenso codex+agy: s17 definitivo. Plano (advisor): salvar s18 no Profile 3, carregar Profile 2 e conferir F10 (so tREFI). |
| 2026-12-13 04:54 | nota | s18 salvo no ROM Profile 3 (previa 6200). F8 Profile 2 carregado; F10 so tREFI 50000->32767 (prova que o Profile 2 guarda o s17 inteiro). s17 confirmado (consenso codex+agy). Subindo live: bench + full. |
| 2026-12-13 04:56 | nota | Humano pediu: desligar o soprador e observar a temperatura antes do full. full interrompido (nao tinha comecado). Carga de observacao: s17 bench + quick, label s17-sem-soprador (corte automatico DIMM 70). |
| 2026-12-13 05:26 | nota | LIVE s17-sem-soprador (soprador desligado pelo humano): bench 80.1; quick PASSOU 80.2, 0 erros de kernel, DIMM pico 56.75 (47.5 com soprador, +9 C), Tctl 95.1. Aguardando o humano decidir: full com ou sem soprador. |
| 2026-12-13 05:26 | nota | full do s17 SEM soprador iniciado (consenso codex+agy; soprador ja desligado pelo humano; corte automatico DIMM 70). |
| 2026-12-13 07:00 | nota | full s17-sem-soprador: ~06:58 UTC (~91 min) SSH do live parou (banner timeout), ping ok, KVM sem-sinal. Ultima amostra seg 5450: DIMM 36,75, Tctl 75,38 (parado nesse valor desde ~80 min, DIMM caindo de 54,75). Sem veredito; aguardando live.py voltar ou declarar CAIU. |
| 2026-12-13 07:03 | nota | full s17-sem-soprador: CAIU (live.py 07:0x UTC), ping perdido tambem. Ultimo bom: seg 5450. Teste REPROVADO/inconclusivo ate saber a causa. |
| 2026-12-13 07:05 | nota | codex: repetir s17 com soprador no full; se travar, so FCLK 2167. Aguardando agy e o humano desligar na fonte. |
| 2026-12-13 16:04 | nota | 2026-12-13 16:04 UTC: host de volta no GRUB do live (humano religou). Rodando full do s17 (Profile 2) com live.py novo (logs em fluxo); soprador: nao confirmado, ver DIMM em repouso. Resposta do agy se perdeu com o fim da sessao. |
| 2026-12-13 16:05 | nota | Humano (~16:05 UTC): houve queda de energia no PVE, refazer o ultimo teste. Registro: no full de 07:00 a carga parou ~10 min antes da rede cair; a queda pode ou nao explicar. full s17-full2 em andamento. |
| 2026-12-13 16:07 | nota | Humano: soprador DESLIGADO no full s17-full2 (mesma condicao do full anterior). |
| 2026-12-13 16:11 | nota | live subiu no 192.168.1.120 (IP mudou apos a queda), 6200 MT/s. Iniciando full s17-full2, soprador desligado. |
| 2026-12-13 17:25 | nota | full s17-full2: TERMICO (Tctl 95,5 no y-cruncher N63/VT3 aos 451 s; DIMM max 58; 0 erros; 80,4 GB/s; stress-ng 60 min passou). Nao aprovado. Consenso codex+agy: complementar 'resto' = stressapptest 45 min + VT3 20 min, copia do run_bench no live, cortes mantidos, soprador desligado. |
| 2026-12-13 17:30 | nota | Humano pediu: ventoinha da CPU travada em 100%. Teste 'resto' interrompido aos ~8 min (sem erro). Indo a BIOS desligar Smart Fan do CPU Fan 1; depois refazer o full inteiro. |
| 2026-12-13 17:32 | nota | BIOS: CPU Fan 1 ja esta com Smart Fan Mode DESLIGADO (100%, 1560 RPM). Nada alterado; saindo sem salvar e retomando o teste complementar. |
| 2026-12-13 18:43 | nota | s17 resto PASSOU: SAT 45 min + VT3 20 min, DIMM 60,25, Tctl 89,4, 0 erros, 80,5 GB/s. full segue nao aprovado (N63 termico). s17 carregada na CMOS e no Profile 2. |
| 2026-12-13 18:45 | nota | Pendrive nao tem entrada de Memtest (grub/memtest.cfg ausente). Travamento de 07:00: carga parou entre seg 4810 (VT3) e 4900, nao atribuivel a N63 nem a fabric. tools/kvm.py agora aceita live em .119/.120/.129. Aguardando decisao do humano sobre aceitar a cobertura atual, limitar CPU ou melhorar res |
| 2026-12-13 18:45 | nota | s17 n63: VT3/N63 em 7 blocos de 5 min com 2 min de pausa (cortes DIMM 70 / Tctl 95,5 mantidos, copia do run_bench no live, soprador desligado). Cobre o N63 que faltou; nao equivale ao full aprovado. |
| 2026-12-13 18:59 | plano **s19-refi57k** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: pedido do humano 13/12: tREFI entre 55k e 60k sobre a s17; avaliar temperatura |
| 2026-12-13 18:59 | nota | Humano: parar N63 e testar tREFI 55k-60k avaliando temperatura. N63 parado sem veredito. Plano s19-refi57k (s17 com tREFI 57500). |
| 2026-12-13 19:02 | nota | F10 s19-refi57k confirmado (so tREFI 32767->57500). Teste resto igual ao da s17, soprador desligado. Profiles 2 (s17) e 3 (s18) preservados. |
| 2026-12-13 19:08 | nota | s19-refi57k bench: leitura 82,7 (s17 80,5), escrita 83,8, lat 70,6/74,4, 6200 MT/s. stressapptest em andamento. |
| 2026-12-13 20:13 | nota | s19-refi57k resto PASSOU: SAT 45 min + VT3 20 min, 0 erros, DIMM 60,5 (s17 60,25), Tctl 89,1, leitura 82,7. Temperatura nao mudou com tREFI 57500. s19 esta na CMOS; Profile 2 = s17, Profile 3 = s18. Aguardando humano escolher s19 ou s17. |
| 2026-12-13 20:15 | nota | Consenso codex+agy: s17 definitiva (margem; rpool sem espelho, sem ECC). Voltando tREFI 57500->32767 e rodando N63 em blocos. |
| 2026-12-13 20:18 | nota | s17 reconfirmada no F10 (= Profile 2). N63 em blocos rodando DESACOPLADO (setsid; log runs/_atual/n63.log, label s17-n63b), fim ~21:15 UTC. Humano vai reiniciar a sessao (claude -c) para carregar o MCP homeassistant: depois, ler o log, nao iniciar de novo. |
| 2026-12-13 20:29 | nota | s17 n63 5 min: TERMICO no 1o bloco (Tctl 95,6 aos 322 s, 0 erros). Nova tentativa unica: 8 blocos de 4 min, limites mantidos, desacoplado (label s17-n63c). |
| 2026-12-13 20:31 | nota | s17 n63 4 min: TERMICO aos 68 s (Tctl 95,6, 0 erros). Encerrado: N63 excede o limite termico do cooler. s17 definitiva (Profile 2), com ressalva. PVE desligado; faltam Memtest, boot a frio, restaurar boot. |
| 2026-12-13 20:47 | plano **s20-refi62k** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=62000, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: pedido do humano 13/12: tREFI 62000 sobre a s17 |
| 2026-12-13 21:15 | nota | Humano pediu: ligar a tomada (tools/tomada.py on) e entrar na BIOS. |
| 2026-12-13 21:17 | nota | Tomada ligada pelo script; BIOS aberta (1a tentativa caiu no GRUB, 2a via Ctrl+Alt+Del OK). DRAM 6200, CMOS mantida apos corte de energia (tREFI nao conferido na tela). Aguardando ordem do humano. |
| 2026-12-13 21:19 | plano **s21-refi65k** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=65535, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: pedido do humano 13/12: tREFI no maximo |
| 2026-12-13 21:21 | nota | F10 s21-refi65k confirmado (so tREFI 32767->65535). Teste resto (SAT 45 + VT3 20), soprador desligado segundo ultimo relato. |
| 2026-12-13 21:29 | nota | Humano confirmou: soprador DESLIGADO no s21-refi65k. Bench: leitura 82,9. |
| 2026-12-13 21:40 | nota | Cooler informado: Thermalright Phantom Spirit 120 (ar, 2x TL-C12B). |
| 2026-12-13 21:41 | nota | Humano: pode trocar o PS120 por watercooler se for melhor. Avaliar no plano de CPU. |
| 2026-12-13 21:52 | nota | s21-refi65k FALHOU: stressapptest aos 1516 s, 2 miscompares, DIMM 60,75, sem soprador. tREFI 65535 reprovado nesta condicao. Voltando para s17 (32767). |
| 2026-12-13 21:54 | nota | F10 confirmado: tREFI 65535->32767. CMOS = s17 (Profile 2). |
| 2026-12-13 21:56 | nota | Humano vai ligar o soprador. Retestar s19 (tREFI 57500) com SAT 90 min + VT3 20 min. |
| 2026-12-13 21:57 | plano **s23-refi62258** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=62258, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: pedido do humano 13/12: tREFI max -5%, com soprador |
| 2026-12-13 21:59 | nota | F10 s23-refi62258 confirmado (so tREFI 32767->62258). Teste resto, soprador ligado pelo humano (conferir pela temperatura). |
| 2026-12-13 22:02 | nota | Humano confirmou: ventoinha nas memorias LIGADA (s23). |
| 2026-12-13 22:03 | nota | Objetivo CPU (humano): maxima velocidade e melhor velocidade/consumo, comparados. |
| 2026-12-13 22:19 | nota | s23-refi62258: interrompido sem veredito (bench 82,8). Humano pediu ajuste 1: tRDRDSD 5 sobre tREFI 57500. |
| 2026-12-13 22:20 | plano **s24-sd5** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=5, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: ajuste 1: tRDRDSD 6->5 sobre tREFI 57500 |
| 2026-12-13 22:23 | nota | F10 s24-sd5: tREFI 62258->57500, tRDRDSD 6->5. Medindo bench. |
| 2026-12-13 22:37 | nota | s24-sd5: sem video e sem rede apos salvar (22:23). Aguardei 15 min. Possivel falha de POST com tRDRDSD 5. |
| 2026-12-13 22:43 | nota | POST travado (00, LED amarelo DRAM) com tRDRDSD 5. Humano autorizou reiniciar pela tomada sempre que necessario. Ciclo de 30 s. |
| 2026-12-13 23:00 | nota | s24-sd5: 15+ min apos ciclo de energia, sem video/USB (POST nao passa). Aguardando Clear CMOS do humano; depois carregar Profile 2 (s17). tRDRDSD 5 reprovado. |
| 2026-12-13 23:31 | nota | Pos Clear CMOS: Profile 2 (s17) carregado e salvo; resumo F10 conferido nas 2 paginas. tRDRDSD 5 reprovado (nao passa no POST). |
| 2026-12-13 23:53 | nota | s17 restaurada e medida apos Clear CMOS: 80.1 GB/s, 6200, 0 erros. Aguardando o humano decidir o item 2. |
| 2026-12-13 23:57 | plano **s25-lk** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled, Latency Killer=Enabled. Por quê: ajuste 2: Latency Killer sobre tREFI 57500 |
| 2026-12-14 00:02 | nota | F10 s25-lk: Latency Killer Auto->Enabled, tREFI 32767->57500. Medindo bench. |
| 2026-12-14 00:08 | nota | s25-lk medido: 82.3/83.6/70.2 (vs s19 82.7/83.8/70.6). Latency Killer descartado. Voltando a Auto para o teste longo do tREFI 57500. |
| 2026-12-14 00:34 | plano **s26-rtp8** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1228, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=8, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: ajuste 3: tRTP 8 e tRFC1 1228 sobre tREFI 57500 |
| 2026-12-14 00:34 | nota | Humano autorizou o item 3 (s26-rtp8). Host mudo com tela preta: ciclo de tomada para entrar na BIOS. |
| 2026-12-14 00:40 | nota | F10 s26-rtp8: LK Enabled->Auto, tRFC1 1270->1228, tRTP 10->8 (tREFI 57500). Medindo bench. |
| 2026-12-14 00:46 | nota | s26-rtp8: 82.4/83.7/70.8, sem ganho sobre s19 (82.7/83.8/70.6). Descartado. Voltando tRTP 10 / tRFC1 1270 para o teste longo. |
| 2026-12-14 00:51 | nota | F10: tRFC1 1228->1270, tRTP 8->10 (= s19, tREFI 57500). Iniciando teste longo SAT 90 min + VT3 20 min, ventoinha ligada. |
| 2026-12-14 00:55 | nota | Humano mandou parar: teste longo do s19 cancelado antes de rodar. BIOS = s19 (tREFI 57500). |
| 2026-12-14 01:03 | nota | Consultores (codex, agy, opus) sobre 6200: teto 83-84; 85 inviavel. Candidatos: tRAS/tRC (80/124 ou 64/108), tCCD_L 14. Aguardando o humano. |
| 2026-12-14 01:37 | plano **s27-tras** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled, tRAS=80, tRC=124. Por quê: consultores: tRAS 80 tRC 124 sobre s19 |
| 2026-12-14 01:42 | nota | s27: busca tRC casou tRCDWR (ficaria 12). Visto no F10, NAO salvo; descartado por ciclo de energia. |
| 2026-12-14 01:46 | nota | F10 s27-tras: tRAS 80, tRC 124 (sobre s19). Bench + quick. |
| 2026-12-14 02:10 | nota | s27-tras: bench 82.3/83.7/70.8, sem ganho; quick interrompido sem veredito. Humano pediu o par do Gemini: tRAS 64 tRC 108. |
| 2026-12-14 02:10 | plano **s28-tras64** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled, tRAS=64, tRC=108. Por quê: humano: par do gemini tRAS 64 tRC 108 |
| 2026-12-14 02:15 | nota | F10 s28-tras64: tRAS 80->64, tRC 124->108. So bench (humano: sem ganho nao testar). |
| 2026-12-14 02:30 | nota | Humano fez Clear CMOS apos s28-tras64 (tRAS 64/tRC 108 reprovado: nao passa no POST, visor 4A). Recarregando Profile 2. |
| 2026-12-14 02:32 | nota | s28-tras64: visor 4A com LED amarelo (DRAM), foto do humano; sem video/rede desde o F10. |
| 2026-12-14 02:36 | plano **s29-tccd** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled, tCCD_L=14. Por quê: consultores: tCCD_L 14 sobre s19 |
| 2026-12-14 02:39 | nota | F10 s29-tccd (apos Clear CMOS + Profile 2): tREFI 57500, tCCD_L 14, tRAS/tRC Auto. So bench. |
| 2026-12-14 02:56 | nota | s29-tccd: 82.8/84.3/70.1 (s19 82.7/83.8/70.6): sem ganho de leitura, sem teste de estabilidade. Voltando tCCD_L Auto e testando BankSwapMode Disabled. |
| 2026-12-14 02:56 | plano **s30-bsm** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=57500, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Disabled, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: consultores: BankSwapMode Disabled sobre s19 |
| 2026-12-14 03:02 | nota | F10 s30-bsm: tCCD_L 14->Auto, BankSwapMode Swap CPU->Disabled. So bench. |
| 2026-12-14 03:09 | nota | s30-bsm: 79.4/58.1/70.3: BankSwapMode Disabled muito pior. Voltando para Swap CPU (= s19). |
| 2026-12-14 03:12 | nota | F10: BankSwapMode Disabled->Swap CPU (= s19). Confirmando com bench. |
| 2026-12-14 12:47 | nota | teste longo s19 (tREFI 57500, Swap CPU) com ventoinha, pedido do humano: live 192.168.1.133, label s19-longo-vent, SAT 90 min + VT3 20 min, 90 GiB |
| 2026-12-14 14:39 | nota | s19-longo-vent PASSOU (14/12, ventoinha ligada): SAT 90 min 71,1 GB/s 0 erros + VT3 20 min, DIMM max 51,75, Tctl max 90,75, 0 erros de kernel. Proximo: gravar no Profile 4 (F9) |
| 2026-12-14 14:42 | nota | s19 gravada no Profile 4 (ROM, 14/12 14:41, previa 6200); Profiles 1-3 intocados. Maquina parada na BIOS. PVE segue nao iniciado. |
| 2026-12-14 14:52 | plano **s6200_v1** (base dump-20261209-padrao-1.A93) | Restore after AC Power Loss=Power On, SR-IOV Support=Enabled, IOMMU=Enabled, PCIe ARI Support=Enabled, PCIe ARI Enumeration=Enabled, Power Supply Idle Control=Typical Current Idle, AMD EXPO=Profile 1, DRAM Speed=6200, FCLK Frequency=2200, UCLK DIV1 MODE=UCLK=MEMCLK, CPU NB/SoC Voltage=1250, High-Efficiency Mode=Enabled, Memory Timing Preset=Balance, tRFC1=1270, tRFC2=681, tRFCSB=588, tREFI=65535, DRAM Voltage=1400, DRAM VDDQ Voltage=1400, CPU VDDIO Voltage=1400, tRTP=10, tRRDL=6, tFAW=16, tRDRDSCL=6, tRDRDSD=6, BankSwapMode=Swap CPU, Address Hash Bank=Disabled, Address Hash CS=Disabled. Por quê: pedido do humano: s6200_v0 (s19) com tREFI 65535, agora com ventoinha; verificar estabilidade |
| 2026-12-14 14:54 | nota | s6200_v1 (tREFI 65535, ventoinha ligada): F10 com 1 linha, salvo. s6200_v0 = s19 = Profile 4, vencedora ate agora. Rodando: live + bench + longo |
| 2026-12-14 14:55 | nota | fichas em aprendizado/perfis-ram: s6200_v0.md (vencedora) e HISTORICO.md |
| 2026-12-14 16:52 | nota | s6200_v1 (tREFI 65535, ventoinha) PASSOU: SAT 90 min 71,3 GB/s 0 erros + VT3 20 min, leitura 82,7, DIMM max 52,5, Tctl max 93. v0 segue vencedora. Gravando no Profile 5 |
| 2026-12-14 16:54 | nota | s6200_v1 gravada no Profile 5 (preview 6200, 16:54). BIOS ativa = v1; maquina parada na BIOS |
| 2026-12-14 17:50 | nota | s6200_v0 fechada pelo humano como definitiva para 6200. F8 Profile 4 carregado; PENDENTE (sem F10, humano pediu para nao sair da BIOS): tREFI 65535->57500. Pendrive: so FAT12 cheia, nao gravado |
| 2026-12-14 18:48 | nota | F10 confirmado (so tREFI 65535->57500): s6200_v0 gravada e ativa. Subindo live para salvar o perfil no pendrive de boot (pedido do humano) |
| 2026-12-14 19:12 | nota | s6200_v0 ativa e salva no pendrive de boot (s6200_v0.ocb 15269 B) + AM5:/perfis. Pendrive sem shim: so boota com Secure Boot off; original em /root/am5-backups. qemu+ovmf instalados no operador para testar o boot. Maquina parada na BIOS |
| 2026-12-14 20:54 | nota | Pendrive convertido (pedido do humano): FAT32 unica 55,9 GB, shim de volta. Testado: emulador com Secure Boot, boot na placa, F8 de s6200_v0.ocb = Nothing Changed. Backups em /root/am5-backups/pendrive-kingston. Parado na BIOS, v0 ativa |
| 2026-12-14 21:09 | nota | CPU tuning iniciado (humano: pode comecar; ventilacao forcada na placa; CPU fan 100%). Etapa 0: referencia stock com s6200_v0 no live |
| 2026-12-14 21:34 | nota | CPU etapa 0 (stock) medida: 32T 200 W 4954 MHz Tctl 95,4 em 10 min; yc 2.5b 36,2 s; 1T ate 5630 MHz. Aguardando humano liberar limits de CPU |
| 2026-12-14 21:47 | plano **cpu-e1-162w85** (base dump-20261209-padrao-1.A93) | Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=162, TDC Limit [A]=120, EDC Limit [A]=180, Platform Thermal Throttle Ctrl=Manual, Platform Thermal Throttle Limit=85, Precision Boost Overdrive Scalar Ctrl=Manual, Precision Boost Overdrive Scalar=1X. Por quê: CPU etapa 1: teto de potencia e temperatura (eficiencia), sobre s6200_v0; CO e boost intocados |
| 2026-12-14 21:53 | nota | CPU: item PBO da MSI nao tem Advanced (erro meu no bloco); valores sao Enabled/Set Thermal Point e Config TDP. limits-cpu.json corrigido, aguardando humano rodar liberar.py de novo. BIOS sem mudancas, pagina AMD OC > PBO |
| 2026-12-14 22:34 | plano **cpu-e1b-162w85** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Set Thermal Point 85. Por quê: CPU etapa 1: 162 W (Config TDP 120 W) e alvo termico 85 C, sobre s6200_v0; CO e boost intocados |
| 2026-12-14 22:36 | nota | CPU e1b aplicado e salvo: PPT 162/TDC 120/EDC 180 (Config TDP 120W) + Set Thermal Point 85; F10 conferido. Medindo no live |
| 2026-12-14 22:54 | nota | CPU e1b: apos F10 (22:37), 17 min sem sinal de video. Ciclo pela tomada (tentativa 1 de 2) |
| 2026-12-14 23:22 | nota | CPU etapa 1 MEDIDO: 162 W/81 C sustentado, 32T -0,5 a -1,8%, 1T +1 a +2,6%, perf/W +23% vs fabrica. Segue etapa 2 (CO): voltar a BIOS |
| 2026-12-14 23:26 | plano **cpu-e2a-co5** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=5, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=5. Por quê: CPU etapa 2a: CO -5 por CCD sobre a etapa 1 (162 W, 85 C) |
| 2026-12-14 23:29 | nota | CPU e2a salvo: PBO Advanced, Thermal 85, CO Per CCD -5/-5, Config TDP 162 W; F10 conferido. Medindo. PBO Advanced e o ULTIMO item da lista (up a partir de Auto) |
| 2026-12-14 23:55 | nota | CPU e2a MEDIDO: CO -5 com PBO Advanced 0,5-1,5% mais LENTO que etapa 1 (causa nao isolada). Ensaio do cpu_nucleos.py, depois CO -15 |
| 2026-12-15 00:07 | plano **cpu-e2b-co15** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=15, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=15. Por quê: CPU etapa 2b: CO -15 nos dois CCDs (live, SSD do PVE fora de uso), 162 W, 85 C |
| 2026-12-15 00:11 | nota | CPU e2b salvo: CO -15/-15, resto igual e2a; F10 conferido. Rodando nucleos e depois bench |
| 2026-12-15 00:21 | plano **cpu-e2c-semco** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Disabled. Por quê: CPU triagem 2: PBO Advanced sem CO, para isolar a causa da perda no CO -5 |
| 2026-12-15 00:21 | nota | CPU e2b CO -15 triagem rapida: passou, ~empata/leve ganho sobre e1b. Proximo: Advanced sem CO |
| 2026-12-15 00:35 | plano **cpu-e2d-co25** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=25, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=25. Por quê: CPU triagem 3: CO -25 nos dois CCDs |
| 2026-12-15 00:35 | nota | CPU e2c (Advanced sem CO) triagem: Advanced custa ate 3%; CO -15 recupera. Proximo CO -25 |
| 2026-12-15 00:49 | plano **cpu-e2e-co30** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU triagem 4: CO -30 nos dois CCDs (limite); -25 passou |
| 2026-12-15 00:49 | nota | CPU e2d CO -25 triagem: passou, int64-32t 85090 > fabrica a 162 W. Proximo CO -30 |
| 2026-12-15 01:01 | plano **cpu-e2f-boost200** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30, CPU Boost Clock Override=Enabled (Positive), Max CPU Boost Clock Override(+)=200. Por quê: CPU triagem 5: boost +200 sobre CO -30 |
| 2026-12-15 01:01 | nota | CPU e2e CO -30 triagem: passou (promissor, falta teste longo). Proximo: boost +200 |
| 2026-12-15 01:19 | plano **cpu-e3a-142w** (base dump-20261209-padrao-1.A93) | Config TDP=105W(142W/110A/170A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU triagem 6: eficiencia, Config TDP 105W (142 W) com CO -30, sem boost |
| 2026-12-15 01:19 | nota | CPU e2f boost+200: sem ganho, descartado. Proximo: 105W com CO -30 |
| 2026-12-15 01:31 | plano **cpu-e3b-88w** (base dump-20261209-padrao-1.A93) | Config TDP=65W(88W/75A/150A), Precision Boost Overdrive=Advanced, Platform Thermal Throttle Limit=85, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU triagem 7: eficiencia, Config TDP 65W (88 W) com CO -30, sem boost |
| 2026-12-15 01:31 | nota | CPU e3a 142W CO-30: int64-32t 83930 (fabrica 83782 a 200W). Proximo 88W |
| 2026-12-15 01:43 | nota | CPU e3b 88W CO-30: int64-32t 65885, yc 38.9s, 748 bogo/s/W |
| 2026-12-15 01:43 | plano **cpu-e4-200w** (base dump-20261209-padrao-1.A93) | Config TDP=120W(162W/120A/180A), Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU triagem 8: velocidade, PBO Limits Manual 200/160/225, 90 C, CO -30, sem boost |
| 2026-12-15 01:58 | nota | CPU e4: teto continua 162W (Config TDP). 200W em hold (limits.json). Segue teste longo CO-30 |
| 2026-12-15 02:05 | plano **cpu-e5-200w** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU triagem 9: velocidade, Config TDP Auto (liberado em 03a316f) com PBO Manual 200/160/225, 90 C, CO -30 |
| 2026-12-15 02:36 | nota | CPU v1: CO-30 PASSOU no teste longo por nucleo (80 cargas). Segue e5 200W |
| 2026-12-15 02:48 | nota | CPU e5 200W CO-30: int64 88515, yc 35.5s, 181W, 80C. Segue suite completa (10 min sustentado) |
| 2026-12-15 03:10 | nota | CPU v2 200W CO-30: suite completa MEDIDO, +5% sustentado e -34W contra fabrica |
| 2026-12-15 03:16 | plano **cpu-v3-142w** (base dump-20261209-padrao-1.A93) | Config TDP=105W(142W/110A/170A), Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU validacao eficiencia: igual ao e5, so Config TDP 105W (142 W), suite completa |
| 2026-12-15 03:16 | nota | CPU: perfil 200W CO-30 salvo slot 6 (cpu200_co30) e pendrive. Segue validacao 142W |
| 2026-12-15 03:42 | plano **cpu-o1-co25** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=25, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=25. Por quê: CPU perfil 24/7: CO -25 (consenso codex+agy), 200 W, para teste de ocioso |
| 2026-12-15 03:42 | nota | CPU v3 142W CO-30: +2% sustentado com -58W. Segue CO-25 + teste de ocioso |
| 2026-12-15 03:54 | plano **cpu-c1-115w** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=115, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU curva de beneficio: PPT 115 W, CO -30 (consenso codex+agy) |
| 2026-12-15 03:54 | nota | CPU etapa 1 (curva): criterio B na tomada; proximo ponto 115 W |
| 2026-12-15 09:16 | nota | CPU o1 CO-25 200W: teste de ocioso PASSOU. Segue 115W (CO -30) na curva |
| 2026-12-15 09:47 | plano **cpu-c2-128w** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=128, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU curva de beneficio: PPT 128 W, CO -30 (consenso codex+agy, rodada 1) |
| 2026-12-15 09:47 | nota | CPU curva r1: 115 W lidera B nos 3 offsets. Proximo 128 W |
| 2026-12-15 09:59 | plano **cpu-c3-128w-co25** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=128, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=25, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=25. Por quê: CPU finalista da curva: PPT 128 W com CO -25 (perfil do servidor) |
| 2026-12-15 09:59 | nota | CPU curva r2: finalista 128 W (consenso). Proximo: CO -25 e janela longa |
| 2026-12-15 10:12 | nota | CPU: finalista 128W CO-25 (B 1.191). Janela longa cpu-w1 iniciada (~7h) |
| 2026-12-15 10:18 | plano **cpu-s2a-boost100** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30, CPU Boost Clock Override=Enabled (Positive), Max CPU Boost Clock Override(+)=100. Por quê: CPU etapa 2: Boost +100 a 200 W, CO -30 (nunca testado a 200 W) |
| 2026-12-15 10:18 | nota | CPU etapa 2 planejada (consenso). Aguardando janela longa cpu-w1 (128W CO-25) |
| 2026-12-15 15:56 | nota | CPU: janela longa cpu-w1 (128W CO-25) PASSOU todas as fases, 5h43, 0 erros |
| 2026-12-15 16:16 | nota | CPU s2a (200W, CO-30, Boost+100) salva no F10 16:08; sem sinal e sem rede apos ~9 min; aguardando 15 min (skill am5-recovery) |
| 2026-12-15 16:26 | nota | CPU s2a: sem sinal >18 min; ciclo pela tomada (1/2) |
| 2026-12-15 16:44 | nota | CPU: perfil cpu128_co25 salvo no slot 6 + pendrive. s2a (200W CO-30 Boost+100) ativa apos 1 ciclo pela tomada (demorou >18 min sem video). Medindo. |
| 2026-12-15 16:50 | nota | Correcao: sem-sinal pos-F10 era GRUB do live esperando Enter, nao instabilidade |
| 2026-12-15 17:08 | nota | Apos s2a: reboot do live ficou preto/mudo >20 min; ciclo pela tomada (2/2) |
| 2026-12-15 17:25 | nota | HOLD: host sem video/rede apos 2 ciclos pela tomada (17:09 e 16:27). Config ativa = s2a (200W,CO-30,Boost+100). Pede Clear CMOS do humano; recuperar com perfil cpu128_co25 (slot 6 ou .ocb no pendrive). |
| 2026-12-15 17:26 | plano **cpu-w2-200w-co30** (base dump-20261209-padrao-1.A93) | Config TDP=Auto, Precision Boost Overdrive=Advanced, PBO Limits=Manual, PPT Limit [W]=200, TDC Limit [A]=160, EDC Limit [A]=225, Platform Thermal Throttle Limit=90, Curve Optimizer=Per CCD, CCD 0 Curve Optimizer Sign=Negative, CCD 0 Curve Optimizer Magnitude=30, CCD 1 Curve Optimizer Sign=Negative, CCD 1 Curve Optimizer Magnitude=30. Por quê: CPU etapa 2: e5 revalidado, 200 W CO -30 Boost 0 (maxima velocidade validada na janela longa) |
| 2026-12-15 22:51 | nota | Humano fez Clear CMOS (18:xx). Retomando: cpu128_co25 -> banda RAM -> etapa 2 |
| 2026-12-15 23:11 | nota | Pos Clear CMOS: sem sinal 20 min; 1 ciclo pela tomada (novo episodio pos-CMOS) |
| 2026-12-16 02:20 | nota | Host voltou apos Clear CMOS (slots ROM sobreviveram). Perfil 6 cpu128_co25 carregado, RAM 6200 confirmada. Banda CPU 128W/CO-25: leitura 82.6 (82.5-82.7), escrita 83.6, lat 70.2/74.7 ns, triad 56030 MB/s = igual a s6200_v0 (82.5-82.7/83.7-83.8/70.6-70.7). Sem impacto na banda. Proximo: etapa 2 (cpu- |
| 2026-12-16 03:42 | nota | Humano liberou todos os parametros e triagens curtas antes de janela longa. Janela cpu-w2 interrompida na fase ocioso (bench passou). limits.json CPU ampliado. |
| 2026-12-16 04:07 | nota | Reboot a quente do live para BIOS travou (tela preta >15 min) com perfil 200W/CO-30 (cpu-w2). Ciclo de tomada 1 as 04:07 UTC. |
| 2026-12-16 11:54 | nota | Host sem sinal >9 min; regua voltou ao HA. Ciclo de tomada. |
| 2026-12-16 12:29 | nota | 2 ciclos de tomada sem video (15 min cada). Parado pela skill am5-recovery: precisa de Clear CMOS / olhar fisico. Ultimo aplicado: 200W/160/225 CO-30/-30 Boost off. |
| 2026-12-16 23:38 | nota | Host no live apos Enter as cegas (GRUB sem imagem, visor 00 verde). RAM 5600 = padrao. Entrando na BIOS para carregar Profile 6 |
| 2026-12-16 23:43 | nota | Profile 6 carregado e F10 lido inteiro e confirmado (6200/FCLK 2200, PPT 128 TDC 160 EDC 225, 90C, CO -25/-25). Aguardando boot |
| 2026-12-16 23:57 | nota | FINAL aplicada e conferida: Profile 6, 6200, 128W CO-25/-25, leitura 82.5, 0 erros. Host no Debian live (PVE nao foi iniciado). Etapa 2 encerrada pelo humano (OC nao compensa). |
| 2026-12-17 00:35 | nota | Perfis ROM 2,3,4,5 apagados a pedido do humano. Restam Profile 1 (pre-campanha) e Profile 6 (cpu128_co25, final). Campanha fechada como esta. |
| 2026-12-17 01:31 | nota | Profile 1 (pre-campanha) apagado a pedido do humano; copia antes_campanha.ocb no pendrive. Resta so Profile 6 cpu128_co25. |
| 2026-12-17 04:53 | nota | Humano pediu desligar PVE e Orange Pi (17/12). Host estava no Debian live; boot ainda com NVMe desabilitado (#1 USB CD/DVD): restaurar UEFI Hard Disk em #1 antes de subir o PVE. |
| 2026-12-17 18:44 | nota | 17/12: RTX 3090 no PCI_E1 e HDs SATA religados. BIOS = Profile 6 conferido (F10 Nothing Changed), depois IGD primario e boot UEFI Hard Disk/BBS proxmox (BBS estava Disabled e caia na BIOS). Profile 6 regravado ANTES de corrigir o BBS. Sem Memtest (humano pediu so voltar ao PVE). PVE no ar, 6200, 0 e |
| 2026-12-17 18:47 | nota | 17/12: chave SSH root do operador gravada no PVE a pedido do humano (keys/pve_root_ed25519). Conferido: RTX 3090 x16 16GT/s; rpool ok; bulk-storage ONLINE e importavel, NAO importado; VMs paradas; sem erros de kernel. |
| 2026-12-17 18:52 | bench pve-final-rtx3090: **MEDIDO** | leitura 82.2 GB/s;  |
| 2026-12-17 18:52 | nota | 17/12: bench no PVE (CT 9501) com Profile 6 + RTX 3090: leitura 82,2 GB/s, escrita 82,7, lat 70,8/74,6, 0 erros. Procedimento gravado em aprendizado/retomar-pve. |
| 2026-12-17 19:17 | nota | 17/12: VM 111 ligada a pedido do humano (sem hostpci). onboot segue 0. |
