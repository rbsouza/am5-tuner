# Mapa de navegação da Click BIOS X: MSI MPG X870E EDGE TI WIFI (MS-7E59), BIOS 1.A93, 9950X3D

Este mapa serve para quem opera a BIOS só pela tela, via KVM. Coordenadas em fração da tela 1920x1080 (x = px/1920,
y = px/1080). Para clicar: mova o ponteiro, mova de novo e só então clique. A BIOS atrasa um passo, e um clique sem
movimento antes cai na posição anterior.
Complementa `SKILL.md` desta pasta, que traz as contagens de RAM medidas, o F9/F8, a ordem de boot e a ventoinha.

**Marcas**
- **[verificado]**: visto na tela pelo operador em 14/12 ou numa foto de `runs/`.
- **[das notas]**: registrado em skill, diário ou foto antiga. Não revisto hoje.
- **[inferido]**: deduzido de `data/map-1.A93.json` (o mapa de variáveis) ou dos dumps em `data/dumps/`. Confirme na tela
  antes de usar.


## Confirmado na tela em 14/12 (vale sobre o texto abaixo)
- Lista do PBO, 12 itens: Auto, Disabled, Enabled, Enhanced Mode 1-3, Set Thermal Point 65/75/85,
  Enhanced Mode Boost 1-2, **Advanced** (ultimo; nao ha Enhanced Mode 4). De Auto: `up` = Advanced.
- Com PBO = Advanced, na mesma pagina: PBO Limits, Scalar Ctrl, CPU Boost Clock Override,
  Platform Thermal Throttle Limit (numerico, digitar + Enter), submenus GFX CO, Curve Optimizer, Curve Shaper.
- Curve Optimizer (0.258,0.526) -> lista: Disabled, All Cores, Per Core, Per CCD (Disabled + down*3).
  Per CCD abre Sign (ja Negative) e Magnitude de CCD0 (campo 0.615,0.326) e CCD1 (0.615,0.426).
- Navegacao: Overclocking (0.085,0.291) -> Advanced CPU Configuration (0.289,0.532) ->
  AMD Overclocking (0.262,0.227) -> PBO (0.282,0.227). Usar `tools/kvm.py clicar` (clique MCP isolado falha).
- Teto 162 W do Config TDP e respeitado (medido: 162 W, 81 C).

## 0. Como ler o mapa de variáveis (e o que ele NÃO diz)
- As chaves são `Variável|offset em bytes`, por exemplo `Setup|1760`. O offset é a posição na NVRAM, **não a linha da
  tela**. Offsets vizinhos costumam ser do mesmo formulário, mas a ordem na página pode ser outra. Exemplo
  [verificado]: `CCD0/CCD1 Core Control` fica em `Setup|1408`, longe de `Setup|1920 LN2 Mode`, e mesmo assim os dois estão
  na página AMD Overclocking.
- O JSON não traz `suppressif`/`grayoutif`. Por isso, toda frase do tipo "aparece quando o pai = X" é **[inferido]**.
- A ordem das opções dentro de uma lista segue a ordem da tela. Isso foi conferido no `Config TDP` [verificado]: a ordem é
  Auto, 200W, 170W, 120W… embora os valores internos sejam 0, 7, 1, 2…
- **Qual cópia vale nesta placa.** Há três cópias do bloco de CPU: `Setup|1150-1240`, `Setup|1742-1995` e
  `Setup|2330-2470`. Esta placa usa a do meio, **`Setup|1742-1995`** (+ `Setup|1400-1561` para cores/timings).
  Evidência:
  - Em todos os dumps, as mudanças de PBO caíram só nela: `1760` PBO = Enabled (08/12) ou Enhanced Mode Boost 2
    (09/12 22:39 e 23:33), `1779-1781` Boost Override (Negative) 25, `1791/1792` CCD 0/1 CO Sign = Negative.
  - Os blocos 1165 e 2360 ficaram em Auto o tempo todo.
  - Só ela tem CO `Per CCD`, 16 núcleos, `Config TDP`, `Prochot VRM`, `Peak Current` e `msi LN2 Mode`.
  - O F10 de 14/12 (`runs/cpu-e1b-162w85/f10.jpg`) mostra `Config TDP`/`PPT Control`/`PPT`, que existem só em
    `Setup|1968-1986`.

  As outras cópias (8 núcleos, `iGPU Boost`) são de outros CPUs: ignore. As variáveis `AmdSetupPHX/STXKRK` e
  `AodSetup*` também não valem aqui.

