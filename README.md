# Seminário Final (Parte 2): Simulação WRF-ARW 3D — Piraí do Sul / PR (08/08/2026)

**Disciplina:** FSC7116 — Meteorologia de Mesoescala (UFSC)  
**Docente:** Prof. Dr. Reinaldo Haas  
**Caso estudado:** Piraí do Sul – PR e Santa Catarina (`08/08/2026`, `-24,526°S, -49,949°W`)

---

## Links Principais

- **Página Web (GitHub Pages):** [index.html](index.html)
- **Apresentação em PDF (10 slides):** [apresentacao/apresentacao_wrf_piraidosul_08ago2026.pdf](apresentacao/apresentacao_wrf_piraidosul_08ago2026.pdf)
- **Apresentação em PowerPoint:** [apresentacao/apresentacao_wrf_piraidosul_08ago2026.pptx](apresentacao/apresentacao_wrf_piraidosul_08ago2026.pptx)
- **Apresentação Interativa Web (10 slides):** [apresentacao_parte2.html](apresentacao_parte2.html)
- **Relatório Técnico da Rodada:** [RELATORIO_RODADA.md](RELATORIO_RODADA.md)

---

## Resumo da Configuração e Requisitos Atendidos

| Requisito | Configuração Adotada e Verificada |
| :--- | :--- |
| **Modelo / Ambiente** | `WRF-ARW V4.6.0` (compilação WRF-Chem executando apenas meteorologia) em `16` núcleos MPI (`4 × 4` tiles) no **VLab/UFSC** (`SUCCESS COMPLETE WRF`) |
| **Aninhamento e Resolução** | `3` domínios Lambert (`max_dom = 3`, razão `1:3`): `d01 = 18 km` (`82×82`), `d02 = 6 km` (`151×151`), `d03 = 2 km` (`151×169`), `45` níveis até `50 hPa` |
| **Cumulus** | `cu_physics = 3, 0, 0` (Grell-Freitas apenas no `d01`; **desligado** no `d02` e no `d03` para convecção explícita) |
| **Janela e Saídas** | `2026-08-07 12:00 UTC` → `2026-08-09 00:00 UTC` (`36 h` totais); `d03` a cada `30 min` (`73` horários); entrada **ERA5** horária |
| **Microfísica e Diagnósticos** | **Milbrandt-Yau 2 momentos** (`mp_physics = 9`, separa `QGRAUP` e `QHAIL`), `do_radar_ref = 1` (`REFL_10CM`), `hailcast_opt = 0, 0, 1` (`HAILCAST_DIAM_MAX` no `d03`) |
| **Camada Limite / Superfície / Radiação** | `bl_pbl_physics = 1` (YSU), `sf_sfclay_physics = 1` (MM5), `sf_surface_physics = 2` (Noah LSM), `ra_lw/sw_physics = 4` (RRTMG), passo adaptativo (`target_cfl = 1.2`) |
| **Visualização 3D** | Isosuperfícies com altura real `z = (PH + PHB) / 9,81`, exagero vertical `3×`, cores e limiares fixos (`figuras/3d_*.png` e `3d/*.html`) |

---

## Síntese Quantitativa Auditada (`d03`, 2 km)

- **Horário Alvo (`2026-08-08 12:00 UTC`):** `REFL_10CM` máxima de **`56,2 dBZ`** no `d03`.
- **Pico de Intensidade (`2026-08-08 22:30:03 UTC`):** `REFL_10CM` máxima de **`79,87 dBZ`** (`118,1 km` SSW de Piraí do Sul) e corrente ascendente máxima `W = 25,23 m/s` (`24,97 m/s` no centro de massa, a `142,4 km` WSW).
- **Superfície (`36 h` no `d03`):** chuva acumulada máxima de **`77,19 mm`** (`21,55 mm` em Piraí do Sul) e **`HAILCAST_DIAM_MAX` até `28,09 mm`** nas células severas do centro-sul do domínio (`0,00 mm` em Piraí do Sul).

| Hidrometeoro | Máximo (`g/kg`) | Altura real `z` (`km`) | Temperatura (`°C`) | Pressão (`hPa`) | Limiar 3D (`g/kg`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nuvem (`QCLOUD`) | `4,004` | `5,05` | `-1,4` | `550,3` | `0,10` |
| Chuva (`QRAIN`) | `8,298` | `5,00` | `+1,1` | `552,4` | `0,50` |
| Gelo (`QICE`) | `1,422` | `10,33` | `-38,0` | `268,6` | `0,05` |
| Neve (`QSNOW`) | `1,826` | `8,01` | `-21,7` | `373,3` | `0,10` |
| Graupel (`QGRAUP`) | `8,778` | `12,08` | `-49,6` | `207,5` | `0,50` |
| Granizo (`QHAIL`) | `4,433` | `3,04` | `+8,5` | `704,1` | `0,10` |
| Água Super-resfriada (`SLW`) | `7,697` | `5,59` | `-2,2` | `512,7` | `0,20` |

---

## Estrutura do Repositório

```text
.
├── README.md                                          # Visão geral, requisitos, resultados e links
├── RELATORIO_RODADA.md                                # Relatório técnico completo da rodada r1
├── index.html                                         # Página pública GitHub Pages (figuras, tabelas e 3D)
├── apresentacao_parte2.html                           # Apresentação interativa em 10 slides (Web)
├── wps/namelist.wps                                   # Configuração dos domínios WPS (18 / 6 / 2 km)
├── rodadas/r1_piraidosul_08ago2026/
│   └── namelist.input                                 # Configuração física e dinâmica WRF-ARW V4.6.0
├── scripts/
│   └── gerar_apresentacao_wrf_piraidosul_08ago2026.py # Gerador dos slides PPTX
├── figuras/                                           # 13 PNGs (domínios, série, refletividade, chuva/HAILCAST, corte e 8 cenas 3D)
├── 3d/                                                # 8 cenas interativas Plotly Isosurface (HTML < 6,5 MB)
├── dados/
│   ├── metricas_wrf_piraidosul_08ago2026.json         # Métricas auditadas do wrfout_d03
│   └── tabela_maximos.csv                             # Tabela de máximos, alturas, T e P por hidrometeoro
├── sessoes/README.md                                  # Documentação técnica das cenas 3D
└── apresentacao/
    ├── apresentacao_wrf_piraidosul_08ago2026.pdf      # Slides oficiais em PDF (10 páginas)
    └── apresentacao_wrf_piraidosul_08ago2026.pptx     # Slides oficiais em PowerPoint
```
