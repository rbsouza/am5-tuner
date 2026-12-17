# am5-tuner — um agente de IA tunando a BIOS de um AM5 pela tela

Um [Claude Code](https://claude.com/claude-code) rodando numa máquina externa (um SBC com KVM-over-IP) entra na BIOS,
muda um ajuste, reinicia, mede, decide e repete. Ninguém fica no teclado; o humano é chamado para o que é físico
(Clear CMOS, trocar hardware) e para as decisões que são dele.

## O que saiu

Ryzen 9 9950X3D · MSI MPG X870E EDGE TI WIFI (BIOS 1.A93) · 2×64 GB DDR5 · cooler a ar · Proxmox VE.

| RAM | Fábrica | Final | Diferença |
|---|---|---|---|
| Leitura (GB/s) | 60,2 | 82,2 | +37% |
| Latência, CCD0 (ns) | 96 | 71 | −26% |

| CPU, todos os núcleos | Fábrica | Final (128 W, CO −25) | Diferença |
|---|---|---|---|
| Consumo do pacote | 200 W | 128 W | −36% |
| Temperatura (Tctl) | 95 °C | ~66 °C | ~−30 °C |
| Inteiros, 32 threads (bogo ops/s) | 83 782 | 80 023 | −4,5% |
| y-cruncher (s, menor é melhor) | 36,2 | 36,6 | −1% |

Detalhes, método de medição e ressalvas em [docs/RESULTADOS.md](docs/RESULTADOS.md).
Como o agente trabalha e onde ele errou: [docs/METODO.md](docs/METODO.md).

> **Aviso.** Os valores são **desta** amostra de CPU, placa e memória. Copiá-los pode não dar boot ou, pior,
> dar boot e corromper dados em silêncio. As tensões estão acima da especificação de fábrica. Use o método, meça
> a sua máquina e tenha backup. Sem garantia de qualquer tipo.

## Peças

| Pasta | Conteúdo |
|---|---|
| `CLAUDE.md` | as instruções do agente: objetivo, papéis e regras que não se negociam |
| `.claude/skills/` | o que o agente sabe: laço de tuning, mapa da BIOS, códigos de POST, recuperação |
| `tools/bios.py` | lê a tela da BIOS com OCR local e digita pelo KVM, sem gastar tokens |
| `tools/live/` | testes num Debian live, sem tocar no disco do sistema |
| `bin/am5` | propor → validar limites → medir → comparar → diário |
| `bin/aux-mcp` | consulta a outros modelos (Codex, Gemini) como conselheiros, só leitura |
| `host/`, `ct/` | o lado do Proxmox: SSH restrito e container de benchmark |
| `data/limits.json` | lista de permissão: o agente só propõe o que está aqui, e só o humano altera |
| `resultados/` | CSVs de todas as rodadas |

## Para usar

Precisa de: máquina externa Linux, [One-KVM](https://github.com/mofeng-git/One-KVM) com MCP, Claude Code, Python 3.8+,
`tesseract-ocr`, `python3-opencv`, e um Proxmox na mesma rede.

1. Ajuste os endereços em `env.conf` e `bin/am5` (os daqui são exemplos, `192.168.1.x`).
2. Rode `./install.sh` e resolva cada `[FALTA]`.
3. Revise `data/limits.json` para o **seu** hardware.
4. Abra `claude` nesta pasta e peça: *"Prepare a campanha de tuning."*

O mapa de opções (`data/map-1.A93.json`, `.claude/skills/msi-mapa/`) vale só para esta placa e esta BIOS.
