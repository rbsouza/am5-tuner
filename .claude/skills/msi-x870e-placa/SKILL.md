---
name: msi-x870e-placa
description: Consulta rápida da placa MSI MPG X870E EDGE TI WIFI (MS-7E59, BIOS 7E59 1.A93) com 9950X3D e 2x64 GB DDR5 - o que significam o visor de 2 dígitos (EZ Digi-Debug) e os 4 LEDs EZ Debug (CPU, DRAM, VGA, BOOT), quanto esperar, Clear CMOS, botões, jumpers e treino de memória. Use sempre que o humano mandar foto ou relato de código/LED, ou quando o host não der vídeo ou não passar no POST.
---

# Placa MSI X870E EDGE TI: visor e LEDs

Fontes: **[M p.X]** manual oficial da placa, **[B p.X]** guia de BIOS AM5 da MSI, **[AMI p.X]** tabela AMI genérica (não é desta
placa), **[local]** visto nesta máquina ou regra da campanha, **[busca]** resumo de busca (página não aberta). Links no fim.

## Decisão rápida
A coluna "O que fazer", quando sem [local], é recomendação nossa (inferência), não texto do manual.
Primeiro anote **código + LED aceso + há quanto tempo está parado** (código que muda = ainda andando: espere).

| Visor / LED | Significado | O que fazer | Quanto esperar |
|---|---|---|---|
| **00 + amarelo** | 00 não está na tabela MSI [M p.59-63]; AMI: "Not used" [AMI p.7]. Amarelo = DRAM [M p.58]. Aqui: **não passa no POST** (tRDRDSD=5) [local] | Mudança de RAM reprovada. Só Clear CMOS recuperou; pedir ao humano, depois F8 no Profile 2 | 15 min antes de declarar; ciclo de 30 s não resolveu [local] |
| **00 + verde** | Não documentado. Aqui: não é trava, é imagem/mídia [local, `campanha-licoes`] | `destravar`; se for o GRUB do live sem imagem, Enter às cegas. **Não** faça Clear CMOS | conferir rede/imagem |
| **15** (com ou sem verde) | "Pre-memory System Agent initialization" [M p.60]. No AM5, é onde aparece o treino de memória [busca] | **Esperar.** Visto com LED verde após Clear CMOS, antes de a BIOS aparecer [local] | até 15 min |
| **4A + amarelo** | **Não documentado** pela MSI (a tabela pula de 3E para 4F) [M p.60]; AMI: faixa OEM pós-memória 3F-4E [AMI p.8]. Aqui: **não passa** (tRAS=64/tRC=108) [local]. **Atenção:** apesar do "pós-memória" genérico, veio com LED DRAM e reprovou: não conclua que a RAM passou | Mudança de RAM reprovada. Só Clear CMOS recuperou | 15 min antes de declarar |
| **64 / 65** | "CPU DXE initialization (CPU module specific)" [M p.60]: fase DXE, depois da PEI/memória. Não diz se a RAM está boa: 64 veio após mudança de RAM (s16) e pediu Clear CMOS; 65 veio ao religar com a s9 já aprovada [local] | Parado: humano (ou tomada) corta a energia 30 s; 2x seguidas: Clear CMOS [local] | 15 min |
| **A0** | "IDE initialization is started" [M p.61] | Passagem normal. Parado: suspeitar de armazenamento/USB (inferência); tirar mídia USB recém-posta | 15 min |
| **A2** | "IDE Detect" [M p.61] | Igual a A0 | 15 min |
| **AA** | ACPI, interrupções em modo APIC: **SO já assumiu** [M p.63]. Durante o POST: não documentado pela MSI | Normal. Sem vídeo/rede com AA: problema é do SO ou da rede, não de POST | - |
| **b2** | "Legacy Option ROM Initialization" [M p.62] (não confundir com o slot B2) | Normal de passagem | 15 min se parado |
| **b4** | "USB hot plug" [M p.62] | Evento USB (ex.: teclado/mídia do KVM, inferência). Com SO no ar, ignorar | - |
| 10 (2ª entrada) | "Memory not installed" [M p.60] (a 1ª é "PEI Core is started") | Se parado com amarelo: humano reassenta os pentes em A2/B2 [M p.32-33] | - |
| 2B-2F | Memória: SPD, detecção, timings, configuração [M p.60] | Treinando: esperar. Sempre no mesmo com amarelo: reprovado | 15 min |
| 31-3E, 4F | Memória instalada / pós-memória / início do DXE [M p.60] | Esperar | 15 min se parado |
| 59 | Fora da tabela MSI; AMI: microcode não encontrado ou falhou [AMI p.9]. Visto aqui em trava após reboot [local] | Cortar energia 30 s; 2x: Clear CMOS. Não trocar BIOS | 15 min |
| 60 / 61 | DXE Core / NVRAM [M p.60]. Visto alternando em trava; 2º ciclo não resolveu [local] | Clear CMOS se o ciclo de energia falhar | 15 min |
| 90-99, 9A-9D | BDS, PCI, console, USB [M p.61] | Passagem normal | - |
| A9 / AB | Início do Setup / Setup esperando tecla [M p.61-62] | **Está na BIOS.** Sem imagem: é KVM/vídeo, não POST | - |
| AD / AF | Ready To Boot / saída para o SO [M p.62] | Normal | - |
| D0-D2 | Erro de CPU / System Agent / PCH [M p.62] | Parar e avisar o humano | - |
| D4, D5 | Falta de recurso PCI / Option ROM [M p.62] | Revisar mudança de PCIe/boot; avisar | - |
| D6, D7 | Sem console de saída / entrada [M p.62] | Conferir GPU, vídeo e USB do KVM | - |
| D9, DA | Falha ao carregar / iniciar a opção de boot [M p.62] | Conferir ordem de boot e mídia | - |
| DB | Falha de gravação de flash [M p.62] | **Parar.** Chamar o humano | - |
| F0-FF | Recuperação de firmware [M p.63] | **Parar.** Chamar o humano; não gravar nada | - |
| outro | Ver [codigos.md](codigos.md) | Fora da tabela: não documentado, não inventar | 15 min |

