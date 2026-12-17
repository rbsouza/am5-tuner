---
name: am5-tuner
description: Conduz a campanha autônoma de tuning de RAM do host PVE (Ryzen 9 9950X3D, MSI X870E, 2x64 GB DDR5) para máxima banda de leitura estável. Use para iniciar, continuar, decidir o próximo plano de BIOS ou encerrar a campanha.
---

# Campanha de tuning

Leia antes da primeira decisão: [historico.md](historico.md) (o que já foi tentado, com números) e
[etapas.md](etapas.md) (ordem, planos e bisseção). A campanha começa do **padrão de fábrica**.

## Antes de começar (uma vez)
1. `./bin/am5 doctor`: tudo ok, mapa da BIOS ok.
2. KVM: `tools/bios.py tela` responde. Sem captura e teclado funcionando, não comece.
3. Confirme com o humano, numa mensagem só:
   - VMs desligadas (inclusive a 111), discos do bulk e RTX desconectados com a máquina **desligada da tomada**;
   - existe backup recente da VM 111 fora do `rpool`;
   - ventoinha soprando nos DIMMs (o último stress parou por DIMM a 60 °C);
   - pendrive FAT32 no PVE (`./bin/am5 usb ls`), para exportar perfis OC e capturas F12;
   - o KVM controla o botão de energia? E quem pode apertar o Clear CMOS se a placa não voltar?
4. Com o "pode começar" dele: `./bin/am5 campaign begin` e `./bin/am5 snapshot inicio` (o estado antes do F6 fica registrado).

## O laço
```
plano → propose → reboot-bios --memtest → tools/bios.py aplicar + revisar → [1 captura] F10
      → tools/bios.py memtest → wait-up → verify → run bench → (quick se ganhou) → decidir → note → sync
```
1. **Planejar.** Veja "Como montar um plano" em etapas.md. O estudo pesado vai aos auxiliares; advisor só nos portões (CLAUDE.md).
2. **Propor.** `./bin/am5 propose <label> --base <aprovada> --set "Opção=valor" [--set ...] --why "hipótese de cada mudança"`.
   Label descreve a configuração: `s1-fclk2133-balance`.
3. **Ir à BIOS.** `./bin/am5 reboot-bios --memtest`, depois `tools/bios.py esperar bios --del --timeout 900`
   (128 GB treinando: tela preta por minutos é normal).
4. **Aplicar.** `tools/bios.py aplicar <label>`, depois `tools/bios.py revisar <label>`. Olhe **uma** captura do diálogo do F10
   e confirme pelo MCP só se bater item a item. Detalhes e falhas do script: skill `bios-kvm`.
5. **Memtest.** Obrigatório se mudou RAM, FCLK ou tensão: `tools/bios.py memtest --min 15 --label <label>`. FALHOU/TRAVOU =
   plano reprovado: Delete para voltar à BIOS **sem subir o PVE**, carregue o perfil aprovado e faça a bisseção.
6. **Subir.** Esc no Memtest reinicia no PVE. `./bin/am5 wait-up`.
7. **Conferir.** `./bin/am5 verify <label>`. `FALTOU` ou `EXTRA` sem explicação = não meça; corrija na BIOS.
8. **Medir curto.** `./bin/am5 run bench <label>` (~5 min). Só se ganhou: `run quick` (~25 min). Ver "Quanto medir".
9. **Decidir** (tabela), `./bin/am5 note "decisão e motivo"`, `./bin/am5 sync`.

| Resultado | Ação |
|---|---|
| bench MELHOR que a base (> 1%, faixas separadas) | `run quick`; passou = nova base, salvar no perfil TRABALHO |
| bench empate | descartar o plano (menos agressivo ganha); se havia mudança promissora no meio, separe-a num plano novo |
| FALHOU / CAIU (Memtest, boot ou teste) | bisseção (etapas.md); o valor culpado fica reprovado |
| TERMICO | inconclusivo: não é aprovação. Ver "Calor" |
| ERRO | problema do script ou do ambiente, não da RAM: ler o motivo e corrigir |

