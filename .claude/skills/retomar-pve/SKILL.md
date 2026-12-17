---
name: retomar-pve
description: Ajustes obrigatorios na BIOS depois de carregar o perfil cpu128_co25 (pendrive .ocb ou ROM 6) para o Proxmox voltar a subir. Use apos Clear CMOS, F8 de perfil, ou quando o host cair na BIOS em vez de dar boot.
---
# Retomar o PVE depois de carregar o perfil

O perfil foi criado na campanha, com o boot pelo pendrive. **So carregar e salvar nao sobe o Proxmox.**
Feito e conferido em 17/12/2026 (BIOS 1.A93, RTX 3090 no PCI_E1, 4 HDs SATA, NVMe em M2_1).

## Passos
1. Na BIOS (Delete), F8 -> USB -> `cpu128_co25.ocb` (ou ROM `Profile 6 - cpu128_co25`). Nao usar `cpu200_co30.ocb`.
2. **Video:** Ctrl+F `graphic` -> `Initiate Graphic Adapter` = **IGD** (o perfil traz PEG).
3. **Ordem de boot** (menu Boot):
   - `Boot Option #1` = **UEFI Hard Disk** (o perfil traz UEFI USB CD/DVD)
   - `Boot Option #4` = **UEFI USB CD/DVD** (o perfil traz Disabled)
4. **Disco** (Boot, fim da pagina -> `UEFI Hard Disk Drive BBS Priorities`):
   - `#1` = **proxmox**
   - `#2` = **UEFI OS (M2_1 : WD_BLACK SN770 500GB)**
   - Os dois em Disabled = a maquina salva, reinicia e **volta para a BIOS**.
5. **PCIe:** `PCI_E1 Lanes Configuration` = **Auto** (= x16; `x8+x8` divide o slot).
6. **Protecao DMA** (Ctrl+F `DMA`): `Pre-boot DMA Protection` = **Disabled** e `Kernel DMA Protection Indicator` = **Disabled**.
   Em Auto, nesta maquina, o passthrough da GPU falhou (`rejecting configuring the device without a 1:1 mapping`).
   O reset de fabrica volta para Auto. Desligar reduz a protecao contra dispositivo malicioso durante o boot.
7. F10: ler o resumo e confirmar. Tire o pendrive.

## Conferir depois de subir
```bash
ssh -i /root/pve/keys/pve_root_ed25519 -o IdentitiesOnly=yes -o UserKnownHostsFile=/root/pve/keys/known_hosts root@192.168.1.2 \
  'dmidecode -t 17 | grep "Configured Memory Speed"; lspci -vv -s 01:00.0 | grep LnkSta:; zpool status -x; journalctl -k -b -p err --no-pager | tail'
```
Esperado: 6200 MT/s, `Width x16`, pools saudaveis, sem erros. O `bulk-storage` nao e importado sozinho: so a pedido do humano.

## No KVM
- Cliques na BIOS as vezes precisam ser repetidos; depois de arrastar ou rolar a captura vira barras coloridas:
  `systemctl restart one-kvm.service`.
- A lista BBS fica abaixo de `Boot Option #7`: arrastar a barra de rolagem (x=0.725, de y=0.35 a 0.85); a roda nao rola.