## 1. Esqueleto da tela (modo Advanced)
Entrada: a BIOS pode abrir em **EZ Mode**. Para o modo Advanced, use **F7** ou clique em "Advanced (F7)" em (0.177, 0.109)
[verificado na foto]. O EZ Mode fica em (0.073, 0.109).

**Barra do topo, y = 0.109** [verificado: posição, na foto `runs/cpu-e1b-162w85/f10.jpg`; função: das notas]

| x | Ícone | Uso |
|---|---|---|
| 0.597 | pendrive = **M-Flash** | **PROIBIDO** |
| 0.628 | chip = Hardware Monitor | ventoinha (ver SKILL.md) |
| 0.659 | velocímetro = MSI Performance Preset | não clicar |
| 0.691 | placa/lista | **não identificado: não clicar** |
| 0.722 | estrela = Favoritos | [das notas] |
| 0.753 | LOG = BIOS Log | só lista as mudanças pendentes |
| 0.827 | Help (F1) | |
| 0.868 | globo = idioma | não mexer |
| **0.899** | **lupa = busca** (= Ctrl+F) | |
| 0.931 | câmera = screenshot | |
| 0.963 | sair | evitar (abre a saída) |

**Menu esquerdo, x ≈ 0.066** [verificado hoje: System Status 0.191, Overclocking 0.085/0.291, Boot 0.391; demais
das notas]: System Status 0.191 · Advanced 0.241 · **Overclocking 0.291** · Security 0.341 (**PROIBIDO**) · Boot 0.391
(só com ordem do humano) · Save & Exit 0.441.

O breadcrumb (caminho atual) aparece acima da lista, em (≈0.30, 0.181), por exemplo
`Overclocking\Advanced CPU Configuration` [verificado na foto]. Os valores dos itens ficam na coluna x ≈ 0.615; os nomes,
em x ≈ 0.22-0.45.

## 2. Árvore de menus (o que interessa à campanha)

```
Overclocking (0.085,0.291)                                    [verificado]
├─ OC Explore Mode (Normal/Expert; está em Expert)            [verificado nome; valor: dumps]
├─ CPU Ratio, X3D Gaming Mode                                 [verificado] (fora da campanha)
├─ > Advanced CPU Configuration (0.289,0.532)                 [verificado]
│   ├─ > AMD Overclocking (0.262,0.227)                       [verificado]
│   │   ├─ > Precision Boost Overdrive (0.282,0.227)          [verificado]
│   │   │   ├─ Precision Boost Overdrive  (dropdown 0.615,0.226)  [verificado]
│   │   │   └─ (filhos que dependem do valor acima: ver §3)   [inferido]
│   │   ├─ CCD0 Core Control / CCD1 Core Control              [verificado] (fora da campanha)
│   │   ├─ SMT Control                                        [verificado] (fora)
│   │   ├─ LN2 Mode                                           [verificado] **NUNCA**
│   │   ├─ LCLK Frequency Control(I/O Clock)                  [verificado] (fora)
│   │   ├─ Prochot VRM Throttling                             [verificado] (fora)
│   │   └─ Peak Current Control                               [verificado] (fora)
│   ├─ > AMD CBS (y≈0.276)                                    [verificado posição] (não explorado)
│   ├─ GFX Clock …                                            [verificado] (fora)
│   ├─ Config TDP (dropdown 0.615,0.375)                      [verificado]
│   ├─ PSS Support, PPC Adjustment, NX, AVX/AVX2/AVX512       [verificado] (fora)
│   └─ L3 DFLL Stretch Mode, FCH Spread Spectrum              [verificado] (fora)
├─ FCH …                                                      [verificado]
├─ EXPO, DRAM Speed, FCLK Frequency, UCLK DIV1 MODE, …        [das notas: data/bios-ui.json "linhas"]
├─ High-Efficiency Mode → (Enabled) Memory Timing Preset      [das notas]
├─ Memory Try It !                                            **nunca abrir**
├─ Memory Context Restore                                     [das notas]
├─ > Advanced DRAM Configuration (timings; down*7 até tRFC1)  [das notas]
├─ DigitALL Power, CPU Core Voltage                           [das notas] (fora)
├─ CPU NB/SoC Voltage → (Override Mode) Override CPU NB/SoC Voltage   [das notas]
└─ VDDG Voltage Control → Global VDDG CCD/IOD Voltage         [inferido: Setup|1890-1893; caminho não visto]
```

