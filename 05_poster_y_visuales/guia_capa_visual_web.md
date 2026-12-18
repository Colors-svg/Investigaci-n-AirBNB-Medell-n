# Guía de Capa Visual Web e Ideas de Gráficas Interactivas

**Proyecto:** Sustitución hacia alquileres de corta estancia y asequibilidad del arriendo residencial en el municipio de Medellín, 2023–2024  
**Autores:** Juan Manuel Giraldo, Juan Mesa y Yuber Londoño (Universidad de Antioquia — Microeconomía II)  
**Objetivo:** Servir como contrato técnico y editorial para que el agente de Studio construya la página web interactiva de la investigación usando exclusivamente datos verificados del repositorio.

---

## 1. Identidad visual y paleta institucional UdeA

Usar un diseño sobrio tipo publicación académica (alto contraste, espacio en blanco amplio, sin íconos decorativos ni exceso de negrillas) con colores institucionales rebajados (`~55 %` de opacidad en rellenos y series superpuestas):

| Token | Hex | Uso recomendado |
|---|---|---|
| `udea_verde_osc` | `#026937` | Títulos, Medellín, énfasis principal |
| `udea_verde_med` | `#35944B` | Mercado nuevo, barras positivas |
| `udea_menta` | `#069A7E` | Arriendo tradicional, series complementarias |
| `udea_azul` | `#137598` | Bogotá, D.C., licencias ELIC, series reales |
| `udea_rojo` | `#EF434D` | Topes legales (Ley 820), alertas |
| `udea_naranja` | `#F9A12C` | Polo turístico (El Poblado) |
| `udea_morado` | `#532D87` | Referencia Airbnb / ingresos brutos |
| `udea_vino` | `#70205B` | Tasa hipotecaria real de Fisher |

---

## 2. Fuentes de datos y activos listos para consumir

1. **Benchmarking internacional (18 casos):** [`../03_datos_y_calculos/benchmarking/benchmarking.json`](../03_datos_y_calculos/benchmarking/benchmarking.json) y [`benchmarking_internacional.csv`](../03_datos_y_calculos/benchmarking/benchmarking_internacional.csv).
2. **Enfoques multidimensionales sobre Airbnb (5 ejes, 11 estudios):** [`../03_datos_y_calculos/benchmarking/enfoques_multidimensionales.json`](../03_datos_y_calculos/benchmarking/enfoques_multidimensionales.json) y [`enfoques_multidimensionales.csv`](../03_datos_y_calculos/benchmarking/enfoques_multidimensionales.csv).
3. **Subpáginas de leyes y fichas-resumen en Markdown:**
   - `02_fuentes_primarias/normativa/ley_820_de_2003_texto_completo.md` (ley pública completa parseada) y `marco_normativo_leyes.md`.
   - `02_fuentes_primarias/literatura_indexada/fichas_resumen/indice_fichas.json` (menú automático de las 22 fichas-resumen con encabezado YAML y enlace/DOI oficial).
4. **Series oficiales limpias (DANE, BanRep, La Lonja, ECV, RNT/POT):**
   - `03_datos_y_calculos/series_dane_banrep/01_dane_ipc_costos_licencias.csv`
   - `03_datos_y_calculos/series_dane_banrep/02_banrep_tasas_hipotecarias.csv`
   - `03_datos_y_calculos/series_dane_banrep/03_dane_ema_ocupacion_hotelera.csv`
   - `03_datos_y_calculos/series_dane_banrep/04_canones_arriendo_y_tenencia_medellin.csv`
   - `03_datos_y_calculos/series_dane_banrep/05_airbnb_rnt_y_pot_medellin.csv`
3. **Gráficas SVG vectoriales base (generadas con R):**
   - `05_poster_y_visuales/graficas_poster/grafica_1_brecha_fisher.svg`
   - `05_poster_y_visuales/graficas_poster/grafica_2_elic_tasa_real.svg`
   - `05_poster_y_visuales/graficas_poster/grafica_3_prima_arbitraje.svg`
   - `05_poster_y_visuales/graficas_poster/grafica_4_derrame_rawls.svg`
   - `05_poster_y_visuales/graficas_poster/grafica_5_ipc_alojamiento.svg`
4. **Póster y QR:**
   - `05_poster_y_visuales/vectores_svg/poster_v2_actualizado.svg` (con correcciones de auditoría aplicadas)
   - `05_poster_y_visuales/vectores_svg/qr_investigacion.svg`
   - `05_poster_y_visuales/graficas_poster/poster_v2_referencia.pdf` (referencia visual previa)
5. **Texto académico y referencias:**
   - `04_documento_academico/documento_final/marco_teorico_y_metodologia_formal_definitivo.md`
   - `04_documento_academico/referencias_apa7/referencias_apa7.md`

---

## 3. Ideas de gráficas y módulos interactivos (respaldados en datos reales)

