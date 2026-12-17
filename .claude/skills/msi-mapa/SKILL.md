---
name: msi-mapa
description: Mapa da Click BIOS X (MSI X870E EDGE TI, BIOS 1.A93) - contagens de down de cada opcao da campanha a partir da fabrica, busca, F10, F9/F8 (perfil ROM e pendrive), ordem de boot, ventoinha e coordenadas de clique. Leia antes de tocar na BIOS pelo KVM.
---

# Mapa da Click BIOS X (1.A93)

**[medido]** = visto na tela/F10. **[derivado]** = deduzido da lista, confirme no F10. Coordenadas em fracao da tela
1920x1080, para `tools/kvm.py clicar X Y` (move, move, clica: a BIOS atrasa um passo e o clique sem mover antes cai na
posicao anterior do ponteiro). Coordenadas envelhecem quando a pagina rola: confira a foto.

## Como mudar um item (o que funciona)
- **Lista:** `buscar "Nome"` -> `down` (foca o resultado) -> `enter` (abre o popup **no valor atual**) -> `down*N`/`up*N`
  -> `enter`. `tools/bios-lote.py` faz isso em lote.
- **Numero:** `buscar "Nome"` -> `down` -> digitar -> `enter`. `auto` digitado volta a Auto. Tensao em volts, 3 casas.
- **F10 funciona dentro da busca** e mostra o diff; nao precisa sair. (Esc na busca NAO descartou mudancas em 13/12:
  o `buscar` manda Esc a cada item e os 28 chegaram ao F10.)
- `aplicar`/`setar` do bios.py falham em listas longas e tensoes (OCR perde a faixa rosa); nao insista neles.
- Cada busca leva ~1 min quando a BIOS esta lenta: lotes em segundo plano.

## Contagens a partir do padrao de fabrica (13/12, F10 conferido: runs/s17-final/f10-*.jpg)
| Busca | Fabrica -> alvo | Teclas no popup |
|---|---|---|
| `EXPO` | Disabled -> Enabled (Profile 1) | down [medido] |
| `High-Efficiency Mode` | Auto -> Enabled (faz surgir o Preset) | down [medido] |
| `Memory Timing Preset` | Auto -> Balance (Auto, Tightest, Tighter, Balance, Relax) | down*3 [medido] |
| `DRAM Speed` | Auto -> 6200 | down*18 [medido]; 6400 = down*19; de 6200 p/ 6400 down, volta up [medido] |
| `FCLK Frequency` | Auto -> 2200 | up*20 (lista circular: up de Auto vai a 3000) [medido]; 2133 = down*49 [medido]; 2133<->2200 = 2 passos |
| `UCLK DIV1 MODE` | Auto -> UCLK=MEMCLK | down [medido] |
| `CPU NB/SoC Voltage` | Auto -> Override Mode | down*2 [medido]; o valor vai em `Override CPU NB/SoC Voltage` (numero) |
| `Restore after AC Power Loss` | Power off -> Power On | down [medido] |
| `SR-IOV Support` | Disabled -> Enabled | down [medido] |
| `IOMMU` | Compatible Mode -> Enabled | down*2 [medido] |
| `PCIe ARI Support` / `PCIe ARI Enumeration` | Auto -> Enabled | down*2 cada [medido] |
| `Power Supply Idle Control` | Auto -> Typical Current Idle | down*2 [medido] |
| `BankSwapMode` | Auto -> Swap CPU | down*2 [medido] |
| `Address Hash Bank` / `Address Hash CS` | Auto -> Disabled | down cada [medido] |
| `Memory Context Restore`, `Power Down Enable` | Auto, Disabled, Enabled | **deixe Auto** (Disabled travou reboots) |

Numericos pela busca [medidos]: `Override CPU NB/SoC Voltage`, `tRFC1`, `tRFC2`, `tRFCSB`, `tREFI`, `tRTP`, `tRRDL`, `tFAW`,
`tRDRDSCL`, `tRDRDSD`, `tCL`, `tRCDRD` + `tRCDWR` (**tRCD da proposta = os dois**), `tRP`, `DRAM Voltage`,
`DRAM VDDQ Voltage`, `CPU VDDIO Voltage` (muda `VDDIO Ctrl` para Separate sozinho).
Balance muda sozinho tWR 60, tRTP 12, tRRDL 10, tRRDS 4, tFAW 28, tWTRL 28, tWTRS 5: extras esperados no F10.
Lote pronto a partir da fabrica: `tools/lotes/s17-de-fabrica.lote`.

## F10 (Save configuration and exit?)
- Linhas `Nome: [de]->[para]` com unidade (`[32767 T]`, `[1.2500 V]`); compare so o `para`. Item que ja estava no alvo
  nao aparece. `AMD EXPO` aparece como `EXPO`; SoC aparece em duas linhas (modo + Override).
- Rolar: `down*4` por pagina ou `kvm.py acao '[{"type":"scroll","x":0.5,"y":0.5,"vertical_steps":-3}]'`.
- Foco inicial em **Yes**: Enter salva. No = (0.4365, 0.754); X fecha. `revisar` fecha o dialogo depois de ler: reabra.
- Plano com F6 mostra `Secure Boot`: so o 0a libera (`revisar --permitir`).