**Via de regra, use a busca** (Ctrl+F ou a lupa, digitar o nome, `down`, `enter`). Ela chega a quase tudo sem depender
das linhas, que mudam quando HEM, EXPO ou Override aparecem. Duas exceções:
- `PPT Limit` **não aparece na busca** enquanto o PBO está em Auto [verificado]. Os outros filhos do PBO devem ter o
  mesmo comportamento [inferido].
- A busca **não acha ventoinhas** [das notas].

## 3. CPU: itens e onde estão

### 3a. Já vistos
| Item | Caminho | Tipo | Opções na ordem da tela | Downs a partir de Auto | Marca |
|---|---|---|---|---|---|
| Config TDP (`Setup|1968`) | Overclocking\Advanced CPU Configuration | lista, dropdown (0.615,0.375) | Auto, 200W(270W/180A/250A), 170W(230W/160A/225A), **120W(162W/120A/180A)**, **105W(142W/110A/170A)**, 95W(128W/100A/160A), **65W(88W/75A/150A)**, 45W(61W/65A/140A) | 120W = 3, 105W = 4, 65W = 6 | ordem [verificado]; contagem [inferido da ordem] |
| Efeito do Config TDP | — | automático | Escolher 120W grava `PPT Control→Manual`, `PPT→162 W`, `TDC Control→Manual`, `TDC_VDDCR_VDD→120 A`, `EDC Control→Manual`, `EDC_VDDCR_VDD→180 A` (`Setup|1970-1986`) | — | [verificado] F10 14/12 |
| Precision Boost Overdrive (`Setup|1760`) | …\AMD Overclocking\Precision Boost Overdrive | lista, dropdown (0.615,0.226) | Auto, Disabled, Enabled, Enhanced Mode 1, EM 2, EM 3, **EM 4?**, Set Thermal Point 65, STP 75, STP 85, Enhanced Mode Boost 1, EMB 2 | ver abaixo | lista [verificado]; EM 4 [inferido] |

**Contagens do PBO.** A nota de hoje diz "Enhanced Mode 1-3". O mapa (`Setup|1760`) tem também **Enhanced Mode 4**. O
`runs/_atual/bios.log` não registrou as teclas do e1b. Até conferir no popup se existe a linha "Enhanced Mode 4":

| Alvo (a partir de Auto) | com EM 4 | sem EM 4 |
|---|---|---|
| Disabled | 1 | 1 |
| Enabled | 2 | 2 |
| STP 75 | 8 | 7 |
| STP 85 | 9 | 8 |

Ao voltar, conte a partir do valor atual. Na dúvida, leia a faixa rosa antes do Enter: a lista dá a volta.

**Não existe "Advanced"** no PBO desta BIOS [verificado]. "Enabled" é o candidato a modo manual [inferido].

**Estado atual (14/12, e1b salvo e ativo):** `Config TDP = 120W(162W/120A/180A)` e `PBO = Set Thermal Point 85`
[verificado no F10]. Portanto o popup **não abre em Auto**: as contagens "a partir de Auto" precisam ser recontadas
a partir do valor atual.

### 3b. Ainda não vistos: provável lugar e gatilho [tudo inferido]
Todos estão em `Setup|1761-1889`, logo depois do PBO (`Setup|1760`). O provável é que fiquem **na mesma página
…\Precision Boost Overdrive**, abaixo do item PBO, ou em submenus dela (no padrão MSI AM5: "Curve Optimizer" e
"Curve Shaper" como `>` submenu). Com o PBO em Auto, a página mostra um único item, e a busca por "PPT Limit" não achou nada
[verificado].

