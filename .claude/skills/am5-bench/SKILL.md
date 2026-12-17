---
name: am5-bench
description: Roda e interpreta a suíte de banda de memória e estabilidade do host PVE no CT pve-bench (9501). Use para medir uma configuração de BIOS, validar estabilidade, comparar resultados ou explicar um veredito.
---

# Medir e julgar

```bash
./bin/am5 run bench <label>      # toda volta (~5 min)
./bin/am5 run quick <label>      # só se o bench ganhou; em segundo plano: passa do limite de tempo do terminal
./bin/am5 compare <label> [ref]  # ref padrão = base da proposta
./bin/am5 rank
```
Quando usar cada perfil: "Quanto medir" na skill `am5-tuner`. O longo (`full`) só no fim de etapa e no vencedor.

| Perfil | Conteúdo | Tempo |
|---|---|---|
| bench | só medição | ~5 min |
| quick | RAM 2 min → medição → RAM 100 GB 10 min → y-cruncher VT3 5 min | ~25 min |
| full | RAM 2 min → medição → RAM 60 min → VT3+N63 30 min → stressapptest 30 min | ~2h15 |
| endurance | 4 × (RAM 60 + VT3/N63 30 + SAT 30) | 8 h |

O `run` faz sozinho: recusa host já com erro, libera as hugepages (88 GB reservados para a VM do servico de inferencia), espera a carga cair,
roda no CT de forma independente do SSH, vigia temperatura, e no fim compara boot, erros de kernel e ZFS.

## Métricas
| Métrica | Leitura |
|---|---|
| **leitura_GBs** | **alvo**. 16 threads nas cpus 0-15, a mesma afinidade da VM do servico de inferencia |
| leitura_CCD0/1_GBs | teto do link do CCD (~32 B × FCLK). 2133 → ~66,5. Abaixo disso, FCLK com problema |
| escrita_GBs, triad_MBs | secundárias |
| lat_CCD0/1_ns | desempate; o CCD1 é ~5 ns mais lento por natureza |

`MELHOR`/`PIOR` exige > 1% **e** faixas sem sobreposição. O resto é empate. Ganho entre 1% e 2% que decide uma etapa: confirme
com `run bench <label> --repetir` após outro boot, pois o treino da RAM varia.

## Vereditos
| Status | Significa |
|---|---|
| PASSOU | todos os testes do perfil, 0 erros. Vale só para esse perfil: `quick` não prova uso diário |
| MEDIDO | perfil bench: desempenho sem estabilidade |
| FALHOU | erro de dados/computação, kernel, ZFS ou reinício. **Um bit basta.** Não repita para ver se passa |
| CAIU | host sumiu por > 4 min. Trate como FALHOU; skill `am5-recovery` |
| TERMICO | DIMM ≥ 60 °C ou Tctl ≥ 95,5 °C. Inconclusivo |
| ERRO | ambiente (memória insuficiente no CT, binário ausente). Não diz nada da RAM |

## De onde vem o erro
- stress-ng ou stressapptest falha, VT3 passa → timings/tensão de DRAM, tREFI com calor.
- VT3 falha, RAM passa → FCLK, SoC ou VDDG.
- Banda por CCD cai sem erro após subir FCLK → FCLK instável com retransmissão.
- Tudo falha em segundos → mudança grande demais: volte à base.

## Cuidados
- Não compare configurações medidas com algo mais rodando no host.
- Não aumente `--mem-gb` acima de 100: falta de memória parece instabilidade.
- Logs brutos no CT: `/opt/bench/results/<label>.<perfil>.raw/`.
