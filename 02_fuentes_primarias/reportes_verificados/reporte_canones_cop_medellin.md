# Reporte de Cánones de Arriendo Promedio en COP por Estrato y Comuna en Medellín (2021–2024)

**Proyecto:** Investigación Microeconomía II — Universidad de Antioquia  
**Objetivo:** Rastrear cifras públicas y verificables sobre precios nominales de arriendo residencial en COP en Medellín (2021–2024) por estrato, comuna/zona o tipología, diferenciando precios de oferta (mercado/anuncios nuevos) frente a arriendos efectivos (contratos renovados/encuestas de hogares).  
**Nota técnica:** Durante esta sesión el subsistema de navegador interactivo (`webview_browser`) presentó error de tiempo de espera (`WEBVIEW_BROWSER_UNAVAILABLE`), por lo que la verificación de todas las URLs, artículos y documentos PDF primarios se realizó directamente mediante descarga HTTP y extracción textual/visual en Python.

---

## 1. Tabla comparativa de precios y variaciones encontradas

### 1.1 Precios promedio por metro cuadrado (COP/m²) y cánones nominales (COP/mes)

| Año / Corte | Zona / Comuna / Estrato | Valor hallado (COP/m² o COP/mes) | Tipología / Unidad | Tipo de dato (Oferta vs. Efectivo) | Fuente | URL exacta |
|---|---|---|---|---|---|---|
| **2024** (corte informe) | **El Poblado** — Estrato 5 | **$41.800 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario (contratos y avalúos / oferta) | La Lonja de Propiedad Raíz de Medellín y Antioquia (*Mercado de arrendamiento en el Valle de Aburrá*, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **El Poblado** — Estrato 6 | **$44.900 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Envigado** — Estrato 5 / Estrato 6 | **$36.600 / m²** (E.5) · **$43.100 / m²** (E.6) | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Belén** — Estrato 4 / Estrato 5 | **$34.600 / m²** (E.4) · **$37.100 / m²** (E.5) | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Laureles-Estadio** — Estrato 5 | **$34.300 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Sabaneta** — Estrato 4 | **$34.400 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Boston** — Estrato 4 | **$33.600 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Occidente** — Estrato 4 / Estrato 5 | **$31.900 / m²** (E.4) · **$32.400 / m²** (E.5) | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **La América** — Estrato 4 / Estrato 5 | **$29.800 / m²** (E.4) · **$31.900 / m²** (E.5) | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2024** (corte informe) | **Bello** — Estrato 4 | **$27.100 / m²** | Apartamentos residenciales (promedio por m²) | Mercado inmobiliario | La Lonja (2024, p. 7) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **Mayo 2023** | **Medellín** (por tamaño de inmueble) | Apartaestudio: **$35.000 / m²**<br>Apto. >100 m²: **$26.000 / m²** | Apartaestudios vs. apartamentos grandes (>100 m²) | Oferta / mercado inmobiliario | *La República* citando análisis sectorial (2 may. 2023) | https://www.larepublica.co/economia/estas-son-las-seis-razones-que-explican-el-alza-de-los-arriendos-durante-el-ultimo-ano-3604264 |
| **Octubre 2025** (ref. pospandemia) | **Medellín** (zonas intermedias / bien ubicadas) | Apto. mediano en zonas intermedias: **>$2.500.000 / mes**<br>Apto. pequeño bien ubicado: **~$2.000.000 / mes** | Canon mensual total en COP (*"hasta $1 millón menos antes de 2020"*) | Mercado inmobiliario / prensa económica | *El Colombiano* (21 oct. 2025) | https://www.elcolombiano.com/negocios/costo-arriendo-medellin-bogota-dane-lonja-diferencias-JH30156791 |

---

### 1.2 Variaciones anuales (%) de cánones de arriendo y contraste regulatorio (2021–2024)

| Año / Periodo | Cobertura / Segmento | Variación anual (%) | Tope legal Ley 820 (renovación contratos) | Fuente | URL exacta |
|---|---|---|---|---|---|
| **2021** | Valle de Aburrá — vivienda (mercado) | **+10,5 %** *(vs. +10,1 % en 2020 y +11,4 % en 2019)* | **1,61 %** *(IPC cierre 2020)* | La Lonja (2024, p. 9) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **2022** | Valle de Aburrá — vivienda (mercado) | **+21,0 %** | **5,62 %** *(IPC cierre 2021)* | La Lonja (2024, p. 9; oct. 2025) | https://lonja.org.co/arrendamiento-vivienda-medellin-bogota-se-cerro-brecha/ |
| **2023** | Valle de Aburrá — vivienda (mercado) | **+27,0 %** | **13,12 %** *(IPC cierre 2022, Fedelonjas)* | La Lonja (2024, p. 9) y *La República* (2 may. 2023) | https://lonja.org.co/arrendamiento-vivienda-medellin-bogota-se-cerro-brecha/ |
| **2024\*** *(parcial a jul. 2024)* | Valle de Aburrá — vivienda (mercado) | **+6,3 %** *(corte parcial primer semestre / jul. 2024)* | **9,28 %** *(IPC cierre 2023)* | La Lonja (2024, p. 9) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **Mar. 2022 – Mar. 2023** | Medellín — casas (*El Libertador Index*) | **+7,5 %** anual *(2.º mayor alza nacional tras Barranquilla 7,8 %)* | 13,12 % | *La República* citando El Libertador Index (2 may. 2023) | https://www.larepublica.co/economia/estas-son-las-seis-razones-que-explican-el-alza-de-los-arriendos-durante-el-ultimo-ano-3604264 |
| **Mayo 2023** (anual por barrios) | Medellín — **Apartamentos** | Guayabal **+42,70 %**, La América **+23,31 %**, El Poblado **+23,29 %**, San Cristóbal **+23,20 %**, Aranjuez **+21,00 %** | 13,12 % | *La República* citando Consejo Inmobiliario (2 may. 2023) | https://www.larepublica.co/economia/estas-son-las-seis-razones-que-explican-el-alza-de-los-arriendos-durante-el-ultimo-ano-3604264 |
| **Mayo 2023** (anual por barrios) | Medellín — **Casas** | Aranjuez **+36,10 %**, Belén **+27,88 %**, El Poblado **+23,70 %**, La América **+14,62 %**, Castilla **+10,67 %** | 13,12 % | *La República* citando Consejo Inmobiliario (2 may. 2023) | https://www.larepublica.co/economia/estas-son-las-seis-razones-que-explican-el-alza-de-los-arriendos-durante-el-ultimo-ano-3604264 |

---

### 1.3 Tenencia en arriendo y gasto/estructura habitacional (ECV y Medellín Cómo Vamos, 2021–2024)

Las fuentes oficiales distritales (**Encuesta de Calidad de Vida — ECV** de la Alcaldía de Medellín y los informes de **Medellín Cómo Vamos**) **no publican un tabulado abierto de cánones promedio en COP por estrato o comuna**; en su lugar documentan la expansión estructural de los hogares arrendatarios:

| Indicador | Cobertura / Desagregación | Cifras verificadas | Fuente | URL exacta |
|---|---|---|---|---|
| **Hogares en arriendo o subarriendo (%)** | Medellín total (serie ECV) | 2004: **34 %** → 2012: **35 %** → 2018: **36 %** → 2024: **44 %** *(vivienda propia cayó de 61 % en 2004 a 48 % en 2024)* | Medellín Cómo Vamos / ECV Alcaldía (8 oct. 2025, p. 27) | https://www.medellincomovamos.org/wp-content/uploads/2025/10/20251008_Presentacioin-VIVIENDA.pdf |
| **Hogares en arriendo o subarriendo por territorio (ECV 2024)** | Comunas / corregimientos | Santa Elena **58 %**, Manrique **51 %**, La Candelaria **50 %**, Buenos Aires **47 %**, Villa Hermosa **47 %**, promedio resto de la ciudad **42 %**, El Poblado **26 %** | Medellín Cómo Vamos / ECV Alcaldía (8 oct. 2025, p. 27) | https://www.medellincomovamos.org/wp-content/uploads/2025/10/20251008_Presentacioin-VIVIENDA.pdf |
| **Tamaño del mercado residencial en arriendo** | Municipios del Valle de Aburrá | Medellín: **311.214** viviendas; Bello: **57.071**; Itagüí: **42.702**; Envigado: **27.243**; Sabaneta: **13.824**; Total AMVA: **491.698** | La Lonja (2024, p. 6) | https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf |
| **Índice espacial relativo de arriendos (2008–2024)** | 18 áreas metropolitanas (Bogotá = ref.) | **Medellín alcanzó el 1.º lugar como la ciudad más costosa para arrendar en Colombia en 2024** (superando a Bogotá y Cartagena tras ajustar por calidad vía índices Fisher) | Banco de la República — DTSER 335 (GEIH DANE) | https://investiga.banrep.gov.co/es/documentos/dtser-335 |

---

## 2. Notas metodológicas sobre comparabilidad y brechas

1. **Oferta nueva (sin tope Ley 820) vs. Arriendo efectivo (contratos vigentes):**
   - La **Ley 820 de 2003** (art. 20) limita el incremento anual de contratos de arrendamiento de vivienda urbana vigentes al IPC del año calendario inmediatamente anterior (**5,62 % en 2022**, **13,12 % en 2023**, **9,28 % en 2024**).
   - Por el contrario, cuando un inmueble entra nuevo al mercado o cambia de inquilino, el precio se fija libremente (con el tope teórico del 1 % del valor comercial). Esto explica por qué el IPC de Arriendo efectivo del DANE (que pondera contratos vigentes y renovados) crece cerca de los topes legales, mientras que **La Lonja** registró alzas de mercado de **21 % en 2022** y **27 % en 2023** en el Valle de Aburrá.
2. **Controversia La Lonja vs. DANE / Banco de la República (octubre 2025):**
   - El estudio del **Banco de la República (DTSER-335)** basado en microdatos de la **GEIH del DANE** concluyó que **Medellín superó a Bogotá en 2024** como la ciudad más costosa para arrendar al ajustar por características de la vivienda.
   - **La Lonja** (con base en 9.300 datos reales de mercado en estratos 4, 5 y 6) objetó que la GEIH/ECV depende de **autorreportes de los hogares** (susceptibles de sesgo de percepción o mezcla de estratos) y sostuvo que en mercado formal **Bogotá sigue siendo 19 % más cara en promedio** (y **6 %** en apartamentos de 70–120 m²), aunque reconoció que la brecha se cerró drásticamente frente al **38 %** de 2020.
3. **Ausencia de series históricas públicas continuas 2021–2024 por estrato 1–3 y comuna:**
   - Los tabulados públicos de **La Lonja** cubren principalmente **estratos 4, 5 y 6** (donde opera el mercado inmobiliario formal afiliado), sin serie pública gratuita año a año para estratos 1, 2 y 3.
   - **Medellín Cómo Vamos** (oct. 2025, p. 36) señala explícitamente la inexistencia de *"Sistemas de información públicos de precios por m2 para venta y arrendamiento"* en el Distrito.
   - Portales como Fincaraíz, Metrocuadrado y Properati no mantienen archivos históricos abiertos descargables 2021–2024 por comuna en COP/mes.

---

## 3. Referencias (APA 7)

- Corporación Lonja de Propiedad Raíz de Medellín y Antioquia. (2024). *Mercado de arrendamiento en el Valle de Aburrá* [Presentación institucional]. https://lonja.org.co/wp-content/uploads/documentos-afiliados/Mercado-de-arrendamiento-en-el-Valle-de-Aburra-.pdf
- Corporación Lonja de Propiedad Raíz de Medellín y Antioquia. (2025, 23 de octubre). *Arrendamiento de vivienda: ¿Es más costoso en Medellín que en Bogotá o se cerró la brecha?* https://lonja.org.co/arrendamiento-vivienda-medellin-bogota-se-cerro-brecha/
- El Colombiano. (2025, 21 de octubre). *¿Es más caro arrendar en Medellín que en Bogotá? Datos del Dane y Banrep son diferentes a los de la Lonja*. https://www.elcolombiano.com/negocios/costo-arriendo-medellin-bogota-dane-lonja-diferencias-JH30156791
- Galvis-Aponte, L. A., Ortega-Arrieta, A. I., & Rivera-Zárate, A. M. (2025). *Disparidades regionales en los precios de arrendamiento de vivienda urbana en Colombia: una evaluación empírica* (Documentos de Trabajo Sobre Economía Regional y Urbana No. 335). Banco de la República. https://investiga.banrep.gov.co/es/documentos/dtser-335
- La República. (2023, 2 de mayo). *Estas son las seis razones que explican el alza de los arriendos durante el último año*. https://www.larepublica.co/economia/estas-son-las-seis-razones-que-explican-el-alza-de-los-arriendos-durante-el-ultimo-ano-3604264
- Medellín Cómo Vamos. (2025, 8 de octubre). *Problema público de la vivienda en Medellín desde un enfoque del hábitat* [Presentación]. https://www.medellincomovamos.org/wp-content/uploads/2025/10/20251008_Presentacioin-VIVIENDA.pdf
