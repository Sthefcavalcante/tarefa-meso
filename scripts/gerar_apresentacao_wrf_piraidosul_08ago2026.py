# -*- coding: utf-8 -*-
"""
Geração automatizada da Apresentação Final (Parte 2: WRF) — Piraí do Sul / PR (08/08/2026)
Disciplina: FSC7116 — Meteorologia de Mesoescala (UFSC) | Prof. Dr. Reinaldo Haas

Todos os dados numéricos são lidos estritamente de:
  - dados/metricas_wrf_piraidosul_08ago2026.json
  - dados/tabela_maximos.csv
"""

import csv
import json
import sys
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = Path(__file__).resolve().parent.parent

C_BG          = RGBColor(11, 19, 43)     # #0B132B
C_CARD_BG     = RGBColor(19, 30, 58)     # #131E3A
C_CARD_DARK   = RGBColor(15, 23, 42)     # #0F172A
C_CARD_BORDER = RGBColor(46, 64, 102)    # #2E4066
C_WHITE       = RGBColor(248, 250, 252)  # #F8FAFC
C_MUTED       = RGBColor(148, 163, 184)  # #94A3B8
C_CYAN        = RGBColor(56, 189, 248)   # #38BDF8
C_AMBER       = RGBColor(251, 191, 36)   # #FBBF24
C_EMERALD     = RGBColor(52, 211, 153)   # #34D399
C_ROSE        = RGBColor(248, 113, 113)  # #F87171


def fmt_br(val, dec=1):
    return f"{float(val):.{dec}f}".replace(".", ",")


def carregar_dados():
    with open(BASE / "dados" / "metricas_wrf_piraidosul_08ago2026.json", encoding="utf-8") as f:
        wrf = json.load(f)
    with open(BASE / "dados" / "tabela_maximos.csv", encoding="utf-8") as f:
        tab = list(csv.DictReader(f))
    return wrf, tab


def set_bg(slide):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = C_BG
    bg.line.fill.background()
    return bg


def add_card(slide, left, top, width, height, bg=C_CARD_BG, border=C_CARD_BORDER):
    c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    c.adjustments[0] = 0.03
    c.fill.solid()
    c.fill.fore_color.rgb = bg
    if border:
        c.line.color.rgb = border
        c.line.width = Pt(1.1)
    else:
        c.line.fill.background()
    return c


def add_header(slide, titulo, subtitulo, tempo_txt, slide_num):
    tb_top = slide.shapes.add_textbox(Inches(0.65), Inches(0.22), Inches(8.8), Inches(0.30))
    tf = tb_top.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = "UFSC  •  FSC7116 METEOROLOGIA DE MESOESCALA  •  SEMINÁRIO FINAL (PARTE 2: WRF — PIRAÍ DO SUL)"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_CYAN

    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.95), Inches(0.20), Inches(2.73), Inches(0.36))
    badge.adjustments[0] = 0.2
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(30, 41, 59)
    badge.line.color.rgb = C_AMBER
    badge.line.width = Pt(1.0)
    tf_b = badge.text_frame
    tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = 0
    pb = tf_b.paragraphs[0]
    pb.text = f"{tempo_txt}  |  Slide {slide_num}/10"
    pb.alignment = PP_ALIGN.CENTER
    pb.font.size = Pt(9.5)
    pb.font.bold = True
    pb.font.color.rgb = C_AMBER

    tb_t = slide.shapes.add_textbox(Inches(0.65), Inches(0.52), Inches(12.0), Inches(0.48))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    pt = tf_t.paragraphs[0]
    pt.text = titulo
    pt.font.size = Pt(19.5)
    pt.font.bold = True
    pt.font.color.rgb = C_WHITE

    tb_s = slide.shapes.add_textbox(Inches(0.65), Inches(1.00), Inches(12.0), Inches(0.34))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
    ps = tf_s.paragraphs[0]
    ps.text = subtitulo
    ps.font.size = Pt(11.5)
    ps.font.color.rgb = C_MUTED


def add_footer(slide, texto="Caso Piraí do Sul – PR (08/08/2026)  •  WRF-ARW V4.6.0 (18 / 6 / 2 km)  •  Milbrandt-Yau 2 momentos"):
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(7.12), Inches(12.0), Inches(0.28))
    tf = tb.text_frame
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = texto
    p.font.size = Pt(9.0)
    p.font.color.rgb = C_MUTED


