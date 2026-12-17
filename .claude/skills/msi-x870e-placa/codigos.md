# Tabela completa de códigos do visor (EZ Digi-Debug LED)

Fonte: manual oficial "MPG X870E EDGE TI WIFI User Guide", p.59-63
(https://download-2.msi.com/archive/mnu_exe/mb/MPGX870EEDGETIWIFI_English.pdf). Texto original em inglês, extraído do PDF.
Os nomes (PCH, System Agent, microcode) são do padrão AMI, de origem Intel: no AM5 o sentido exato pode diferir (inferência).

Fases (p.59): SEC = inicialização baixo nível; PEI = **memória**; DXE = hardware principal; BDS = setup e escolha do boot.

Ler o visor: `b` e `d` aparecem minúsculos (b2 = B2). Cuidado em foto com b/6 e d/0. Os glifos estão em imagem na p.59.

Não estão na tabela da MSI (no POST): 00, 30, AA, AC, 05, 0A, 1D-2A, **3F-4E (inclui 4A)**, 50-5F (inclui 59), 80-8F, C0-CF (B8-BF é "reservado").
"10" aparece duas vezes na p.60 (a 2ª, "Memory not installed", sob um título repetido que parece erro do manual).
AA no POST é "Reserved for ASL" na tabela AMI genérica (p.11).
Os códigos ACPI (fim do arquivo) só valem **depois do boot** do SO e reusam números do POST.

## SEC Progress Codes (p.59)

| Código | Texto do manual |
|---|---|
| 01 | Power on. Reset type detection (soft/hard) |
| 02 | AP initialization before microcode loading |
| 03 | System Agent initialization before microcode loading |
| 04 | PCH initialization before microcode loading |
| 06 | Microcode loading |
| 07 | AP initialization after microcode loading |
| 08 | System Agent initialization after microcode loading |
| 09 | PCH initialization after microcode loading |
| 0B | Cache initialization |

## SEC Error Codes (p.59)

| Código | Texto do manual |
|---|---|
| 0C - 0D | Reserved for future AMI SEC error codes |
| 0E | Microcode not found |
| 0F | Microcode not loaded |

## PEI Progress Codes (p.60)

| Código | Texto do manual |
|---|---|
| 10 | PEI Core is started |
| 11 | Pre-memory CPU initialization is started |
| 12 - 14 | Pre-memory CPU initialization (CPU module specific) |
| 15 | Pre-memory System Agent initialization is started |
| 16 - 18 | Pre-Memory System Agent initialization (System Agent module specific) |
| 19 | Pre-memory PCH initialization is started |
| 1A - 1C | Pre-memory PCH initialization (PCH module specific) |
| 2B | Memory initialization. Serial Presence Detect (SPD) data reading |
| 2C | Memory initialization. Memory presence detection |
| 2D | Memory initialization. Programming memory timing information |
| 2E | Memory initialization. Configuring memory |
| 2F | Memory initialization (other) |
| 31 | Memory Installed |
| 32 | CPU post-memory initialization is started |
| 33 | CPU post-memory initialization. Cache initialization |
| 34 | CPU post-memory initialization. Application Processor(s) (AP) initialization |
| 35 | CPU post-memory initialization. Boot Strap Processor (BSP) selection |
| 36 | CPU post-memory initialization. System Management Mode (SMM) initialization |
| 37 | Post-Memory System Agent initialization is started |
| 38 - 3A | Post-Memory System Agent initialization (System Agent module specific) |
| 3B | Post-Memory PCH initialization is started |
| 3C - 3E | Post-Memory PCH initialization (PCH module specific) |
| 4F | DXE IPL is started |

## PEI Progress Codes (p.60)

| Código | Texto do manual |
|---|---|
| 10 | Memory not installed |

## DXE Progress Codes (p.60)

| Código | Texto do manual |
|---|---|
| 60 | DXE Core is started |
| 61 | NVRAM initialization |
| 62 | Installation of the PCH Runtime Services |
| 63 | CPU DXE initialization is started |
| 64 - 67 | CPU DXE initialization (CPU module specific) |
| 68 | PCI host bridge initialization |
| 69 | System Agent DXE initialization is started |
| 6A | System Agent DXE SMM initialization is started |
| 6B - 6F | System Agent DXE initialization (System Agent module specific) |
| 70 | PCH DXE initialization is started |
| 71 | PCH DXE SMM initialization is started |
| 72 | PCH devices initialization |
| 73 - 77 | PCH DXE Initialization (PCH module specific) |
| 78 | ACPI module initialization |
| 79 | CSM initialization |
| 7A - 7F | Reserved for future AMI DXE codes |
| 90 | Boot Device Selection (BDS) phase is started |
| 91 | Driver connecting is started |
| 92 | PCI Bus initialization is started |
| 93 | PCI Bus Hot Plug Controller Initialization |
| 94 | PCI Bus Enumeration 32 |
| 95 | PCI Bus Request Resources |
| 96 | PCI Bus Assign Resources |
| 97 | Console Output devices connect |
| 98 | Console input devices connect |
| 99 | Super IO Initialization |
| 9A | USB initialization is started |
| 9B | USB Reset |
| 9C | USB Detect |
| 9D | USB Enable |
| 9E -9F | Reserved for future AMI codes |
| A0 | IDE initialization is started |
| A1 | IDE Reset |
| A2 | IDE Detect |
| A3 | IDE Enable |
| A4 | SCSI initialization is started |
| A5 | SCSI Reset |
| A6 | SCSI Detect |
| A7 | SCSI Enable |
| A8 | Setup Verifying Password |
| A9 | Start of Setup |
| AB | Setup Input Wait |
| AD | Ready To Boot event |
| AE | Legacy Boot event |
| AF | Exit Boot Services event |
| B0 | Runtime Set Virtual Address MAP Begin |
| B1 | Runtime Set Virtual Address MAP End |
| B2 | Legacy Option ROM Initialization |
| B3 | System Reset |
| B4 | USB hot plug |
| B5 | PCI bus hot plug |
| B6 | Clean-up of NVRAM |
| B7 | Configuration Reset (reset of NVRAM settings) |
| B8 - BF | Reserved for future AMI codes |

## DXE Error Codes (p.62)

| Código | Texto do manual |
|---|---|
| D0 | CPU initialization error |
| D1 | System Agent initialization error |
| D2 | PCH initialization error |
| D3 | Some of the Architectural Protocols are not available |
| D4 | PCI resource allocation error. Out of Resources |
| D5 | No Space for Legacy Option ROM |
| D6 | No Console Output Devices are found |
| D7 | No Console Input Devices are found |
| D8 | Invalid password |
| D9 | Error loading Boot Option (LoadImage returned error) |
| DA | Boot Option is failed (StartImage returned error) |
| DB | Flash update is failed |
| DC | Reset protocol is not available |

## S3 Resume Progress Codes (p.62)

| Código | Texto do manual |
|---|---|
| E0 | S3 Resume is stared (S3 Resume PPI is called by the DXE IPL) |
| E1 | S3 Boot Script execution |
| E2 | Video repost |
| E3 | OS S3 wake vector call |
| E4 - E7 | Reserved for future AMI progress codes |

## S3 Resume Error Codes (p.63)

| Código | Texto do manual |
|---|---|
| E8 | S3 Resume Failed |
| E9 | S3 Resume PPI not Found |
| EA | S3 Resume Boot Script Error |
| EB | S3 OS Wake Error |
| EC - EF | Reserved for future AMI error codes |

## Recovery Progress Codes (p.63)

| Código | Texto do manual |
|---|---|
| F0 | Recovery condition triggered by firmware (Auto recovery) |
| F1 | Recovery condition triggered by user (Forced recovery) |
| F2 | Recovery process started |
| F3 | Recovery firmware image is found |
| F4 | Recovery firmware image is loaded |
| F5 - F7 | Reserved for future AMI progress codes |

## Recovery Error Codes (p.63)

| Código | Texto do manual |
|---|---|
| F8 | Recovery PPI is not available |
| F9 | Recovery capsule is not found |
| FA | Invalid recovery capsule |
| FB - FF | Reserved for future AMI error codes |

## ACPI States Codes (p.63)

| Código | Texto do manual |
|---|---|
| 01 | System is entering S1 sleep state |
| 02 | System is entering S2 sleep state |
| 03 | System is entering S3 sleep state |
| 04 | System is entering S4 sleep state |
| 05 | System is entering S5 sleep state |
| 10 | System is waking up from the S1 sleep state |
| 20 | System is waking up from the S2 sleep state |
| 30 | System is waking up from the S3 sleep state |
| 40 | System is waking up from the S4 sleep state |
| AC | System has transitioned into ACPI mode. Interrupt controller is in PIC mode. |
| AA | System has transitioned into ACPI mode. Interrupt controller is in APIC mode. |