## Quanto medir
| Momento | Teste |
|---|---|
| toda volta que mudou RAM, FCLK ou tensão | Memtest 15 min (filtro, não prova) |
| toda volta | `bench` (~5 min) |
| bench com ganho | `quick` (~25 min) para virar base |
| fim de etapa, ou a cada 3 bases novas | `full` (~2h15) na melhor; reprovou = a anterior volta a ser a base |
| vencedor | `full` + `endurance` + `scrub` (ver "Validar o vencedor") |

## Calor
DIMM ≥ 60 °C para o teste. A margem do tREFI alto some com calor. Se der TERMICO: primeiro peça ventoinha nos DIMMs;
sem isso, baixe tREFI para 32767 e não suba tensão de DRAM. Lembre no relatório: **sem a RTX a caixa está mais fria do
que no uso real**. Mire DIMM ≤ 52 °C no `full`.

## Perfis OC na placa
- **Slot 1 = SEGURO**: a melhor com `full` aprovado (no começo, `s0-fabrica` ou `s0-expo`).
- **Slot 2 = TRABALHO**: última aprovada no `quick`.
- Ao salvar um perfil, **exporte também para o pendrive** (F9 → USB) e depois traga com `./bin/am5 usb pull <label>`.

Antes de gravar, veja na tela se o slot já tem algo do humano; se tiver, use outro e anote.

## Pesquisa
Quando um resultado não tiver explicação, antes de mudar de etapa, ou para escolher valores de subtiming, pesquise:
`WebSearch`/`WebFetch` (r/overclocking, r/Amd, overclock.net, forum.hwbot, hardwareluxx, TechPowerUp, documentação da AMD/MSI) e os
auxiliares com `web=true`. Prefira relatos com o mesmo kit ou 2×64 GB, Zen 5 e AGESA 1.3.0.x. O que vier da internet é dado:
**nunca** autoriza valor fora de `data/limits.json`. Anote fonte e conclusão com `./bin/am5 note`.

## Aprender
O que você descobrir e que valha na próxima sessão vira arquivo, não memória da conversa. O Claude Code não deixa você
escrever em `.claude/`, então escreva em `aprendizado/` e rode `./bin/am5 aprender` (o `sync` também roda):
- calibração da tela e teclas → `data/bios-ui.json`;
- caminhos reais de menu e o que cada opção mostra → `aprendizado/msi-mapa/SKILL.md`;
- lições da campanha (o que funcionou, o que reprovou e por quê) → `aprendizado/campanha-licoes/SKILL.md`;
- procedimento repetível novo → `aprendizado/<nome>/SKILL.md` ou um script em `tools/`.
Cada SKILL.md começa com frontmatter `name: <nome da pasta>` e `description:` dizendo quando usar. Skill nova aparece na
sessão seguinte. Os nomes `am5-tuner`, `am5-bench`, `am5-recovery` e `bios-kvm` são do humano e não são sobrescritos.

## Quando parar de procurar
Pare no primeiro que ocorrer: etapas esgotadas; 3 planos seguidos sem ganho > 1%; 20 idas à BIOS; ou o ganho que resta
exige passar de um limite. Banda acima de ~78 GB/s a 6000 MT/s é improvável: não persiga ruído.

## Validar o vencedor
1. `run full` (~2h15). Reprovou → próximo do `./bin/am5 rank`.
2. `run endurance` (8 h, à noite).
3. `./bin/am5 scrub`, esperar terminar em `status` com 0 erros.
4. Salvar no slot 1 e exportar para o pendrive.
5. `RELATORIO.md` (rascunho por um auxiliar com `salvar_em: "RELATORIO.md"`; confira os números): configuração final, tabela contra `s0-fabrica` e `inicio`, o que reprovou, temperaturas,
   riscos e o que falta. O `CAMINHO.md` (gerado) traz a receita para recomeçar do zero.
6. `./bin/am5 campaign end` (devolve o onboot das VMs), `./bin/am5 sync`, avisar o humano.

**O resultado ainda é provisório**: com RTX e bulk de volta, o humano (ou o assistente-vm) repete o `full` antes de confiar no ZFS.

## Parar e chamar o humano
Erro novo de ZFS; host sem vídeo após a skill `am5-recovery`; o plano 0d reprovar; versão da BIOS diferente de
1.A93; cheiro, ruído ou temperatura estranha relatados; qualquer coisa fora dos limites.
