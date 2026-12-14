# Reporte de Fuentes Verificadas — Ronda 2 (Cierre de Datos Pendientes)

**Proyecto:** Microeconomía II — Universidad de Antioquia  
**Fecha:** 2026-12-07  
**Archivos descargados en esta ronda (`datos_investigacion/raw/`):**
- `Vol._26_numero_3-_Vniversitas_Economica.pdf` (Fonseca Galvis & Giraldo Palomino, 38 pp.)
- `banrep_tasas_vivienda.csv` y `banrep_tasas_vivienda.xlsx` (Banco de la República — SUAMECA)
- `E154._Garrido.pdf` (Garrido-Rodríguez, 2025, *EURE*, 25 pp.)

---

## 1. Lectura directa del PDF de Fonseca Galvis & Giraldo Palomino (Medellín)

- **Título exacto:** *Spatial sorting, not displacement: short-term rentals and long-term rents in Medellín*
- **Autores:** Ángela Fonseca Galvis & Andrés Felipe Giraldo Palomino (Pontificia Universidad Javeriana)
- **URLs oficiales:**
  - Ficha IDEAS/RePEc: https://ideas.repec.org/a/col/000416/023650.html
  - PDF descarga directa (enlazado desde RePEc): https://drive.usercontent.google.com/download?id=1suProyCwWjgKCajR9d_yiFmHk_GRodW7&export=download
- **(a) Periodo exacto de los datos:**
  - Panel anual a nivel de **manzana censal (DANE)** para Medellín urbana: **2015–2025**.
  - Base **BAE4-6** (avisos en ventana verificados en campo y por teléfono, estratos 4–6): **2015–2025**.
  - Base **BPPI** (portales inmobiliarios web-scraped, estratos 1–6): **2021–2025** (en regresiones de oferta se extiende el panel 2015–2025 codificando ceros previos).
- **(b) Número de cuadras / observaciones:**
  - **Más de 15.000 manzanas censales** (*"more than 15,000 city blocks in Medellín between 2015 and 2025"*, p. 20).
  - **Precio (`Rent/m²`):**
    - `BAE4-6`: **5.306** manzanas-año en estadística descriptiva (Tabla 1); **5.019** obs. en IV base y **3.940** obs. con controles completos (Tabla 24).
    - `BPPI`: **14.572** obs. en IV base y **7.492** obs. con controles completos (Tabla 25).
  - **Oferta de arriendos (`Supply`):**
    - `BAE4-6`: **143.506** obs. en descriptivas (Tabla 2); **127.083** obs. en regresiones IV de oferta (Tablas 35, 37, 39).
    - `BPPI`: **127.083** obs. en regresiones IV de oferta (Tablas 36, 38, 40).
- **(c) Coeficientes y magnitudes principales reportadas:**
  - **Correlación cruda:** $\approx 0,12$ entre intensidad de Airbnb ($\ln(1+\text{Airbnb por 100 viviendas})$) y arriendos; desaparece al incluir efectos fijos de barrio y al instrumentar (Shift-Share / Bartik: mezcla de usos del suelo POT 2014 $\times$ choques de demanda turística: llegadas internacionales, Google Trends "Medellín Airbnb" y TRM).
  - **Efecto causal en arriendos de largo plazo (`Rent/m²`):**
    - `BPPI` (todos los estratos): **0,006** (s.e. 0,043, KP $F = 13,1$) con llegadas; **0,002** (s.e. 0,040, Hansen $p = 0,79$) en especificación sobreidentificada con distancia a Plaza Botero. Conjunto de confianza Anderson-Rubin (95%): **$[-0,14;\, 0,14]$** (incluye cero).
    - `BAE4-6` (estratos 4–6, concentrados en zonas como El Poblado y Laureles): **$-0,077^*$** (s.e. 0,042, KP $F = 11,9$) con llegadas; **$-0,065^*$** (s.e. 0,034, Hansen $p = 0,34$) sobreidentificado. Conjunto Anderson-Rubin (95%): **$[-0,24;\, 0,01]$** (incluye cero). Los autores concluyen que **no existe prima positiva causal** sobre los arriendos.
  - **Efecto causal en oferta de avisos de arriendo (`Supply`):**
    - `BAE4-6` (estratos 4–6): contracción estadísticamente significativa de **$-0,168$** en oferta relativa (Hansen $p = 0,23$) y **$-0,197^{***}$** en oferta absoluta con control de viviendas (Hansen $p = 0,76$, $\approx -20\%$; AR $[-0,34;\, -0,08]$). Los autores lo tratan como **evidencia sugestiva pero no concluyente** por cobertura restringida a estratos 4–6 y por medir avisos publicados en lugar de stock disponible.
    - `BPPI` (todos los estratos): coeficientes positivos altos ($1,318$ a $2,228$) pero **rechaza el test de sobreidentificación** (Hansen $p \le 0,024$, conjunto AR vacío), por lo que no son interpretables causalmente.
  - **Heterogeneidad por comuna (coeficientes separados para El Poblado o Laureles):** En el texto principal se mencionan El Poblado, Laureles y Envigado como líderes del crecimiento de precios en estratos 4–6 desde 2022 (p. 7), pero **no se reporta una tabla de regresión separada por comuna** (`[NO DISPONIBLE]` desagregado por comuna; la estimación está agrupada por estratos `BAE4-6` vs `BPPI`).