## Perfil OC: F9 salvar / F8 carregar (verificado 13/12)
- O F9 grava a config **ativa** (salva). Gravar com mudancas pendentes guarda a anterior (13/12 03:05: prévia 5600).
  Grave depois do boot da config aprovada, entrando de novo na BIOS.
- **Salvar no ROM:** F9 -> o cursor comeca no **Profile 1 (do humano, 21/11): nao aperte Enter ali** -> `kvm.py clicar
  0.186 0.228` (Profile 2) -> dialogo com nome padrao (data/hora) -> **Enter** (o clique no Ok nao pega) -> a linha
  passa a "Profile 2 - <data>" e a previa "File: DRAM Speed" mostra a velocidade nova (6200).
- **Pendrive de boot = USB comum desde 14/12 (noite):** uma particao FAT32 de 55,9 GB (`AM5`, `/dev/sda1`) com o Debian
  live, o kit e os perfis; shim original, boota com Secure Boot ligado (testado no emulador) ou desligado (placa).
  F9/F8 listam o pendrive como FAT32. Salvar: `[Save]` = clique (0.126, 0.634) + Enter -> nome -> Enter (**o cursor nasce
  no Profile 1: nunca Enter antes do clique**). Carregar: F8, seta para baixo ate o `.ocb`, clique nele, Enter no Yes.
  Verificado: F8 de `s6200_v0.ocb` -> F10 "Nothing Changed!". Cabem varios perfis, um nome por arquivo, na raiz.
  Na ordem de boot ele agora entra como **USB Hard Disk** (ja estava no #3; nada foi mudado).
  Voltar ao formato antigo (ISO): `/root/am5-backups/pendrive-kingston/disco-primeiro-1MiB.bin` (setores 0-79) e
  `disco-setor-3953311.bin` (setor 3953311); a particao antiga volta a ser a 3a.
- **Carregar (F8):** escolher Profile 2, confirmar, e conferir o F10 inteiro: RAM, tensoes, plataforma, boot e ventoinha
  (se o perfil nao trouxer algum, aplique a mao). Profile 1 so com ordem do humano.

## Telas por mouse
- **Barra do topo (Advanced), y = 0.109:** 0.597 = M-Flash [derivado do icone] (**proibido, nao clicar**); 0.628 = Hardware
  Monitor; 0.659 = MSI Performance Preset (nao clicar); 0.722 = Favoritos [derivado]; 0.753 = BIOS Log (so lista mudancas pendentes; nao ha
  log de falha de POST).
- **Ventoinha da CPU fixa:** a busca nao acha ventoinhas. Hardware Monitor (0.628, 0.109) -> CPU Fan 1 ja selecionado ->
  toggle `Smart Fan Mode` (0.371, 0.109) -> rotacao sobe -> fechar no X (0.967, 0.054). F10 mostra
  `CPU Fan 1 Smart Fan Control: [Enabled]->[Disabled]`. Curva original: 0C 20%, 45C 35%, 65C 70%, 80C 100%, fonte CPU Core.
- **Ordem de boot** (so com autorizacao do humano; dada em 12/12 para o pendrive): menu esquerdo Boot (0.066, 0.391);
  Boot Option #1 (0.613, 0.537) -> popup: UEFI Hard Disk, CD/DVD, USB Hard Disk, **USB CD/DVD** (o pendrive Kingston
  aparece assim), USB Key, USB Floppy, Network, Disabled. #1 = USB CD/DVD (`down*3` de Hard Disk) **troca de lugar** com
  quem o tinha: o Hard Disk (NVMe) vai para o #4. Depois foque o #4 e `enter`, `down*7`, `enter` = Disabled (clique no
  item do popup nao pegou). Conferir no F10: `Boot Option #1 ...->[UEFI USB CD/DVD]` e `#4 ...->[Disabled]`.
  Original (restaurar antes do PVE): #1 UEFI Hard Disk (NVMe), #2 CD/DVD, #3 USB Hard Disk, #4 USB CD/DVD, #5 USB Key, #6 USB Floppy, #7 Network.
- Menu esquerdo (Advanced), x = 0.066: System Status 0.19, Advanced 0.241, Overclocking 0.291, Security 0.341 (proibido),
  Boot 0.391, Save & Exit 0.441.

## Armadilhas
| Armadilha | O que fazer |
|---|---|
| Esc na pagina principal | abre **Discard Changes and Exit** com foco em Ok (= descartar): `left`, ver Cancel, Enter |
| Ctrl+F com foco em campo numerico | nao abre a busca e o texto vai para o campo (ja zerou o SoC): `left` antes |
| `Memory Try It !` (abaixo do Preset) | nunca abrir (lista de combos) |
| HEM / EXPO Enabled | fazem surgir linhas e deslocam a pagina Overclocking: navegue pela busca, nao por contagem na pagina |
| F6 | liga o Secure Boot; so no plano 0a |
| Capturas logo apos tecla | barras/sem-sinal: repetir a captura, nao a tecla |
| GRUB do live -> Utilities -> UEFI Firmware Settings | travou o POST em 12/12: entre na BIOS com `kvm.py entrar-bios` |
| `tela` diz `bios` no menu GRUB do live | ja aconteceu; `kvm.py` confere o estado e o texto antes de aceitar |
