# Seminário Completo (Parte 1 + Parte 2): Piraí do Sul / PR e Planaltos PR/SC (`08/08/2026`)

**Disciplina:** FSC7116 — Meteorologia de Mesoescala (UFSC)  
**Docente:** Prof. Dr. Reinaldo Haas  
**Caso estudado:** Piraí do Sul – PR e Santa Catarina (`08/08/2026`, `-24,526°S, -49,949°W`)  
**Estação de Radiossondagem (Parte 1):** Curitiba — Aeroporto Afonso Pena (`SBCT` / WMO `83840`, `-25,51°S, -49,16°W`, `908 m`)

---

## Links Principais

### Parte 1 — Radiossondagens, Diagnóstico Cap. 2 e Algoritmo de Kerry Emanuel (1994)
- **Página Web Completa da Parte 1:** [apresentacao_parte1.html](apresentacao_parte1.html)
- **Apresentação 2 — Defesa Oral 20 min (PDF, 10 slides):** [apresentacao/apresentacao_meso_piraidosul_08ago2026.pdf](apresentacao/apresentacao_meso_piraidosul_08ago2026.pdf)
- **Apresentação 2 — Defesa Oral 20 min (PowerPoint):** [apresentacao/apresentacao_meso_piraidosul_08ago2026.pptx](apresentacao/apresentacao_meso_piraidosul_08ago2026.pptx)
- **Apresentação 1 — Laboratório e Diagnóstico Físico (PDF, 10 slides):** [apresentacao/apresentacao_parte1_lab_piraidosul_08ago2026.pdf](apresentacao/apresentacao_parte1_lab_piraidosul_08ago2026.pdf)
- **Apresentação 1 — Laboratório e Diagnóstico Físico (PowerPoint):** [apresentacao/apresentacao_parte1_lab_piraidosul_08ago2026.pptx](apresentacao/apresentacao_parte1_lab_piraidosul_08ago2026.pptx)
- **Notebook Reprodutível (Jupyter / Colab):** [Seminario_plot_sounding_piraidosul_08ago2026.ipynb](Seminario_plot_sounding_piraidosul_08ago2026.ipynb)
- **Métricas Auditadas (JSON):** [metpack/metricas_notebook.json](metpack/metricas_notebook.json) e [metpack/metricas.json](metpack/metricas.json)

### Parte 2 — Simulação WRF-ARW 3D (Convecção Explícita 2 km e Hidrometeoros)
- **Página Web Principal (GitHub Pages):** [index.html](index.html)
- **Apresentação WRF em PDF (10 slides):** [apresentacao/apresentacao_wrf_piraidosul_08ago2026.pdf](apresentacao/apresentacao_wrf_piraidosul_08ago2026.pdf)
- **Apresentação WRF em PowerPoint:** [apresentacao/apresentacao_wrf_piraidosul_08ago2026.pptx](apresentacao/apresentacao_wrf_piraidosul_08ago2026.pptx)
- **Apresentação Interativa Web (10 slides):** [apresentacao_parte2.html](apresentacao_parte2.html)
- **Relatório Técnico da Rodada:** [RELATORIO_RODADA.md](RELATORIO_RODADA.md)

---

## Síntese da Parte 1 — As Três Radiossondagens Reais (`SBCT 83840`)

| Regime Atmosférico | Data e Hora UTC | MUCAPE / MUCIN (`J/kg`) | Emanuel CAPE Rev / Pseudo (`J/kg`) | PW (`mm`) | K / Showalter | Shear `0–6 km` | SRH `0–3 km` LM |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Estável** | `04/08/2026 12Z` | `90,7` (Wyo: `29,8`) / `-191,1` | `0,0` / `0,0` | `12,9` | `-1,3 °C` / `+3,7 K` | `13,7 m/s` (`26,7 kt`) | `-91,5 m²/s²` |
| **2. Neutra** | `08/08/2026 00Z` | `475,0` (Wyo: `359,1`) / `-29,8` | `0,0` / `398,1` | `25,7` | `32,6 °C` / `0,0 K` | `32,1 m/s` (`62,5 kt`) | `-241,9 m²/s²` |
| **3. Instável** | `08/08/2026 12Z` | **`782,6`** (Wyo: **`807,8`**) / **`0,0`** | **`306,7` / `771,6`** | **`28,5`** | **`37,5 °C` / `-2,8 K`** | **`42,1 m/s` (`81,8 kt`)** | **`-402,4 m²/s²`** |

---

## Resumo da Parte 2 — Simulação WRF-ARW (`d03`, 2 km)

| Requisito | Configuração Adotada e Verificada |
| :--- | :--- |
| **Modelo / Ambiente** | `WRF-ARW V4.6.0` em `16` núcleos MPI (`4 × 4` tiles) no **VLab/UFSC** (`SUCCESS COMPLETE WRF`) |
| **Aninhamento e Resolução** | `3` domínios Lambert (`max_dom = 3`, razão `1:3`): `d01 = 18 km` (`82×82`), `d02 = 6 km` (`151×151`), `d03 = 2 km` (`151×169`), `45` níveis até `50 hPa` |
| **Cumulus e Microfísica** | `cu_physics = 3, 0, 0` (explícita em `d02`/`d03`); **Milbrandt-Yau 2 momentos** (`mp_physics = 9`), `do_radar_ref = 1`, `hailcast_opt = 0, 0, 1` |
| **Janela e Saídas** | `2026-08-07 12:00 UTC` → `2026-08-09 00:00 UTC` (`36 h`); `d03` a cada `30 min` (`73` horários); entrada **ERA5** horária |
| **Destaques no `d03`** | `REFL_10CM` máx = **`79,87 dBZ`** (`22:30Z`), `W` máx = **`25,23 m/s`**, chuva máx = **`77,19 mm`** (`21,55 mm` em Piraí do Sul) e `HAILCAST` máx = **`28,09 mm`** |

| Hidrometeoro | Máximo (`g/kg`) | Altura real `z` (`km`) | Temperatura (`°C`) | Pressão (`hPa`) | Limiar 3D (`g/kg`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nuvem (`QCLOUD`) | `4,004` | `5,05` | `-1,4` | `550,3` | `0,10` |
| Chuva (`QRAIN`) | `8,298` | `5,00` | `+1,1` | `552,4` | `0,50` |
| Gelo (`QICE`) | `1,422` | `10,33` | `-38,0` | `268,6` | `0,05` |
| Neve (`QSNOW`) | `1,826` | `8,01` | `-21,7` | `373,3` | `0,10` |
| Graupel (`QGRAUP`) | `8,778` | `12,08` | `-49,6` | `207,5` | `0,50` |
| Granizo (`QHAIL`) | `4,433` | `3,04` | `+8,5` | `704,1` | `0,10` |
| Água Super-resfriada (`SLW`) | `7,697` | `5,59` | `-2,2` | `512,7` | `0,20` |