- **(d) Año oficial de la versión de trabajo vs. publicación:**
  - Portada y serie oficial: *Vniversitas Económica*, **Vol. 26, No. 3, septiembre de 2026** (p. 1–2); versión de trabajo fechada **"Working version – September 16, 2026"** (p. 3). *Nota de transparencia:* En la nota al pie de la p. 3 se declara que la investigación fue apoyada parcialmente mediante contrato de consultoría entre la Pontificia Universidad Javeriana y **Airbnb Latin America**, quien proveyó los datos de actividad de renta corta.

---

## 2. Tasa de Interés Hipotecaria en Colombia (Banco de la República, 2021–2024)

- **Fuente oficial:** Banco de la República — Sistema de Estadísticas Económicas (**SUAMECA**), *Tasas de interés de colocación mensuales por modalidad de crédito* (tasa efectiva anual %, E.A., en pesos COP).
- **URL oficial directa:** https://suameca.banrep.gov.co/graficador-interactivo/grafica/15116,15117,15118,15119,15120,15121,15122,15123,15124,15125,15126,15127,15128,15129,15130
- **Archivo descargado:** `datos_investigacion/raw/banrep_tasas_vivienda.csv` y `banrep_tasas_vivienda.xlsx`.

| Año | Adquisición No VIS (COP) — Prom. Anual | Adquisición No VIS (COP) — Cierre Dic | Adquisición No VIS (COP) — Máx. Mensual | Adquisición VIS (COP) — Prom. Anual | Adquisición VIS (COP) — Cierre Dic | Adquisición VIS (COP) — Máx. Mensual |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2021** | 9,08% | 9,32% | 9,43% (ene) | 10,70% | 10,83% | 11,34% (ene) |
| **2022** | 12,64% | 16,94% | 16,94% (dic) | 13,01% | 15,79% | 15,79% (dic) |
| **2023** | **17,37%** | 16,80% | **18,04%** (mar) | **15,21%** | 14,31% | **16,58%** (ene) |
| **2024** | 13,80% | 11,30% | 16,65% (ene) | 12,67% | 11,23% | 14,49% (ene) |

*Lectura económica:* Entre el promedio de 2021 (9,08%) y el pico de marzo de 2023 (18,04%), la tasa hipotecaria No VIS en pesos **prácticamente se duplicó (+8,96 puntos porcentuales)**, coincidiendo temporalmente con la caída de **-39,4%** en licencias de vivienda ELIC en Medellín en 2023 (de $824.571\text{ m}^2$ en 2022 a $499.704\text{ m}^2$ en 2023).

---

## 3. Fuente Primaria del Debate POT Medellín y Fenalco Antioquia (2024–2025)

*(Nota: Las cifras siguientes provienen de reportes de prensa económica/local que citan documentos de Planeación Municipal y declaraciones gremiales de Fenalco Antioquia; los enlaces de índice de búsqueda corresponden a los dominios indicados, sin acceso directo al comunicado PDF original de Planeación o Fenalco Antioquia en `medellin.gov.co` / `fenalcoantioquia.com` `[NO DISPONIBLE como PDF primario]`):*

