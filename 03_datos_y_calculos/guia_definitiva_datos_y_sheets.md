# Investigación: Alquileres de Corta Estancia (Airbnb) y Asequibilidad del Arriendo en Medellín (2023–2024; contexto 2021–2024)

**Curso:** Microeconomía II — Universidad de Antioquia  
**Contenido del repositorio:** Reportes verificados, revisión de literatura, series limpias para Google Sheets, gráficos PNG y transcripciones completas en Markdown de los documentos fuente.

---

## 1. Reportes de investigación verificados
- [reporte_fuentes_verificadas.md](../02_fuentes_primarias/reportes_verificados/reporte_fuentes_verificadas.md) — Ronda 1: Series DANE (IPC, ICCV/ICOCED, ELIC), RNT/AirDNA local, déficit habitacional y bibliografía base.
- [reporte_fuentes_ronda2.md](../02_fuentes_primarias/reportes_verificados/reporte_fuentes_ronda2.md) — Ronda 2: Extracción directa de Fonseca & Giraldo (2026), Garrido-Rodríguez (2025), tasas hipotecarias BanRep (2021–2024) y datos abiertos.
- [reporte_fuentes_pot_gremios.md](../02_fuentes_primarias/reportes_verificados/reporte_fuentes_pot_gremios.md) — Ronda 3: Verificación primaria de cifras del debate POT Medellín y gremios (`179.521` viviendas, `16.232` lotes, `72 %`, `4.500` familias, `$435.000M`).
- [reporte_adr_ocupacion_medellin.md](../02_fuentes_primarias/reportes_verificados/reporte_adr_ocupacion_medellin.md) — Ronda 4: ADR, ocupación e ingresos Airbnb/vivienda turística, RNT y serie hotelera DANE EMA / Cotelco (2021–2024).
- [reporte_canones_cop_medellin.md](../02_fuentes_primarias/reportes_verificados/reporte_canones_cop_medellin.md) — Ronda 5: Cánones de arriendo en `COP/m²` por estrato y comuna (La Lonja), variaciones vs. Ley 820 y tenencia ECV / Medellín Cómo Vamos.
- [literatura_expandida_verificada.md](../02_fuentes_primarias/literatura_indexada/literatura_expandida_verificada.md) — Ronda 6: 8 estudios académicos adicionales verificados (América Latina/Colombia, regulación/controles de arriendo y teoría urbana/externalidades).
- [marco_normativo_leyes.md](../02_fuentes_primarias/normativa/marco_normativo_leyes.md) — Ronda 7: Compendio y transcripción limpia de artículos clave (Ley 820/2003, Ley 675/2001, Ley 2068/2020, Ley 1564/2012 Art. 384 y Acuerdo 48/2014).

---

## 2. Datos estructurados listos para Google Sheets (`series_dane_banrep/` y `libro_maestro_calculo/`)
- [datos_investigacion_medellin_master.xlsx](./libro_maestro_calculo/datos_investigacion_medellin_master.xlsx) — Libro maestro de 5 pestañas.
- [01_dane_ipc_costos_licencias.csv](./series_dane_banrep/01_dane_ipc_costos_licencias.csv) — IPC, ICCV/ICOCED y ELIC (1.755 filas).
- [02_banrep_tasas_hipotecarias.csv](./series_dane_banrep/02_banrep_tasas_hipotecarias.csv) — Tasas hipotecarias BanRep 2021–2024 (48 filas).
- [03_dane_ema_ocupacion_hotelera.csv](./series_dane_banrep/03_dane_ema_ocupacion_hotelera.csv) — Ocupación hotelera DANE EMA Antioquia vs. Nacional 2021–2024 (48 filas).
- [04_canones_arriendo_y_tenencia_medellin.csv](./series_dane_banrep/04_canones_arriendo_y_tenencia_medellin.csv) — Cánones `COP/m²`, variaciones, topes Ley 820 y tenencia ECV (52 filas).
- [05_airbnb_rnt_y_pot_medellin.csv](./series_dane_banrep/05_airbnb_rnt_y_pot_medellin.csv) — ADR, ocupación, ingresos Airbnb, RNT y cifras POT (41 filas).

---

## 3. Gráficos y scripts reproducibles
- [grafico_arriendos_med_vs_bog.png](../05_poster_y_visuales/graficas_poster/grafico_arriendos_med_vs_bog.png)
- [grafico_proxy_medellin.png](../05_poster_y_visuales/graficas_poster/grafico_proxy_medellin.png)
- [procesar_dane.py](./scripts/procesar_dane.py)
- [exportar_para_sheets.py](./scripts/exportar_para_sheets.py)

---

## 4. Transcripciones completas de documentos PDF (`transcripciones_md/`)
1. [01_fonseca_giraldo_2026_medellin.md](../02_fuentes_primarias/literatura_indexada/transcripciones_md/01_fonseca_giraldo_2026_medellin.md) — Fonseca Galvis & Giraldo Palomino (2026), *Vniversitas Económica* Vol. 26 No. 3 (38 págs.).
2. [02_garrido_rodriguez_2025_cdmx_eure.md](../02_fuentes_primarias/literatura_indexada/transcripciones_md/02_garrido_rodriguez_2025_cdmx_eure.md) — Garrido-Rodríguez (2025), *EURE* Vol. 51 No. 154, CDMX (25 págs.).
3. [03_camacol_informe_economico_124_rentas_cortas.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/03_camacol_informe_economico_124_rentas_cortas.md) — Camacol, *Informe Económico No. 124* (dic. 2025, 17 págs.).
4. [04_la_lonja_arrendamiento_valle_de_aburra_2024.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/04_la_lonja_arrendamiento_valle_de_aburra_2024.md) — La Lonja, *Mercado de arrendamiento en el Valle de Aburrá* (2024, 17 págs.).
5. [05_medellin_como_vamos_vivienda_2025.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/05_medellin_como_vamos_vivienda_2025.md) — Medellín Cómo Vamos, *Problema público de la vivienda en Medellín* (oct. 2025, 39 págs.).
6. [06_dane_ema_boletin_dic_2021.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/06_dane_ema_boletin_dic_2021.md) — DANE Boletín EMA Diciembre 2021 (23 págs.).
7. [07_dane_ema_boletin_dic_2022.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/07_dane_ema_boletin_dic_2022.md) — DANE Boletín EMA Diciembre 2022 (23 págs.).
8. [08_dane_ema_boletin_dic_2023.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/08_dane_ema_boletin_dic_2023.md) — DANE Boletín EMA Diciembre 2023 (23 págs.).
9. [09_dane_ema_boletin_dic_2024.md](../02_fuentes_primarias/reportes_verificados/transcripciones_md/09_dane_ema_boletin_dic_2024.md) — DANE Boletín EMA Diciembre 2024 (23 págs.).
