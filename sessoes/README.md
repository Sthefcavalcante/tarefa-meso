# Visualização 3D e Cenas dos Hidrometeoros (`sessoes/`)

A renderização tridimensional dos 7 hidrometeoros (`QCLOUD`, `QRAIN`, `QICE`, `QSNOW`, `QGRAUP`, `QHAIL` e `SLW = QCLOUD + QRAIN` com `T < 273,15 K`) para o horário de maior intensidade convectiva (**`2026-08-08 22:30:03 UTC`**) no domínio `d03` (`2 km`) foi gerada diretamente a partir do `wrfout_d03` seguindo os padrões do enunciado:

- **Altura geopotencial real:** `z = (PH + PHB) / 9,81` no centro das células verticais (sem uso de índice bruto de nível $\eta$).
- **Exagero vertical:** `3×`, mesmo ponto de vista (`elev=22°, azim=-55°`), cores fixas por espécie e limiares explícitos na legenda.
- **Saídas estáticas (OBRIGATÓRIAS):** `figuras/3d_QCLOUD.png`, `figuras/3d_QRAIN.png`, `figuras/3d_QICE.png`, `figuras/3d_QSNOW.png`, `figuras/3d_QGRAUP.png`, `figuras/3d_QHAIL.png`, `figuras/3d_SLW.png` e `figuras/3d_todos.png` geradas via `skimage.measure.marching_cubes`.
- **Cenas interativas no navegador:** HTMLs `plotly.graph_objects.Isosurface` em `3d/*.html` (`< 6,5 MB` cada), embutidos no explorador interativo de `index.html`.
- **Malha `.vts` (ParaView):** exportável em coordenadas físicas `(x, y, z)` a partir do `wrfout_d03`, omitida do controle de versão pelo `.gitignore` devido ao tamanho.