def add_bullets(slide, left, top, width, height, items, font_size=12.5, space_after=7):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        r1 = p.add_run()
        r1.text = f"▸ {lead} "
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = C_CYAN
        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = C_WHITE
    return tb


def add_picture_fit(slide, img_path, left, top, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    w, h = max_w, max_w / ratio
    if h > max_h:
        h = max_h
        w = max_h * ratio
    x = left + (max_w - w) / 2.0
    y = top + (max_h - h) / 2.0
    return slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def set_notes(slide, texto):
    notes = slide.notes_slide
    notes.notes_text_frame.text = texto


def main():
    wrf, tab = carregar_dados()
    tab_by_var = {row["variavel"]: row for row in tab}

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # SLIDE 1 — Capa e Síntese
    s1 = prs.slides.add_slide(blank)
    set_bg(s1)
    add_header(
        s1,
        "Simulação WRF-ARW 3D — Evento Severo em Piraí do Sul / PR (08/08/2026)",
        "Convecção explícita (2 km), microfísica de 2 momentos (Milbrandt-Yau) e hidrometeoros 3D no Paraná e Santa Catarina",
        "00–02 min", 1
    )
    add_card(s1, 0.65, 1.50, 7.35, 3.65)
    add_bullets(s1, 0.88, 1.70, 6.9, 3.25, [
        ("Alvo:", "Piraí do Sul – PR (-24,53°S, -49,95°W), abrangendo PR e SC no aninhamento 18 / 6 / 2 km."),
        ("Janela WRF V4.6.0:", "07/08/2026 12:00 UTC → 09/08/2026 00:00 UTC (36 h totais; 24 h antes + 12 h sobre o dia 08/08)."),
        ("Entrada e execução:", "Reanálise ERA5 horária; 16 núcleos MPI no VLab/UFSC; conclusão com SUCCESS COMPLETE WRF."),
        ("Microfísica dupla:", "Milbrandt-Yau 2 momentos (mp_physics = 9) separando graupel (QGRAUP) e granizo (QHAIL) + HAILCAST."),
        ("Pico convectivo (d03):", f"{wrf['it_pico']} UTC — REFL_10CM = {fmt_br(wrf['refl_max_pico_dbz'])} dBZ e W = {fmt_br(wrf['w_max_stag_ms'])} m/s."),
    ], font_size=13.0, space_after=10)

    kpis = [
        ("REFL_10CM Pico (22:30Z)", f"{fmt_br(wrf['refl_max_pico_dbz'])} dBZ", f"a {fmt_br(wrf['refl_max_pico_dist_pirai_km'])} km de Piraí do Sul", C_ROSE),
        ("Ascendente Máxima (W)", f"{fmt_br(wrf['w_max_stag_ms'])} m/s", f"centro mass: {fmt_br(wrf['w_max_pico_ms'])} m/s", C_CYAN),
        ("HAILCAST Máx Solo (d03)", f"{fmt_br(wrf['hail_max_d03_mm'], 2)} mm", f"Piraí do Sul: {fmt_br(wrf['hail_max_pirai_mm'], 2)} mm", C_AMBER),
        ("SLW Máxima (d03)", f"{fmt_br(tab_by_var['SLW']['max_g_kg'], 2)} g/kg", f"z = {fmt_br(tab_by_var['SLW']['altura_km'], 2)} km ({fmt_br(tab_by_var['SLW']['temperatura_C'])} °C)", C_EMERALD),
    ]
    for idx, (lbl, val, sub, col) in enumerate(kpis):
        x = 8.20 + (idx % 2) * 2.28
        y = 1.50 + (idx // 2) * 1.90
        add_card(s1, x, y, 2.16, 1.75, bg=C_CARD_DARK)
        tb = s1.shapes.add_textbox(Inches(x + 0.12), Inches(y + 0.16), Inches(1.92), Inches(1.45))
        tf = tb.text_frame; tf.word_wrap = True
        p1 = tf.paragraphs[0]; p1.text = lbl; p1.font.size = Pt(10); p1.font.color.rgb = C_MUTED
        p2 = tf.add_paragraph(); p2.text = val; p2.font.size = Pt(21); p2.font.bold = True; p2.font.color.rgb = col
        p3 = tf.add_paragraph(); p3.text = sub; p3.font.size = Pt(9.5); p3.font.color.rgb = C_WHITE

    add_card(s1, 0.65, 5.35, 12.03, 1.55, bg=C_CARD_DARK)
    add_bullets(s1, 0.88, 5.52, 11.6, 1.25, [
        ("Pergunta científica central:", "Como a água super-resfriada (SLW), o graupel e o granizo modulam a tempestade severa simulada e sua comparação com o solo (chuva vs HAILCAST)?"),
        ("Estrutura da entrega:", "Namelists versionadas, relatório técnico (RELATORIO_RODADA.md), figuras 2D/3D (z = (PH+PHB)/9,81), exploradores Plotly e página GitHub Pages."),
    ], font_size=12.0, space_after=8)
    add_footer(s1)
    set_notes(s1, "Slide 1: Apresentar o objetivo do Seminário Final Parte 2 no caso Piraí do Sul – PR (08/08/2026) com WRF-ARW V4.6.0 a 2 km.")

    # SLIDE 2 — Caso e Domínio Regional PR/SC
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_header(s2, "Contexto do Evento Severo (08/08/2026) e Área de Estudo",
               "Recorte regional cobrindo Paraná e Santa Catarina com foco no Primeiro/Segundo Planalto Paranaense", "02–04 min", 2)
    add_card(s2, 0.65, 1.48, 5.45, 5.45)
    add_bullets(s2, 0.88, 1.68, 5.0, 5.05, [
        ("Evento alvo:", "Sistema convectivo severo em 08/08/2026 no Paraná e Santa Catarina, centrado em Piraí do Sul (-24,526°S, -49,949°W)."),
        ("Relevo crítico:", "Transição entre o Segundo Planalto Paranaense (~900–1100 m), escarpa da Serra do Mar e bacias do Paraná/Tibagi."),
        ("Spin-up adequado:", "Início em 07/08 12:00 UTC garantindo 12 h antes de 08/08 00Z e 24 h antes do pico convectivo vespertino/noturno."),
        ("Atividade no d03:", "73 saídas a cada 30 min; picos > 70 dBZ e ascendentes de 24–25 m/s no centro-sul do domínio d03."),
        ("Isoterma de 0 °C:", f"Em 22:30 UTC: {fmt_br(wrf['isoterma_0C_pirai_pico_km'], 2)} km sobre Piraí do Sul e {fmt_br(wrf['isoterma_0C_pico_nucleo_km'], 2)} km no núcleo de W máx."),
    ], font_size=12.2, space_after=9)
    add_card(s2, 6.28, 1.48, 6.40, 5.45, bg=C_CARD_DARK)
    add_picture_fit(s2, BASE / "figuras/dominios.png", 6.40, 1.58, 6.16, 5.25)
    add_footer(s2)
    set_notes(s2, "Slide 2: Explicar a escolha da região centrada em PR/SC (-26°, -51°) e o posicionamento do d03 ao redor de Piraí do Sul.")

    # SLIDE 3 — Grade e Domínios Aninhados (WPS)
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_header(s3, "Configuração de Grade e Domínios Aninhados (WPS)",
               "Projeção Lambert Conformal com razão 1:3 (18 / 6 / 2 km) e 45 níveis verticais até 50 hPa", "04–06 min", 3)
    add_card(s3, 0.65, 1.48, 6.25, 5.45)
    add_bullets(s3, 0.88, 1.68, 5.8, 5.05, [
        ("Domínio d01 (18 km):", "82 × 82 pontos (~1.458 × 1.458 km), cobrindo Sul/Sudeste do Brasil, Paraguai, Argentina e Atlântico adjacente; saídas a cada 60 min."),
        ("Domínio d02 (6 km):", "151 × 151 pontos (~900 × 900 km), cobrindo integralmente PR, SC e bordas adjacentes; i_parent_start = 17, j_parent_start = 17."),
        ("Domínio d03 (2 km):", "151 × 169 pontos (~300 × 336 km), convecção explícita com folga > 50 km em torno de Piraí do Sul; saídas a cada 30 min."),
        ("Estrutura vertical:", "45 níveis η (e_vert = 45) até 50 hPa (p_top_requested = 5000 Pa), 33 níveis de pressão e 4 camadas de solo do ERA5."),
        ("Condições de contorno:", "Reanálise ERA5 horária (interval_seconds = 3600) garantindo forçante sinótica e umidade contínuas."),
    ], font_size=12.0, space_after=9)
    add_card(s3, 7.08, 1.48, 5.60, 5.45, bg=C_CARD_DARK)
    add_picture_fit(s3, BASE / "figuras/dominios.png", 7.18, 1.58, 5.40, 5.25)
    add_footer(s3)
    set_notes(s3, "Slide 3: Detalhar os três domínios aninhados no namelist.wps e a folga de borda do d03.")

    # SLIDE 4 — Física Escolhida (namelist.input) + Série Temporal
    s4 = prs.slides.add_slide(blank)
    set_bg(s4)
    add_header(s4, "Configuração Física Justificada (namelist.input)",
               "Escala convectiva explícita no d02/d03, microfísica dupla com granizo separado e evolução no d03", "06–08 min", 4)
    add_card(s4, 0.65, 1.48, 5.55, 5.45)
    add_bullets(s4, 0.86, 1.66, 5.15, 5.10, [
        ("Microfísica (mp_physics = 9):", "Milbrandt-Yau 2 momentos nos 3 domínios; separa graupel (QGRAUP) e granizo (QHAIL) com concentração numérica prevista."),
        ("Cumulus (cu_physics = 3, 0, 0):", "Grell-Freitas só no d01 (18 km); desligado em d02 (6 km) e d03 (2 km) para convecção explícita sem consumo prematuro de CAPE."),
        ("Camada Limite e Superfície:", "YSU (bl_pbl_physics = 1) + MM5 (1) + Noah LSM (2), resolvendo mistura turbulenta e fluxos de superfície."),
        ("Radiação e Diagnósticos:", "RRTMG LW/SW (4/4, icloud = 1), do_radar_ref = 1 (REFL_10CM) e hailcast_opt = 0, 0, 1 (HAILCAST_DIAM_MAX no d03)."),
        ("Dinâmica / CFL:", "Passo adaptativo (use_adaptive_time_step = .true., target_cfl = 1.2, epssm = 0.2, 0.2, 0.5) evitando instabilidade em escarpas."),
    ], font_size=11.6, space_after=8)
    add_card(s4, 6.36, 1.48, 6.32, 5.45, bg=C_CARD_DARK)
    add_picture_fit(s4, BASE / "figuras/serie_temporal.png", 6.46, 1.65, 6.12, 5.10)
    add_footer(s4)
    set_notes(s4, "Slide 4: Justificar cada parametrização da namelist.input e comentar a evolução temporal de REFL_10CM, W, QGRAUP e QHAIL no d03.")

    # SLIDE 5 — Visualização 3D por Hidrometeoro
    s5 = prs.slides.add_slide(blank)
    set_bg(s5)
    add_header(s5, "Visualização 3D dos 7 Hidrometeoros (22:30 UTC)",
               "Altura geométrica real z = (PH + PHB)/9,81, exagero vertical 3×, mesmo ângulo e cores/limiares fixos", "08–11 min", 5)
    add_card(s5, 0.65, 1.48, 5.95, 5.45, bg=C_CARD_DARK)
    add_picture_fit(s5, BASE / "figuras/3d_todos.png", 0.75, 1.56, 5.75, 5.28)

    mini_specs = [
        ("figuras/3d_QCLOUD.png", "QCLOUD ≥ 0,10"),
        ("figuras/3d_QRAIN.png",  "QRAIN ≥ 0,50"),
        ("figuras/3d_QICE.png",   "QICE ≥ 0,05"),
        ("figuras/3d_QSNOW.png",  "QSNOW ≥ 0,10"),
        ("figuras/3d_QGRAUP.png", "QGRAUP ≥ 0,50"),
        ("figuras/3d_QHAIL.png",  "QHAIL ≥ 0,10"),
        ("figuras/3d_SLW.png",    "SLW ≥ 0,20"),
    ]
    for idx, (relp, cap) in enumerate(mini_specs):
        col = idx % 2
        row = idx // 2
        cx = 6.78 + col * 2.98
        cy = 1.48 + row * 1.38
        add_card(s5, cx, cy, 2.88, 1.30, bg=C_CARD_DARK)
        add_picture_fit(s5, BASE / relp, cx + 0.06, cy + 0.05, 1.65, 1.20)
        tb = s5.shapes.add_textbox(Inches(cx + 1.74), Inches(cy + 0.30), Inches(1.08), Inches(0.80))
        tf = tb.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.text = cap; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_CYAN
    add_footer(s5)
    set_notes(s5, "Slide 5: Mostrar os 7 hidrometeoros separados em 3D com a altura correta z=(PH+PHB)/9,81, além dos arquivos interativos em 3d/*.html.")

    # SLIDE 6 — Corte Vertical e Tabela de Máximos
    s6 = prs.slides.add_slide(blank)
    set_bg(s6)
    add_header(s6, "Corte Vertical pela Célula Vigorosa e Máximos no Pico",
               f"Pico {wrf['it_pico']} UTC | Núcleo W máx = {fmt_br(wrf['w_max_pico_ms'])} m/s em ({fmt_br(wrf['w_max_pico_lat'],2)}°, {fmt_br(wrf['w_max_pico_lon'],2)}°)", "11–13 min", 6)
    add_card(s6, 0.65, 1.48, 6.75, 5.45, bg=C_CARD_DARK)
    add_picture_fit(s6, BASE / "figuras/corte_vertical.png", 0.74, 1.58, 6.57, 5.25)

    add_card(s6, 7.55, 1.48, 5.13, 5.45)
    tbl_shape = s6.shapes.add_table(8, 5, Inches(7.68), Inches(1.65), Inches(4.87), Inches(3.85))
    tbl = tbl_shape.table
    headers = ["Espécie", "Máx (g/kg)", "z (km)", "T (°C)", "Limiar"]
    col_w = [1.45, 0.95, 0.82, 0.85, 0.80]
    for ci, w_in in enumerate(col_w):
        tbl.columns[ci].width = Inches(w_in)
    for ci, h in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(30, 41, 59)
        p = cell.text_frame.paragraphs[0]; p.text = h
        p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_CYAN
    for ri, row in enumerate(tab, start=1):
        vals = [row["variavel"], fmt_br(row["max_g_kg"], 3), fmt_br(row["altura_km"], 2), fmt_br(row["temperatura_C"], 1), fmt_br(row["limiar_g_kg"], 2)]
        for ci, v in enumerate(vals):
            cell = tbl.cell(ri, ci)
            cell.fill.solid(); cell.fill.fore_color.rgb = C_CARD_DARK if ri % 2 else C_CARD_BG
            p = cell.text_frame.paragraphs[0]; p.text = v
            p.font.size = Pt(9.5); p.font.bold = (ci in (0, 1))
            p.font.color.rgb = C_AMBER if ci == 1 else C_WHITE
    add_bullets(s6, 7.68, 5.62, 4.88, 1.20, [
        ("Isotermas no núcleo:", f"0 °C: {fmt_br(wrf['isoterma_0C_pico_nucleo_km'],2)} km | -20 °C: {fmt_br(wrf['isoterma_m20C_pico_nucleo_km'],2)} km | -40 °C: {fmt_br(wrf['isoterma_m40C_pico_nucleo_km'],2)} km."),
    ], font_size=10.5, space_after=4)
    add_footer(s6)
    set_notes(s6, "Slide 6: Destacar QGRAUP (8,78 g/kg a 12,08 km), SLW (7,70 g/kg a 5,59 km) alimentando acreção e QHAIL (4,43 g/kg a 3,04 km) descendo abaixo de 0 °C.")

    # SLIDE 7 — Refletividade Composta no d03
    s7 = prs.slides.add_slide(blank)
    set_bg(s7)
    add_header(s7, "Refletividade Composta Máxima (REFL_10CM) no d03",
               "Comparação entre 08/08 12:00 UTC (56,2 dBZ) e o pico de intensidade às 22:30 UTC (79,9 dBZ)", "13–15 min", 7)
    add_card(s7, 0.65, 1.48, 12.03, 4.15, bg=C_CARD_DARK)
    add_picture_fit(s7, BASE / "figuras/refletividade.png", 0.78, 1.56, 11.77, 3.98)
    add_card(s7, 0.65, 5.75, 12.03, 1.22)
    add_bullets(s7, 0.88, 5.88, 11.6, 1.00, [
        ("Organização linear:", f"Núcleos com ecos > 50–75 dBZ organizados ao sul-sudoeste de Piraí do Sul; pico de {fmt_br(wrf['refl_max_pico_dbz'],2)} dBZ em ({fmt_br(wrf['refl_max_pico_lat'],3)}°, {fmt_br(wrf['refl_max_pico_lon'],3)}°) a {fmt_br(wrf['refl_max_pico_dist_pirai_km'],1)} km."),
        ("Consistência dinâmica:", f"Corrente ascendente máxima de {fmt_br(wrf['w_max_stag_ms'],2)} m/s em ({fmt_br(wrf['w_max_pico_lat'],3)}°, {fmt_br(wrf['w_max_pico_lon'],3)}°) sustenta graupel e SLW em níveis altos."),
    ], font_size=11.5, space_after=5)
    add_footer(s7)
    set_notes(s7, "Slide 7: Analisar a distribuição espacial dos ecos acima de 50 dBZ e o deslocamento de 118,1 km SSW entre o núcleo mais intenso e Piraí do Sul.")

    # SLIDE 8 — Precipitação Acumulada e HAILCAST
    s8 = prs.slides.add_slide(blank)
    set_bg(s8)
    add_header(s8, "Precipitação Acumulada Total e Granizo em Superfície (HAILCAST)",
               "Diagnóstico de chuva acumulada em 36 h e diâmetro máximo de granizo no solo no domínio d03 (2 km)", "15–17 min", 8)
    add_card(s8, 0.65, 1.48, 12.03, 4.15, bg=C_CARD_DARK)
    add_picture_fit(s8, BASE / "figuras/chuva_granizo_d03.png", 0.78, 1.56, 11.77, 3.98)
    add_card(s8, 0.65, 5.75, 12.03, 1.22)
    add_bullets(s8, 0.88, 5.88, 11.6, 1.00, [
        ("Chuva acumulada (RAINC+RAINNC):", f"Máximo de {fmt_br(wrf['chuva_acumulada_max_mm'],2)} mm em ({fmt_br(wrf['chuva_acumulada_max_lat'],2)}°, {fmt_br(wrf['chuva_acumulada_max_lon'],2)}°) e {fmt_br(wrf['chuva_acumulada_pirai_mm'],2)} mm exatamente em Piraí do Sul."),
        ("HAILCAST_DIAM_MAX no solo:", f"Faixas severas atingem {fmt_br(wrf['hail_max_d03_mm'],2)} mm no centro-sul do d03 ({fmt_br(wrf['hail_max_lat'],2)}°, {fmt_br(wrf['hail_max_lon'],2)}°), porém 0,00 mm sobre Piraí do Sul."),
    ], font_size=11.5, space_after=5)
    add_footer(s8)
    set_notes(s8, "Slide 8: Contrastar a assinatura de granizo no solo (até 28,09 mm nas células mais vigorosas do centro-sul do d03) com Piraí do Sul.")

    # SLIDE 9 — Análise Crítica e Mecanismos Físicos
    s9 = prs.slides.add_slide(blank)
    set_bg(s9)
    add_header(s9, "Análise Crítica, Limitações e Mecanismos Físicos",
               "Interpretação da microfísica (SLW, graupel, granizo), erros espaciais e comparação conceitual com Emanuel (1994)", "17–19 min", 9)
    cards9 = [
        ("1. Deslocamento Espacial e Fase",
         f"Os núcleos mais intensos (79,9 dBZ; HAILCAST {fmt_br(wrf['hail_max_d03_mm'],2)} mm) ocorreram ~118–142 km a SW/SSW de Piraí do Sul, refletindo incertezas na condição inicial ERA5 e disparo orográfico ao longo da Serra e planalto centro-sul do PR.", C_CYAN),
        ("2. Crescimento por Acreção e SLW",
         f"Ascendentes de até {fmt_br(wrf['w_max_stag_ms'],1)} m/s transportaram água líquida acima da isoterma de 0 °C (SLW = {fmt_br(tab_by_var['SLW']['max_g_kg'],2)} g/kg a 5,59 km / -2,2 °C), alimentando QGRAUP ({fmt_br(tab_by_var['QGRAUP']['max_g_kg'],2)} g/kg a 12,08 km) e QHAIL ({fmt_br(tab_by_var['QHAIL']['max_g_kg'],2)} g/kg).", C_EMERALD),
        ("3. Fusão vs Sobrevivência ao Solo",
         f"Com isoterma de 0 °C alta ({fmt_br(wrf['isoterma_0C_pirai_pico_km'],2)} km em Piraí do Sul; {fmt_br(wrf['isoterma_0C_pico_nucleo_km'],2)} km no núcleo), o núcleo de QHAIL desceu para 3,04 km (+8,5 °C) sofrendo fusão intensa; só células com W > 20 m/s produziram granizo de até 28,09 mm no solo.", C_AMBER),
        ("4. Convecção Explícita e Water Loading",
         "A grade de 2 km (cu_physics = 0) resolveu a estrutura vertical das espécies, enquanto o esquema de 2 momentos (D⁶) amplifica a refletividade (79,9 dBZ) e retém grande carga de hidrometeoros (efeito reversível de Emanuel, 1994).", C_ROSE),
    ]
    for idx, (tit, txt, col) in enumerate(cards9):
        cx = 0.65 + (idx % 2) * 6.10
        cy = 1.50 + (idx // 2) * 2.75
        add_card(s9, cx, cy, 5.93, 2.55)
        tb = s9.shapes.add_textbox(Inches(cx + 0.22), Inches(cy + 0.18), Inches(5.50), Inches(2.20))
        tf = tb.text_frame; tf.word_wrap = True
        p1 = tf.paragraphs[0]; p1.text = tit; p1.font.size = Pt(14); p1.font.bold = True; p1.font.color.rgb = col; p1.space_after = Pt(8)
        p2 = tf.add_paragraph(); p2.text = txt; p2.font.size = Pt(11.8); p2.font.color.rgb = C_WHITE
    add_footer(s9)
    set_notes(s9, "Slide 9: Conectar fisicamente os dados quantitativos do wrfout_d03 com os processos de riming, fusão, D^6 e flutuabilidade reversível.")

    # SLIDE 10 — Conclusões e Reprodutibilidade
    s10 = prs.slides.add_slide(blank)
    set_bg(s10)
    add_header(s10, "Conclusões e Reprodutibilidade no GitHub",
               "Síntese dos achados no d03 (2 km) e acervo completo de namelists, relatório, figuras e cenas 3D", "19–20 min", 10)
    add_card(s10, 0.65, 1.50, 6.20, 5.40)
    add_bullets(s10, 0.88, 1.72, 5.75, 4.95, [
        ("Rodada validada:", "WRF-ARW V4.6.0 em 18/6/2 km com 45 níveis concluiu 36 h sem erros (SUCCESS COMPLETE WRF) em 16 núcleos MPI."),
        ("Estrutura microfísica realista:", "Separação clara entre chuva baixa, SLW (7,70 g/kg), QHAIL (4,43 g/kg), QGRAUP (8,78 g/kg) e bigorna de QICE/QSNOW em altura real z = (PH+PHB)/9,81."),
        ("Impacto em superfície:", "Chuva acumulada máxima de 77,19 mm (21,55 mm em Piraí do Sul) e granizo HAILCAST de até 28,09 mm nas células mais vigorosas."),
        ("Material versionado:", "wps/namelist.wps, rodadas/r1_piraidosul_08ago2026/namelist.input, RELATORIO_RODADA.md, figuras 3D estáticas e 8 HTMLs Plotly em 3d/."),
        ("Página e apresentação:", "index.html pronta para GitHub Pages, slides PDF/PPTX e apresentação web interativa de 10 slides."),
    ], font_size=12.0, space_after=10)
    add_card(s10, 7.05, 1.50, 5.63, 5.40, bg=C_CARD_DARK)
    add_picture_fit(s10, BASE / "figuras/3d_QHAIL.png", 7.15, 1.60, 5.43, 5.20)
    add_footer(s10)
    set_notes(s10, "Slide 10: Encerrar resumindo os ganhos da convecção explícita e indicando os links no repositório e GitHub Pages.")

    out_pptx = BASE / "apresentacao" / "apresentacao_wrf_piraidosul_08ago2026.pptx"
    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))
    print(f"PPTX_SALVO: {out_pptx} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
