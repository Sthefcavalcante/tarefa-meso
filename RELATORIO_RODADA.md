# Rodada `r1_piraidosul_08ago2026`

- **Caso:** Evento severo em **Piraí do Sul – PR** (`-24,526°S, -49,949°W`) e região sul-brasileira (`08/08/2026`), com janela cobrindo o Paraná e Santa Catarina.
- **Ambiente:** Cluster **VLab (UFSC)**; `WRF-ARW V4.6.0` (compilação WRF-Chem executando apenas meteorologia em `/home/jovyan/privado/WRF-Chem/WRF`); processadores: **`16` núcleos MPI** (`4 × 4` tiles).
- **Dados de entrada:** Reanálise **ERA5** (Copernicus CDS, níveis de pressão e superfície), passo horário (`interval_seconds = 3600`), janela `2026-08-07_12:00:00` a `2026-08-09_00:00:00` UTC (**36 h** totais, garantindo `12 h` de *spin-up* antes de `08/08 00Z` e `24 h` antes do episódio vespertino/noturno).
- **Domínios:** Aninhamento triplo (`max_dom = 3`, razão `1:3`), projeção Lambert centrada em `(-26,0°S, -51,0°W)`, `45` níveis verticais até `50 hPa` (`p_top_requested = 5000`):
  - `d01`: `18 km` (`82 × 82` pontos) — saídas a cada `60 min`
  - `d02`: `6 km` (`151 × 151` pontos) — cobrindo integralmente PR e SC, saídas a cada `60 min`
  - `d03`: `2 km` (`151 × 169` pontos) — foco em Piraí do Sul e planaltos PR/SC, saídas a cada `30 min` (`73` passos gravados)
- **Física e justificativa (`rodadas/r1_piraidosul_08ago2026/namelist.input`):**
  - **Microfísica (`mp_physics = 9`, Milbrandt-Yau 2 momentos):** prevê razão de mistura e concentração numérica, separando explicitamente graupel (`QGRAUP`) e granizo (`QHAIL`).
  - **Cumulus (`cu_physics = 3, 0, 0`):** Grell-Freitas apenas no `d01` (`18 km`) e **desligado (`0`)** no `d02` (`6 km`) e no `d03` (`2 km`) para convecção explícita.
  - **Camada limite e superfície (`bl_pbl_physics = 1`, `sf_sfclay_physics = 1`, `sf_surface_physics = 2`):** YSU + MM5 Monin-Obukhov + Noah LSM (4 camadas de solo).
  - **Radiação (`ra_lw_physics = 4`, `ra_sw_physics = 4`, `radt = 15`, `icloud = 1`):** esquema RRTMG LW/SW acoplado à cobertura de nuvens e hidrometeoros.
  - **Diagnósticos e passo de tempo:** `do_radar_ref = 1` (`REFL_10CM`), `hailcast_opt = 0, 0, 1` (`HAILCAST_DIAM_MAX` no `d03`) e passo adaptativo (`use_adaptive_time_step = .true.`, `target_cfl = 1.2`, `epssm = 0.2, 0.2, 0.5`).
- **Início, fim e execução:** Integração de `2026-08-07 12:00 UTC` a `2026-08-09 00:00 UTC` (~2h32m de relógio no VLab em 16 núcleos). **Terminou com SUCCESS?** **Sim** (`d01 2026-08-09_00:00:00 wrf: SUCCESS COMPLETE WRF`).
- **Problemas encontrados e como foram resolvidos:** Inicialmente `real.exe` falhou (`rc = 1`) ao rodar com `NP = 36` no ciclo #16 (`2026-08-08_04:00:00`); resolvido separando `NP_REAL = 4` para `real.exe` (concluído em 15 s) e `NP = 16` para `wrf.exe`, usando exclusivamente as bibliotecas `WRF-Chem/LIB_VLAB/*/lib`.

---

## Síntese Quantitativa Auditada (`wrfout_d03`, 2 km)

- **Horário Alvo (`2026-08-08 12:00:00 UTC`):** `REFL_10CM` máxima = **`56,2 dBZ`** no `d03`.
- **Pico de Intensidade (`2026-08-08 22:30:03 UTC`):**
  - `REFL_10CM` máx = **`79,87 dBZ`** em `(-25,513°, -50,382°)` (`118,1 km` SSW de Piraí do Sul).
  - `W` máx = **`25,23 m/s`** nos níveis alternados (**`24,97 m/s`** no centro de massa) em `(-25,046°, -51,238°)` (`142,4 km` WSW de Piraí do Sul).
  - Isotermas no núcleo de `W` máx: **`5,19 km`** (`0 °C`), **`8,42 km`** (`-20 °C`) e **`10,49 km`** (`-40 °C`); isoterma de `0 °C` sobre Piraí do Sul em **`4,49 km`**.
- **Precipitação e granizo em superfície no `d03` (`36 h` acumuladas):**
  - Chuva acumulada máxima (`RAINC + RAINNC`): **`77,19 mm`** em `(-25,067°, -48,895°)` e **`21,55 mm`** exatamente em Piraí do Sul.
  - Granizo em superfície (`HAILCAST_DIAM_MAX`): máximo de **`28,09 mm`** em `(-25,820°, -51,080°)` e **`0,00 mm`** em Piraí do Sul.

| Hidrometeoro | Máximo (`g/kg`) | Altura real `z` (`km`) | Temperatura (`°C`) | Pressão (`hPa`) | Limiar 3D (`g/kg`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nuvem (`QCLOUD`) | `4,004` | `5,05` | `-1,4` | `550,3` | `0,10` |
| Chuva (`QRAIN`) | `8,298` | `5,00` | `+1,1` | `552,4` | `0,50` |
| Gelo (`QICE`) | `1,422` | `10,33` | `-38,0` | `268,6` | `0,05` |
| Neve (`QSNOW`) | `1,826` | `8,01` | `-21,7` | `373,3` | `0,10` |
| Graupel (`QGRAUP`) | `8,778` | `12,08` | `-49,6` | `207,5` | `0,50` |
| Granizo (`QHAIL`) | `4,433` | `3,04` | `+8,5` | `704,1` | `0,10` |
| Água Super-resfriada (`SLW`) | `7,697` | `5,59` | `-2,2` | `512,7` | `0,20` |

- **Resultado em uma frase:** O modelo capturou convecção severa explícita intensa sobre o centro-sul do domínio `d03` (`79,87 dBZ`, `W = 25,23 m/s`, `SLW = 7,70 g/kg`, `QGRAUP = 8,78 g/kg` e faixas de `HAILCAST` de até `28,09 mm` no solo), com os núcleos mais severos deslocados cerca de `118–142 km` a sudoeste/sul-sudoeste de Piraí do Sul (`21,55 mm` de chuva e `0,00 mm` de granizo no ponto do município).