1. **16.000 lotes potenciales y 179.000 viviendas turísticas potenciales (Alcaldía / Planeación de Medellín):**
   - El Departamento Administrativo de Planeación de Medellín calculó que en el **10,4% del suelo urbano** habilitado (zonas de alta mixtura y corredores estratégicos) existen cerca de **16.000 lotes potenciales** para obra nueva con capacidad de albergar hasta **179.000 unidades** de vivienda turística de forma ordenada.  
   - *Fuentes:* `elcolombiano.com`, `telemedellin.tv`, `fmanta.com.ar` (2024–2025).
2. **72% de la ciudad restringida (baja mixtura):**
   - Gremios y plataformas argumentaron que la regulación del POT equiparaba la vivienda turística con hoteles y la restringía en el **72% de la ciudad** correspondiente a **zonas de baja mixtura** (uso predominantemente residencial), quedando el **24,5%** condicionado en mixtura media y solo el **3,4%** plenamente autorizado en alta mixtura.  
   - *Fuente:* `elcolombiano.com` (2024–2025).
3. **4.500 familias anfitrionas y \$435.000 millones anuales (Fenalco Antioquia):**
   - Fenalco Antioquia (dirección de María José Bernal) advirtió que restringir las rentas cortas en zonas de baja mixtura pondría en riesgo los ingresos de más de **4.500 familias** (propietarios, anfitriones, aseo y mantenimiento) y un flujo estimado superior a **$435.000 millones de pesos anuales** en ingresos para anfitriones en Medellín.  
   - *Fuentes:* `opinacolombia.co`, `medellinhoy.co`, `qhubomedellin.com`, `ademinas.org` (2024–2025).

---

## 4. PDF Abierto de Garrido-Rodríguez (2025) sobre CDMX y Datos Abiertos Locales

### 4.1 Garrido-Rodríguez (2025) — *EURE* Vol. 51, Núm. 154
- **URL oficial y descarga directa abierta (CC BY 4.0):**
  - DOI: https://doi.org/10.7764/EURE.51.154.02
  - Artículo: https://www.eure.cl/index.php/eure/article/view/EURE.51.154.02
  - PDF directo: https://www.eure.cl/index.php/eure/article/download/EURE.51.154.02/3755/35880
- **Cifras exactas de concentración por AGEB (Cuauhtémoc — Roma/Condesa y centro-poniente, 2019–2023):**
  - En la alcaldía **Cuauhtémoc**, **20 AGEB** tienen entre **11% y 20%** de su parque habitacional inserto en Airbnb (p. 16).
  - Entre los límites de **Cuauhtémoc y Miguel Hidalgo**, un clúster de **5 AGEB** concentra entre **21% y 30%** de su parque habitacional en la plataforma (p. 16).
  - Además, se registran **2 AGEB** con **31%–40%**, **3 AGEB** con **41%–50%** y una nueva categoría en el centro con **51%–60%** (p. 17), llegando en casos extremos de territorios específicos a superar el **60%** del parque habitacional en la plataforma (p. 19).
- **Variación econométrica de rentas en este artículo:** `[NO DISPONIBLE]` en Garrido-Rodríguez (2025); la autora señala explícitamente en las conclusiones (p. 19): *"Sobre este punto queda pendiente un análisis de la relación que este comportamiento tendrá con los precios de la vivienda"*.

### 4.2 Disponibilidad de datasets abiertos para Medellín
- **Inside Airbnb (`https://insideairbnb.com/get-the-data/`):** **No existe dataset descargable para Medellín** (`[NO DISPONIBLE]`). En Colombia únicamente está disponible **Bogotá** (*Bogotá, Distrito Capital, Colombia*).
- **MEData (`https://medata.gov.co` → `https://medata.app.medellin.gov.co/`):** **No existen datasets abiertos de RNT ni de viviendas turísticas por comuna** (`[NO DISPONIBLE]`). La categoría *Comercio Industria y Turismo* (29 datasets) incluye ocupación y tarifa promedio hotelera por zona, pero no RNT ni rentas cortas.
- **Alternativa oficial verificada en Colombia (`datos.gov.co`):** El conjunto nacional abierto del MinCIT, **Registro Nacional de Turismo - RNT** (ID: `thwd-ivmp`, https://www.datos.gov.co), sí permite filtrar prestadores activos de *viviendas turísticas* por departamento (Antioquia) y municipio (Medellín).