| Item (offset) | Tipo | Opções na ordem | Gatilho provável | No limits? |
|---|---|---|---|---|
| PBO Limits (1761) | lista | Auto, Disabled, Motherboard, **Manual** (Manual = down*3) | PBO = **Enabled** (talvez também EM/STP) | sim: Manual |
| PPT Limit [W] (1762) | número, 4 bytes, **em W** | digitar 88-200 | PBO Limits = Manual | sim 88-200 |
| TDC Limit [A] (1766) | número, A | 75-160 | idem | sim |
| EDC Limit [A] (1770) | número, A | 150-225 | idem | sim |
| Precision Boost Overdrive Scalar Ctrl (1774) | lista | Auto, Manual (down*1) | PBO = Enabled | sim: Manual |
| Precision Boost Overdrive Scalar (1775) | lista | 1X … 10X (1X = topo) | Scalar Ctrl = Manual | sim: só 1X |
| CPU Boost Clock Override (1779) | lista | Disabled, Enabled (Positive), Enabled (Negative) | PBO = Enabled | sim: Disabled/Positive (Negative **não** permitido) |
| Max CPU Boost Clock Override(+) (1780) | número, 1 byte, MHz | 0-200 | Override = Enabled (Positive) | sim |
| Max CPU Boost Clock Override(-) (1781) | número | — | Override = Negative | **não** |
| Platform Thermal Throttle Limit (1783) | número, 1 byte, °C (0 = Auto, provável) | 75-95 | PBO = Enabled | sim |
| GFX Curve Optimizer (1784-1786) | lista/número | — | — | **não** |
| Curve Optimizer (1787) | lista | Disabled, All Cores, **Per Core, Per CCD** (Per CCD = down*3; All Cores = down*1) | PBO = Enabled; talvez dentro de `> Curve Optimizer` | sim |
| All Core Curve Optimizer Sign (1788) / Magnitude (1789) | lista Positive/**Negative** (down*1) / número 2 bytes | 0-30 | CO = All Cores | sim |
| CCD 0 / CCD 1 Curve Optimizer Sign (1791/1792) | lista Positive, Negative | down*1 | CO = Per CCD | sim |
| CCD 0 / CCD 1 Curve Optimizer Magnitude (1793/1795) | número | 0-30 | CO = Per CCD | sim |
| Core 0-15 CO Sign/Magnitude (1797-1843) | lista/número | — | CO = Per Core | `Per Core` permitido, mas não há permissão para os campos por núcleo |
| Curve Shaper: {Min, Low, Med, High, Max} Frequency – {Low, Med, High} Temperature (1845-1889) | 15 regiões, cada uma com lista Auto/Enabled/Disabled + Sign Positive/Negative + Magnitude | — | região = Enabled; provavelmente `> Curve Shaper` | **não** (fora da permissão) |

Evidência de que os filhos existem e são graváveis nesta placa: o perfil antigo do humano (dumps de 08-09/12) tinha
Boost Override (Negative) 25 e os Signs de CCD 0/1 = Negative com PBO em Enabled/EMB2. Isso **não** prova qual valor
do pai revela cada filho.

**Dois caminhos de potência, variáveis diferentes** [inferido]:
- `Config TDP` grava `PPT/TDC_VDDCR_VDD/EDC_VDDCR_VDD` em `Setup|1970-1986`.
- `PBO Limits = Manual` usaria `PPT/TDC/EDC Limit` em `Setup|1762-1770`.

Não se sabe qual prevalece se os dois estiverem ativos. Use um só por plano e confira o F10.

### 3c. Sequência mínima para confirmar (próxima visita; tudo reversível, sem salvar)
Pré-condição: estar na BIOS, sem mudança pendente.
1. Overclocking (0.085,0.291) → Advanced CPU Configuration (0.289,0.532) → AMD Overclocking (0.262,0.227) →
   Precision Boost Overdrive (0.282,0.227).
2. Clique no dropdown (0.615,0.226). **Foto do popup** para ver se existe "Enhanced Mode 4" e fechar as contagens.
   Mova a faixa com setas até **Enabled** e dê Enter.
3. **Foto da página.** Anote os itens novos (PBO Limits, Scalar, Boost Override, Thermal Throttle, `> Curve Optimizer`?,
   `> Curve Shaper`?) e as coordenadas.
4. PBO Limits → Manual (Enter, down a partir do atual, Enter). **Foto**: surgem PPT/TDC/EDC? Em W/A ou mW/mA?
5. Curve Optimizer (ou o submenu dele) → Per CCD. **Foto**: surgem os campos de CCD 0/1?
6. (Opcional) Ctrl+F "Curve Shaper" e "Platform Thermal" para achar o caminho da busca.
7. Desfaça na ordem inversa: CO → Disabled, PBO Limits → Auto, PBO → o valor atual (hoje **Set Thermal Point 85**).
8. F10: tem de mostrar "Nothing Changed!" (ou nada). Feche no **X (0.774, 0.246)**. **Nunca** Enter: o foco nasce em
   Yes.

   **Não use Esc** na página principal para "desfazer": o Esc abre "Discard Changes and Exit", com foco em Ok, que sai
   da BIOS e dá boot.
9. Grave o que viu neste arquivo, trocando [inferido] por [verificado].

Alternativa sem desfazer: se o próximo plano já for "PBO Enabled + PBO Limits Manual", faça os passos 2-5 com os
valores do plano e confira no F10.

## 4. RAM e plataforma (itens do `data/limits.json`)
As contagens medidas a partir da fábrica estão em `SKILL.md` (EXPO, HEM, Preset, DRAM Speed, FCLK, UCLK, SoC, Restore AC,
SR-IOV, IOMMU, ARI, Power Supply Idle, BankSwap, Address Hash) [das notas]. Abaixo, só o que falta ou é útil de
referência. Ordem das opções [inferido do mapa], salvo marca.

| Item | Tipo | Opções na ordem / faixa permitida | Como chegar |
|---|---|---|---|
| AMD EXPO (tela: "EXPO") | lista | Disabled, Profile 1, Profile 2, User Profile 1 | busca `EXPO` [das notas] |
| DRAM Speed | lista longa | Auto, 2000, 2400, 3200 … (6200 = down*18, 6400 = down*19) [das notas]; permitido 5600-6400 | busca |
| FCLK Frequency | lista longa e circular | Auto, 100MHz … (2133 = down*49, 2200 = up*20) [das notas]; 2000-2200 | busca |
| UCLK DIV1 MODE | lista | Auto, UCLK=MEMCLK, UCLK=MEMCLK/2 | busca |
| High-Efficiency Mode → Memory Timing Preset | lista | Auto, Enabled → Auto, Tightest, Tighter, Balance, Relax [verificado nas notas] | busca |
| CPU NB/SoC Voltage | lista + número | Auto, AMD Overclocking, Override Mode, … (Override = down*2) + `Override CPU NB/SoC Voltage` em V, 3 casas, 1,100-1,300 | busca [das notas] |
| DRAM Voltage / DRAM VDDQ Voltage / CPU VDDIO Voltage | número, V | 1,350-1,400 (VDDIO muda `VDDIO Ctrl` para Separate) | busca [das notas] |
| Global VDDG CCD / IOD Voltage | número, mV provável | 900-1000; o pai `VDDG Voltage Control` = Auto, Global VDDG Voltage Control, Per-CCD… | busca [inferido] |
| tCL, tRCD (= **tRCDRD + tRCDWR**), tRP, tRAS, tRC, tWR, tRFC1/2/SB, tREFI, tRTP, tRRDS/L, tFAW, tWTRS/L, tRDRDSCL/SD, tWRWRSCL, tCCD_L, tRDWR, tWRRD | número | faixas no limits | busca; `tRC` lista `tRCDWR` primeiro (tRC é o 3º) [das notas] |
| Address Hash Bank / CS | lista | Auto, Disabled, Enabled | busca |
| BankSwapMode | lista | Auto, Disabled, Swap CPU, Swap APU | busca |
| Gear Down Mode, Power Down Enable, Memory Context Restore, Data Scramble, TSME | lista | Auto, Disabled, Enabled | busca. **MCR/Power Down em Auto** (Disabled travou reboots) |
| Latency Killer | lista | Auto, Enabled, Disabled | busca |
| SoC/Uncore OC Mode | lista | Auto, Disabled, Enabled | busca [inferido] |

## 5. Como mudar um valor (o que funciona)
- **Dropdown.** Um clique no campo abre o popup **no valor atual**. Setas e Enter funcionam. O clique na opção às vezes
  não pega. Esc fecha o popup ou volta um nível. A lista dá a volta (up a partir do topo vai ao fim) [verificado].
- **Pela busca.** `Ctrl+F` → digitar o nome → `down` (foca o 1º resultado) → `enter` → `down*N`/`up*N` → `enter`
  [das notas].
- **Número.** Focar → digitar → `enter`. Digitar `auto` volta a Auto. Tensão em volts, com 3 casas [das notas].
- **F10** funciona dentro da busca e de qualquer submenu. Ele mostra `Nome: [de]->[para]`. Itens automáticos aparecem
  juntos (Balance, Config TDP). Linha inesperada: feche no X e investigue.

## 6. Atalhos
| Tecla | Faz |
|---|---|
| F7 | EZ ↔ Advanced |
| Ctrl+F | busca. Com foco num campo numérico, o texto vai **para o campo**: dê `left` antes |
| F10 | resumo/salvar. Foco em **Yes**. Sair sem salvar: X (0.774, 0.246) ou No (0.4365, 0.754) |
| F9 | salvar perfil. O cursor nasce no **Profile 1 (do humano): nunca Enter ali**. Clique no slot certo antes (Profile 2 em 0.186,0.228; Profile 4 em 0.186,0.309) |
| F8 | carregar perfil. Confira o F10 inteiro depois |
| Esc | popup/submenu: volta um nível. Página principal: abre **Discard Changes and Exit** com foco em Ok (= descartar e sair): `left` → ver Cancel → Enter |
| F6 | padrões de fábrica: **só no plano 0a, uma vez** (liga o Secure Boot) |

## 7. Armadilhas
- Depois de uma tecla, a captura pode vir com barras ou sem sinal. Repita a captura, **não a tecla**.
- Coordenadas envelhecem quando a página rola ou quando um item revela filhos (HEM, EXPO, Override, PBO Enabled). Confira
  pela foto ou use a busca.
- `Memory Try It !`: nunca abrir.
- Na busca, `tRC` acha `tRCDWR` antes. Confira o nome na faixa rosa.
- PBO em Auto esconde os filhos. Por isso a busca por "PPT Limit" falha [verificado].
- `Config TDP` muda 6 linhas no F10: isso é esperado.
- Valores de lista do `limits.json` que **não existem** nesta BIOS ou estão com outro nome:
  - `Precision Boost Overdrive = Advanced` não existe.
  - `Platform Thermal Throttle Ctrl` não existe no mapa. Só há `Platform Thermal Throttle Limit` (número; 0 = Auto,
    provável).
  - A ordem do Curve Optimizer na tela é Disabled, All Cores, Per Core, **Per CCD**. Não siga a ordem do limits.

  Corrigir o `limits.json` é com o humano.
- Fora da permissão, mesmo que apareçam: Curve Shaper, `Thermal Control`/`TjMax` (1975/1976), `TDP Control`,
  `TDP to 105W`, Boost Override Negative, GFX CO, CO por núcleo, `CPU Ratio`, `CPU Core Voltage`.
- Os dumps antigos mostram o perfil do humano (Profile 1, 21/11) com PBO/CO/Boost Override. **Não carregue o Profile 1.**

## 8. Proibido tocar
- **M-Flash** (ícone 0.597, 0.109; também em Save & Exit/Boot) e qualquer atualização ou gravação de BIOS.
- Menu **Security** (0.066, 0.341) inteiro: **Secure Boot**, **TPM/fTPM** e `Erase fTPM NV for factory reset`.
  Pergunta sobre resetar o fTPM: responda **N**.
- **Senha** de BIOS (Administrator/User Password).
- **SATA/NVMe/RAID**/armazenamento (AHCI, RAID, Secure Erase).
- **Ordem de boot**: só com ordem expressa do humano.
- **LN2 Mode** e **msi LN2 Mode** (AMD Overclocking).
- **DRAM VPP Voltage**, `Memory Try It !`, MSI Performance Preset, Game Boost, AI OC.
- **F6**: só no plano 0a, uma vez.
- **Profile 1** (F9/F8): é do humano.
- O F10 do `tools/bios.py` recusa linhas com Secure Boot, TPM, Boot, RAID, SATA, NVMe, Passw, LN2, VPP, Secure Erase,
  Security (`data/bios-ui.json` → `f10.proibidos`).

## Armadilhas vistas em 15/12
- Trocar o modo do PBO (ex.: Advanced -> outro -> Advanced) ZERA Curve Optimizer (volta a Disabled, magnitudes 0)
  e Platform Thermal Throttle Limit (Auto). Conferir os dois antes do F10.
- Clique unico pelo MCP atrasa (age no campo anterior): usar `tools/kvm.py clicar x y`.
- Boost Override: campo CPU Boost Clock Override (0.615,0.375): Disabled, Enabled (Positive), Enabled (Negative);
  com Positive surge Max CPU Boost Clock Override(+) em (0.615,0.426) e o Thermal desce para (0.615,0.476).
- Config TDP e teto duro: PBO Limits Manual (PPT 200) com Config TDP 120W mede 162 W (15/12).
