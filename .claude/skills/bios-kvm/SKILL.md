---
name: bios-kvm
description: Opera a BIOS MSI Click BIOS X, o GRUB e o Memtest86+ do host PVE pela tela, com tools/bios.py (OCR local e teclado, sem gastar tokens) e o MCP do KVM. Use sempre que for entrar na BIOS, mudar ou conferir uma opção, salvar/carregar perfil OC ou acompanhar o Memtest.
---

# BIOS pelo KVM

## Primeiro o script, imagem só quando precisa
`tools/bios.py` captura a tela pelo One-KVM, lê com OCR local (tesseract) e manda teclas. Ele devolve JSON curto: use-o para
tudo o que for rotina. Capture imagem pelo MCP (ou `Read` em `runs/_atual/telas/ultima.jpg`) só:
- no diálogo do **F10** (obrigatório, uma vez por plano);
- quando o script disser que não leu algo, ou o resultado não fizer sentido;
- na **primeira visita**, para calibrar.

| Comando | Para quê |
|---|---|
| `tools/bios.py tela` | tipo de tela + texto (`bios`, `post`, `preta`, `sem-sinal`, `grub`, `memtest`, `pve`, `panic`) |
| `tools/bios.py esperar bios --del --timeout 900` | espera a BIOS, insistindo no Delete no POST; também `esperar pve`, `esperar texto:REGEX` |
| `tools/bios.py ler` | itens visíveis: nome, valor, qual está destacado |
| `tools/bios.py buscar "FCLK Frequency"` | Ctrl+F; lista o que achou |
| `tools/bios.py setar "FCLK Frequency" 2133` | busca, destaca, muda e **confere o valor lido** |
| `tools/bios.py aplicar <label>` / `revisar <label>` | a proposta inteira / F10 comparado com a proposta (não confirma) |
| `tools/bios.py memtest --min 15 --label <label>` | acompanha o Memtest; FALHOU no 1º erro, TRAVOU se o relógio parar |
| `tools/bios.py tecla f7` · `tecla down*3 enter` · `digitar 1.200` | teclas avulsas |

Erro do script não é erro da RAM. Se a falha foi no envio de teclas, a tecla pode ter chegado: rode `tela` antes de repetir.

## Primeira visita: calibrar (uma vez, com capturas)
Nada no script foi testado na BIOS real. Na primeira entrada, confira cada passo com uma captura e corrija `data/bios-ui.json`:
1. `tela` reconhece a BIOS como `bios`? Senão, ajuste o regex em `tipos`.
2. Advanced (F7) é o modo certo; em EZ, F7.
3. Ctrl+F: o campo de busca abre? A lista mostra valores? Como se chega ao resultado (`busca.ir_resultados`)?
4. `ler`: a linha destacada aparece com `sel: true`? Senão, ajuste `sel_delta` e `area_itens` (frações da tela).
5. Campo numérico: digitar o valor e Enter funciona? Tensão em volts (`1.200`) ou mV? Como se põe Auto (`numero.auto`)?
6. Lista: Enter abre um popup? Se não, use `+`/`-`.
7. F10: como é o diálogo e qual tecla confirma.
Registre o que mudou em `data/bios-ui.json` (`notas`) e o caminho real de cada opção em `aprendizado/msi-mapa/SKILL.md`;
publique com `./bin/am5 sync`.

## O KVM: One-KVM (MCP `one-kvm`)
| Ferramenta | Uso |
|---|---|
| `one_kvm_get_status` | sinal de vídeo, resolução, HID e **se há ATX** |
| `one_kvm_screenshot` | JPEG nativo; `quality: 90` para ler números |
| `one_kvm_execute_actions` | 1 a 32 ações; `return_screenshot: true` devolve a tela depois |
| `one_kvm_power` | `press_short`, `press_long`, `reset`. Só com ATX ligado aos pinos da placa (hoje **não** está) |

- Teclas: `a-z 0-9 enter esc tab space backspace delete up down left right home end pageup pagedown f1-f12`, com `ctrl shift alt`.
  `type` para `+`, `-` e `.`. Se a BIOS perder teclas, suba `hold_ms` (60 → 100).
- Limites: lote de até 30 s e 5 chamadas/s.
- Erro ou queda de conexão não prova que a ação não aconteceu: capture antes de repetir.

## Atalhos do Click BIOS X (manual MSI AM5 800)
| Tecla | Função |
|---|---|
| F7 | EZ Mode / Advanced |
| Ctrl+F | busca por nome (na busca só F2, F6, F10 e F12 funcionam) |
| + / − ou digitar | mudar valor |
| F2 / F3 | adicionar aos favoritos / abrir favoritos |
| F8 / F9 | carregar / salvar perfil OC (ROM ou USB FAT32) |
| F10 | salvar e reiniciar, com o **resumo das mudanças** |
| F12 | captura de tela para o pendrive |
| F6 | padrões de fábrica: **só no plano 0a** (etapas.md) |

Formatos: tensão na tela em volts (`1.200`), na proposta em mV (`1200`). Timing em Auto aparece ao lado do valor efetivo: anote-o,
pois o dump de EFI vars só mostra "Auto".

## Aplicar uma proposta
1. `tools/bios.py aplicar <label>`. Ele para no primeiro item que não conseguir conferir: resolva esse item à mão (captura) e
   continue com `setar` para os que faltam.
2. `tools/bios.py revisar <label>` e **olhe a captura do F10**. Compare item a item:
   - igual → confirme pelo MCP;
   - algo a mais, a menos ou ilegível → Esc, descubra o que é, corrija. Efeito automático de preset/EXPO é aceitável se fizer
     sentido; anote.
3. Nunca confirme uma caixa que não leu. fTPM/BitLocker: **N**.

## Perfil OC
F9 → escolha slot e nome curto (`SEGURO`, `TRABALHO`); antes de sobrescrever, leia o nome atual do slot. Salve também no USB.
Carregar: F8, selecione, confirme, e **confira FCLK, velocidade, SoC e tREFI** antes do F10.
Salve depois que a configuração foi aprovada, não antes de testar.

## Memtest86+
Com `--memtest`, o boot seguinte abre o Memtest sozinho. Se cair no menu do GRUB (5 s), escolha
*Memory test (memtest86+x64.efi)*, não a versão *serial console*.
- `tools/bios.py memtest --min 15 --label <label>` lê erros e relógio a cada 30 s e guarda a captura final em `runs/<label>/`.
- 15 min sem erro bastam como filtro: as falhas antigas apareceram em segundos. Não é prova de estabilidade.
- FALHOU: Esc e **Delete** para voltar à BIOS. Não deixe o PVE subir com essa RAM.
- Passou: Esc reinicia; o boot seguinte é o PVE.

## Proibido
M-Flash / atualização de BIOS, Secure Boot, TPM, Boot, Security, SATA/NVMe/RAID, Secure Erase, LN2, senha, F6 fora do plano
0a, e toda opção fora da proposta. No console do PVE: só olhar.
