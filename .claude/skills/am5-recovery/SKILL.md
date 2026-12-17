---
name: am5-recovery
description: Recupera o host PVE durante o tuning quando ele não volta, fica sem vídeo, reinicia em laço, trava no teste ou mostra erro de kernel/ZFS. Use quando am5 wait-up expirar, um run terminar em CAIU ou a telemetria mostrar erro.
---

# Recuperação

Primeiro **capture a tela** e anote (`./bin/am5 note`). Só depois aja.

## Sem vídeo após salvar a BIOS
1. Espere **15 min** contados. Treino de 128 GB é lento e pode reiniciar sozinho 2-3 vezes. Não corte energia antes disso.
2. Se voltar com aviso de falha de overclock/boot, entre na BIOS (a tecla está na tela), carregue o **último perfil aprovado**,
   confira os valores, F10. A configuração tentada está reprovada.
3. Passou de 15 min e o KVM tem energia: pressão longa (desliga), 30 s, toque curto. Espere mais 15 min. **No máximo 2 vezes.**
4. Continua morto, ou o KVM não tem energia: **pare e chame o humano** para o Clear CMOS (botão na placa), dizendo o que foi
   aplicado. Não há como fazer isso daqui.

## Depois de um Clear CMOS
Tudo volta ao padrão, e os slots de perfil podem ou não sobreviver. Na BIOS: se o perfil SEGURO existir, carregue-o. Se não:
refaça a base pelo `./bin/am5 bios diff dump-20261209-padrao-1.A93 <label do chão>` e por "Estado da plataforma a preservar" do
`historico.md`. Restaurar esses itens de plataforma é permitido, mesmo fora do `limits.json`, e só para os valores listados lá.

## Vídeo ok, PVE não responde no SSH
Capture a tela:
| Tela | Ação |
|---|---|
| Memtest | é o esperado após `--memtest`; siga a skill `bios-kvm` |
| GRUB parado | Enter na primeira entrada |
| login do PVE | rede ainda subindo: espere 3 min. Persistiu: chame o humano |
| kernel panic / oops / erro de ZFS ao importar | **RAM reprovada.** Não insista no boot: volte à BIOS e carregue o perfil aprovado |
| initramfs / prompt de emergência | não digite nada; BIOS, perfil aprovado, um boot. Persistiu: chame o humano |

Travado: se houver energia no KVM, desligue por pressão longa e entre direto na BIOS (Delete). Não deixe subir de novo com a
mesma configuração.

## Run terminou em CAIU
`./bin/am5 wait-up`. O host pode ter reiniciado sozinho (`panic=10`) **com a configuração ruim ainda ativa**: vá logo para
`./bin/am5 reboot-bios` e carregue o perfil aprovado. Depois, já no perfil bom, veja `./bin/am5 status`.

## Erro de ZFS (qualquer contador > 0, DEGRADED, "data errors")
1. Nenhum teste a mais. Volte ao perfil aprovado pela BIOS.
2. Com ele, `./bin/am5 scrub` e espere terminar.
3. **Encerre a busca e chame o humano**, mesmo se o scrub corrigir. `zpool clear` e restauração são decisão dele.

## Host recusa reboot
O `am5-hostctl` recusa com VM ligada, pool extra importado, benchmark ativo ou sem campanha. A recusa está certa: resolva a causa
com o humano, não contorne pelo botão do KVM.