1. **Mapa mundial / tabla filtrable de *benchmarking* (`benchmarking.json`):**
   - Filtros por `region` (`América Latina`, `América del Norte`, `Europa`, `Asia-Pacífico`) y por solidez de identificación (`es_causal`: causal vs. correlacional/descriptivo/financiado por industria).
   - Tarjeta desplegable por ciudad mostrando `pct_parque_o_anuncios`, `concentracion_y_profesionalizacion`, `efecto_arriendo_o_precio`, `limitacion_o_critica` y enlace DOI/URL.
   - Destacado visual explicando por qué un `~1 %` agregado en Medellín (o `1,4 %` en Londres) genera choques severos cuando se concentra en 2–3 comunas.
2. **Gráfica 1 — Brecha de mercado dual (2021–2024\*):**
   - Barras de cánones nuevos (La Lonja: `+10,5 %`, `+21,0 %`, `+27,0 %`, `+6,3 %*`) contra tope Ley 820 y canon real (Fisher). Tooltip mostrando la fórmula exacta de Fisher y la nota de corte parcial `*2024`.
3. **Gráfica 2 — Oferta rígida vs. tasa real de crédito:**
   - Eje doble con área licenciada ELIC en Medellín (`-39,4 %` en 2023) y tasa hipotecaria real No VIS Fisher (`2,25 %` en 2022 → `6,72 %` en 2024).
4. **Gráfica 3 — Simulador de prima de arbitraje (slider de m²):**
   - Control deslizante de tamaño del apartamento (`45` a `110 m²`) que multiplica los `COP/m²` verificados de La Lonja 2024 (`04_canones_arriendo_y_tenencia_medellin.csv`) en El Poblado, Laureles-Estadio, Belén y La América, comparándolos frente a la línea de referencia de ingreso bruto mensual en Airbnb (`$4,58 M/mes*`, corte oct-2025 antes de gastos).
5. **Gráfica 4 — Efecto derrame espacial (mayo 2023):**
   - Barras horizontales ordenadas comparando barrios intermedios/residenciales frente al polo turístico (El Poblado) y la línea vertical del tope Ley 820 (`13,12 %`).
6. **Gráfica 5 — Explorador IPC División 04 (Alojamiento, 2021–2024):**
   - Selector de series (`Medellín`, `Bogotá, D.C.`, `Total Nacional`, `47` observaciones disponibles) con franja sombreada para el periodo base `2023–2024`.
7. **Indicadores estructurales (tarjetas sobrias de contexto y conclusiones):**
   - Transformación demográfica del Valle de Aburrá: hogares de 1 a 3 personas pasaron del **`51 %` al `68 %`**.
   - Hogares en arriendo en Medellín: del **`34 %` al `44 %`** (`46,5 %` en ECV).
   - Informalidad laboral: **`38,5 %`** (barrera frente a codeudores y seguros de Ley 820 → arriendos sin contrato escrito).
   - Ejecución corredor del río (`AIE MEDRío`): **`3.049` de `111.000` viviendas (`2,7 %`)** y aclaración sobre las *construcciones grises* (edificaciones densas con soluciones habitacionales deficientes).
8. **Sección de política pública (trazabilidad estricta):**
   - Tres tarjetas derivadas directamente del análisis: (1) planes de habitabilidad digna entendidos como **provisión pública** (no bienes públicos puros, criterio de Rawls); (2) expansión de transporte público integrado para habilitar nuevas zonas residenciales; (3) Ley de financiamiento e incentivos fiscales y catastrales coordinados.
9. **Módulo «Más allá del arriendo: 5 efectos de Airbnb» (`enfoques_multidimensionales.json`):**
   - Selector por pestañas de las 5 dimensiones: *Sustitución hotelera y bienestar*, *Discriminación, confianza y diseño de mercado*, *Amenidades barriales y comercio local*, *Gobernanza urbana, evasión fiscal y seguridad*, y *Riqueza inmobiliaria y carteras*. Cada tarjeta enlaza a su ficha-resumen `.md` vía `ruta_ficha_md` y a su DOI oficial.

---

## 4. Restricciones obligatorias para el agente de Studio

- **Cero subsidios:** no incluir menciones ni tarjetas de subsidios al arriendo en ningún componente.
- **Formato numérico:** usar coma decimal en español (`27,0 %`, `2,25 %`, `6,72 %`) en etiquetas, ejes y tooltips.
- **Terminología en español:** evitar anglicismos innecesarios (*desplazamiento selectivo por capacidad de pago*, *efecto derrame*, *alquileres de corta estancia*).
- **Contradicciones conocidas:** atribuir explícitamente las cifras de `72 %` (interpretación de plataformas/gremios frente al `86 %` estable según DAP/Concejo), `4.500 familias` (Asohost) vs. `~2.927` viviendas en baja mixtura (Concejo/RNT) y `COP 435.000 millones` (ingresos brutos 2025, Airbnb Newsroom).
- **Crítica metodológica:** etiquetar a Barron, Kung y Proserpio (2021) como estudio controversial por variables instrumentales débiles, y a Infometrics (2024) como estudio financiado por Airbnb.
- **Higiene editorial:** no citar ni enlazar archivos de `01_reglas_y_recursos_auxiliares/` dentro de la web pública.