"15 min" é regra local: treino de 128 GB é lento e pode reiniciar sozinho 2-3 vezes; não cortar energia antes [local,
`am5-recovery`]. No máximo 2 ciclos de energia; depois, Clear CMOS pelo humano [local, `am5-recovery`].

## LEDs EZ Debug [M p.58]
| LED | Cor | Aceso indica |
|---|---|---|
| CPU | **vermelho** | CPU não detectada ou falhou |
| DRAM | **amarelo** | DRAM não detectada ou falhou |
| VGA | **branco** | GPU não detectada ou falhou |
| BOOT | **verde** | Dispositivo de boot não detectado ou falhou |

- Se o LED pode acender só de passagem durante o POST: não documentado no manual. Julgue pelo tempo parado.
- **Conflito:** 15 + verde. No manual verde = dispositivo de boot, mas 15 é fase pré-memória [M p.58, p.60]. Aqui não era falha [local].
- 00/4A + amarelo batem com o manual (amarelo = DRAM).
- **LED_SW1** na placa liga/desliga "todos os LEDs" [M p.58]; se inclui os de debug e o visor: não documentado.
  Se o humano disser que está tudo apagado, peça para conferir.

## Ler foto
- `b` e `d` são minúsculos: b2 = B2. Desconfie de b/6, d/0, 5/S. Glifos (imagem) em [M p.59].
- Fases: SEC (início), PEI (**memória**), DXE (hardware), BDS (setup/boot) [M p.59].
- Depois do boot o visor usa códigos ACPI (01-05, 10, 20, 30, 40, AC, AA), que repetem números do POST [M p.63].

## Clear CMOS (só o humano; o agente pede)
1. **Botão no painel traseiro** (item 1): máquina desligada, segurar 5-10 s [M p.24, p.71].
2. **Jumper JBAT1** na placa: desligar e tirar da tomada, curtar 5-10 s, retirar, religar [M p.52; posição no diagrama p.29].

Depois: BIOS de fábrica. F8 -> **Profile 2** (nunca o Profile 1), conferir o F10 inteiro (ver `campanha-licoes`) [local].

## Outros botões e jumpers
- **Flash BIOS button** (traseiro, item 9): **PROIBIDO usar**; grava a BIOS até sem CPU/RAM [M p.24, p.72]. Ao pedir Clear CMOS,
  diga "item 1, Clear CMOS, **não** o Flash BIOS". M-Flash (Ctrl+F5) também é proibido [M p.71].
- **JOCFS1 (Safe Boot):** habilitado, sobe com os padrões e PCIe da CPU em modo mais baixo [M p.48]. Alternativa a sugerir ao
  humano; **não testado aqui**; se preserva as configurações salvas depois de desabilitar: não documentado.
- Power/Reset: conector JFP1 do painel frontal [M p.46]; botão power/reset na própria placa: não listado no manual.

## Treino de memória no AM5 (128 GB)
| Ponto | Valor |
|---|---|
| Tempo oficial MSI para 2x64 GB | **não documentado** |
| Regra desta máquina | esperar 15 min [local] |
| Comunidade AM5 | 5 a 15 min no 1º boot [busca: ROG]; ~400 s com 128 GB [busca: AnandTech] |
| Outra marca (ASRock, 2022, BIOS depois corrigida) | ~100 s (2x16) a 400+ s (4x32) [busca: TechSpot] |

- Retreina após Clear CMOS ou mudança de RAM; o 1º boot é o mais longo [busca].
- **Memory Context Restore:** reaproveita o treino e encurta o POST [B p.32]. Aqui: **deixar Auto** (Disabled, com Power Down
  Disabled, travou reboots) [local].
- **Power Down Enable** [B p.37]: deixar Auto [local].
- **Contador de tentativas de treino / Memory Retry Count:** não documentado para esta placa (não está em [M] nem em [B]).
  Não conte com retorno automático ao padrão: aqui não houve nos casos 00 e 4A [local].

## Links
- [M] https://download-2.msi.com/archive/mnu_exe/mb/MPGX870EEDGETIWIFI_English.pdf
- [B] https://download-2.msi.com/archive/mnu_exe/mb/AMDAM5BIOS.pdf (genérico AM5)
- [AMI] https://www.supermicro.com/manuals/other/AMI_AptioV_BIOS_POST_Codes_for_SM_Motherboards.pdf (AMI Aptio V rev. 2.04)
- [busca] ROG: https://rog-forum.asus.com/t5/amd-800-series/understanding-memory-training-on-amd-am5-motherboards-q-code-15/td-p/1099400
  · AnandTech: https://forums.anandtech.com/threads/just-built-a-new-computer-and-its-taking-quite-long-to-boot.2607354/post-40856101
  · TechSpot: https://www.techspot.com/news/95935-asrock-creates-new-am5-bios-resolve-previously-reported.html
