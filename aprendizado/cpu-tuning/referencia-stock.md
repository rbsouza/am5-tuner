# Referência de CPU, de fábrica (14/12)
RAM `s6200_v0`, PBO/CO em Auto, CPU Fan 1 a 100%, ventilação forçada sobre a placa, Debian live.
Teste: `tools/live/cpu_bench.py` (dados em `runs/cpu-stock/cpu-stock.json`). Watts = pacote (RAPL).

| Teste | Resultado | W médio | Clock (MHz) | Tctl máx |
|---|---|---:|---:|---:|
| Ocioso | - | 30,0 | - | 52,4 |
| 1T CCD0, matrixprod / int64 (bogo/s) | 1764 / 4932 | 51 | 5467 / 5447 | 65,8 |
| 1T CCD1, matrixprod / int64 (bogo/s) | 1816 / 5082 | 52 | 5630 / 5615 | 63,8 |
| 32T matrixprod / int64 (bogo/s) | 25909 / 83782 | 199 | 4990 / 4926 | 93,0 |
| y-cruncher 2,5b 32T (s, 3 rodadas) | 36,22 / 36,26 / 36,20 | 153-156 | ~4785 | 87,6 |
| y-cruncher 500m 1T CCD0 / CCD1 (s) | 45,73 / 44,51 | 45 / 51 | 5063 / 5249 | 68,5 |
| Sustentado 32T, 10 min (bogo/s) | 25693 | 200 | 4954 | 95,4 |
