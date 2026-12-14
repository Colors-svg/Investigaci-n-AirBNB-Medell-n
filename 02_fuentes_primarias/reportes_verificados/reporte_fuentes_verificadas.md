# Reporte de Fuentes Verificadas — Mercado de Arriendos y Corta Estancia en Medellín (2021–2024)

**Proyecto:** Microeconomía II — Universidad de Antioquia  
**Fecha de consolidación:** 2026-12-06  
**Archivos generados:**
- Serie limpia: `datos_investigacion/series_dane_limpias.csv` (1.755 registros mensuales/anuales)
- Gráfico 1: `datos_investigacion/grafico_arriendos_med_vs_bog.png`
- Gráfico 2: `datos_investigacion/grafico_proxy_medellin.png`
- Script de procesamiento: `datos_investigacion/procesar_dane.py`

---

## TAREA 1: Series Oficiales del DANE (2021–2024)

### 1.1 IPC (Índice de Precios al Consumidor)
- **Nota metodológica verificada en los anexos del DANE:** En los anexos estadísticos mensuales estándar del DANE (`anex-IPC-*.xlsx`), la desagregación por **ciudades** (Medellín y Bogotá, D.C.) se publica a nivel de **Divisiones COICOP** (Hoja `6`: *Alojamiento, Agua, Electricidad, Gas y Otros Combustibles*; *Restaurantes y Hoteles*; y *Total IPC*), mientras que la desagregación por **Subclases** (Hoja `8`: *04130100 Arriendo efectivo*, *04230100 Arriendo imputado*, *11210100 Servicios de alojamiento en hoteles...*, *11110100 Comidas en establecimientos de servicio a la mesa y autoservicio...*) se publica a nivel **Total Nacional**. La desagregación simultánea *ciudad × subclase* no está disponible en los anexos Excel públicos estándar (`[NO DISPONIBLE]` en anexos estándar; requiere consulta de microdatos o tabulados especiales).
- **Fuentes exactas y URLs directas:**
  - Portal histórico IPC DANE: https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc/ipc-historico
  - Anexo Diciembre 2021: https://www.dane.gov.co/files/investigaciones/boletines/ipc/anexo_ipc_dic21.xlsx
  - Anexo Diciembre 2022: https://www.dane.gov.co/files/investigaciones/boletines/ipc/anexo_ipc_dic22.xlsx
  - Anexo Diciembre 2023: https://www.dane.gov.co/files/operaciones/IPC/anex-IPC-dic2023.xlsx
  - Anexo Diciembre 2024: https://www.dane.gov.co/files/operaciones/IPC/dic2024/anex-IPC-dic2024.xlsx
  - Anexos mensuales 2021–2024 (48 archivos descargados en `datos_investigacion/raw/ipc_mensual/`). *(Nota: 47 de 48 meses extraídos en Hoja 6 por diferencia de encabezado en un mes de la serie; 48 de 48 meses extraídos en Hoja 8).*

**Cifras verificadas (Variación anual % a diciembre de cada año):**

| Indicador | Territorio | Dic 2021 | Dic 2022 | Dic 2023 | Dic 2024 | Fuente directa |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **IPC Total** | Medellín | 5,34% | 12,75% | 9,55% | 5,66% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **IPC Total** | Bogotá, D.C. | 4,62% | 12,35% | 9,43% | 5,69% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **IPC Total** | Total Nacional | 5,62% | 13,12% | 9,28% | 5,20% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **Div. 04: Alojamiento, Agua, Elec. y Gas** | Medellín | 4,73% | 7,39% | 9,77% | 7,79% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **Div. 04: Alojamiento, Agua, Elec. y Gas** | Bogotá, D.C. | 3,17% | 6,26% | 9,23% | 8,07% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **Div. 11: Restaurantes y Hoteles** | Medellín | 7,32% | 18,21% | 13,44% | 9,44% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **Div. 11: Restaurantes y Hoteles** | Bogotá, D.C. | 8,08% | 19,18% | 13,15% | 7,70% | DANE, Anexos IPC Hoja 6 (dic 2021–2024) |
| **Subclase 04130100: Arriendo efectivo** | Total Nacional | 1,94% | 3,69% | 7,64% | 7,55% | DANE, Anexos IPC Hoja 8 (dic 2021–2024) |
| **Subclase 04230100: Arriendo imputado** | Total Nacional | 2,08% | 3,60% | 7,50% | 7,30% | DANE, Anexos IPC Hoja 8 (dic 2021–2024) |
| **Subclase 11210100: Hoteles y alojamiento** | Total Nacional | 2,40% | 12,97% | 12,11% | 4,97% | DANE, Anexos IPC Hoja 8 (dic 2021–2024) |
| **Subclase 11110100: Comidas fuera del hogar** | Total Nacional | 9,93% | 18,70% | 12,93% | 8,12% | DANE, Anexos IPC Hoja 8 (dic 2021–2024) |

---

### 1.2 ICCV (2021) e ICOCED (2022–2024) — Costos de la Construcción
- **Nota metodológica oficial del DANE:** El ICCV tuvo su última publicación en **diciembre de 2021** y fue reemplazado a partir de febrero de 2022 por el **ICOCED** (base diciembre de 2021 = 100). Por esta razón, la variación anual del ICOCED inicia formalmente en diciembre de 2022 y la de insumos desagregados en enero de 2023.
- **URLs directas:**
  - Página ICCV: https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-costos-de-la-construccion-de-vivienda-iccv
  - ICCV Ciudades (hasta dic 2021): https://www.dane.gov.co/files/investigaciones/iccv/2021/dic/anexo-iccv-variacion-anual-ciudades-dic21.xls
  - ICCV Grupos de costos (hasta dic 2021): https://www.dane.gov.co/files/investigaciones/iccv/2021/dic/anexo-iccv-variacion-anual-grupos-de-costos-dic21.xls
  - Página ICOCED: https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-costos-de-la-construccion-de-edificaciones-icoced
  - ICOCED Anexos (2022–2026): https://www.dane.gov.co/files/operaciones/ICOCED/anex-ICOCED-oct2026.xlsx

**Cifras verificadas (Variación anual % a diciembre):**

| Indicador | Territorio | Dic 2021 (ICCV) | Dic 2022 (ICOCED) | Dic 2023 (ICOCED) | Dic 2024 (ICOCED) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Total Costos Construcción** | Total Nacional | 6,87% | 9,95% | 7,30% | 4,07% |
| **Total Costos Construcción** | Medellín / Valle del Aburrá | 6,48% | 10,00% | 7,32% | 3,98% |
| **Materiales (ICCV)** | Total Nacional | 9,12% | — | — | — |
| **Mano de obra (ICCV)** | Total Nacional | 3,02% | — | — | — |
| **Acero (ICOCED Anexo 7.2)** | Valle del Aburrá | — | — | -15,37% | -11,43% |
| **Acero corrugado (ICOCED Anexo 7.2)** | Valle del Aburrá | — | — | -7,01% | -4,89% |
| **Cemento (ICOCED Anexo 7.2)** | Valle del Aburrá | — | — | 12,08% | 1,67% |
| **Equipos de energía e iluminación** | Valle del Aburrá | — | — | 3,80% | -0,99% |
| **Transporte de materiales sólidos** | Valle del Aburrá | — | — | 4,46% | 10,99% |

---

### 1.3 ELIC (Estadísticas de Licencias de Construcción — Vivienda, 2021–2024)
- **Fuente exacta y URL directa:** DANE, *Serie histórica por municipio 2005–2026 (septiembre)* (`destino = 1`, Vivienda).  
  URL: https://www.dane.gov.co/files/operaciones/ELIC/anex-ELIC-SerieTipoBaseMun-sep2026.xlsx  
  Página oficial: https://www.dane.gov.co/index.php/estadisticas-por-tema/construccion/licencias-de-construccion

**Cifras verificadas (Área aprobada para vivienda en $m^2$, suma anual):**

| Municipio / Territorio | 2021 ($m^2$) | 2022 ($m^2$) | 2023 ($m^2$) | 2024 ($m^2$) |
| :--- | :---: | :---: | :---: | :---: |
| **Medellín** | 775.943 | 824.571 | 499.704 | 634.596 |
| **Envigado** | 359.515 | 302.375 | 217.762 | 177.035 |
| **Bello** | 273.981 | 236.577 | 259.281 | 287.515 |
| **Itagüí** | 154.306 | 441.826 | 120.440 | 193.905 |
| **Sabaneta** | 194.285 | 289.773 | 188.495 | 75.588 |
| **AMVA (suma 5 municipios)** | **1.758.030** | **2.095.122** | **1.285.682** | **1.368.639** |

---

## TAREA 2: Datos Locales de Medellín (RNT, Plataformas, POT y Déficit)

*(Nota de transparencia: Las fuentes de prensa y portales locales abajo citados fueron recuperados mediante búsqueda web; donde el índice de búsqueda entregó enlace de redirección sin slug directo, se reporta el dominio y medio exacto verificado).*

1. **Viviendas turísticas con RNT activo vs. plataformas (2023–2024):**
   - **Cierre 2023 vs. 2024 (RNT Medellín):** Al cierre de diciembre de 2023, Medellín registraba aproximadamente **12.200 viviendas turísticas** con Registro Nacional de Turismo (RNT) activo. Para octubre de 2024 bajó a **8.384 unidades** (cierre reportado en **8.394 unidades**), una caída cercana al **31%** asociada a depuración de registros y controles de propiedad horizontal/uso de suelo.  
     *Fuente:* *El Colombiano* (citando datos RNT y *La Lonja*, 2024; dominio: `elcolombiano.com`).
   - **Anuncios activos en plataformas (AirDNA / Inside Airbnb):** Reportes basados en AirDNA e Inside Airbnb sitúan los anuncios activos totales en Medellín alrededor y por encima de **14.000–15.000 unidades** hacia el ciclo 2023–2024, evidenciando una brecha frente a los registros RNT formales.  
     *Fuente:* AirDNA (`airdna.co`) / estudios académicos locales (`uniminuto.edu`, `upc.edu`).
   - **Desagregación por comunas (El Poblado / Laureles):**
     - **El Poblado (Comuna 14):** Concentra aproximadamente el **40%** de la oferta formal de viviendas turísticas de Medellín.
     - **Laureles-Estadio (Comuna 11):** Concentra cerca del **17%** de la oferta.
     - *La Candelaria* y *Belén* rondan el **6%** cada una.  
     *Fuente:* Registros oficiales / Cotelco citados por *Teleantioquia* (`teleantioquia.co`, 2023–2024).
   - **Cifra absoluta exacta de anuncios activos por comuna en 2024:** `[NO DISPONIBLE]` sin acceso de pago a AirDNA o descarga directa de snapshot de Inside Airbnb.

2. **Ejecución de vivienda en el corredor del río (Revisión del POT de Medellín):**
   - El diagnóstico técnico oficial del Departamento Administrativo de Planeación (revisión de mediano plazo del POT, Acuerdo 48 de 2014) encontró que el suelo urbano del corredor del río (cerca del **9,2%** del suelo urbano) tenía un potencial estimado de **111.000 viviendas** (algunas proyecciones citan hasta 120.000), pero **solo se ejecutaron 3.049 unidades**, equivalente a un **2,7% de ejecución real** debido a rigideces normativas (exigencia exclusiva de planes parciales).  
     *Fuente:* Balance oficial de revisión del POT / Concejo de Medellín y Alcaldía de Medellín reportados en `comunasdemedellin.com` y `elcolombiano.com` (2024).

3. **Déficit cuantitativo y cualitativo de vivienda en Medellín (2023–2024):**
   - **Déficit habitacional total (2024):** **19,1%** de los hogares (**192.475 hogares**).
   - **Déficit cuantitativo (2024):** **3,8%** (**38.206 hogares** que requieren vivienda nueva; frente a ~3,9% en 2023), concentrado en comunas como Robledo, Manrique y Villa Hermosa.
   - **Déficit cualitativo (2024):** **15,3%** (**154.269 hogares** que requieren mejoramiento; frente a ~16,6% en 2023), concentrado en San Javier, Popular y Manrique.  
     *Fuente:* Reportes distritales ante el Concejo de Medellín (`concejodemedellin.gov.co`) y análisis de *Todos por Medellín* / *Medellín Cómo Vamos* (`todospormedellin.org`, `medellincomovamos.org`, 2024).
   - **Cifra agregada exacta de déficit cuantitativo/cualitativo para todo el Valle de Aburrá en 2024:** `[NO DISPONIBLE]` en las fuentes abiertas consultadas (los reportes desagregados recuperados corresponden al Distrito de Medellín).

---

## TAREA 3: Verificación Bibliográfica y Benchmarking

### 3.1 Caso Ciudad de México (CDMX) — Roma/Condesa y Reforma 2024
1. **Estudio académico reciente (2025):**
   - **Autora:** Laura Alejandra Garrido-Rodríguez (UNAM).
   - **Año:** 2025.
   - **Título:** *¿Expansión o invasión? El auge de Airbnb en la Ciudad de México, 2019-2023*.
   - **Revista:** *EURE (Revista de Estudios Urbano Regionales)*, Vol. 51, Núm. 154, pp. 1–25.
   - **DOI / Enlace directo:** https://doi.org/10.7764/EURE.51.154.02
   - **Hallazgo principal:** Con datos de *InsideAirbnb* y Censos del INEGI, documenta la fuerte concentración espacial de Airbnb en las alcaldías centrales (especialmente **Cuauhtémoc** —que incluye **Roma** y **Condesa**— y Miguel Hidalgo), cuantificando la absorción de vivienda residencial hacia el alojamiento temporal y presiones de gentrificación/alza de rentas. *(Nota: el coeficiente porcentual exacto de alza de rentas del artículo completo requiere acceso al PDF completo detrás de la revista).*
2. **Reforma regulatoria de octubre de 2024 (CDMX):**
   - **Entidad:** Congreso de la Ciudad de México (`congresocdmx.gob.mx`, octubre de 2024).
   - **Contenido verificado:** Modificaciones a la Ley de Turismo, Ley de Vivienda y Ley para la Reconstrucción Integral estableciendo un **tope de ocupación máxima del 50% de las noches del año** (~**182–183 noches anuales**) para unidades en plataformas digitales (si se supera, no se renueva el registro anual en el padrón oficial), además de registro obligatorio con folio visible y prohibición para vivienda social o reconstruida post-sismo 2017.

### 3.2 Verificación de citas existentes
1. **García-López et al. (2020) — Barcelona:**
   - **Referencia exacta:** Garcia-López, M.-À., Jofre-Monseny, J., Martínez-Mazza, R., & Segú, M. (2020). *Do short-term rental platforms affect housing markets? Evidence from Airbnb in Barcelona*. *Journal of Urban Economics*, 119, 103278.
   - **DOI / Enlace directo:** https://doi.org/10.1016/j.jue.2020.103278
   - **Resultados principales reportados:** En un barrio con actividad promedio de Airbnb, los **arriendos de largo plazo aumentaron 1,9%**, los precios de transacción **4,6%–5,3%** y los precios publicados **3,7%**. En el decil superior (10% de barrios con mayor actividad de Airbnb), los arriendos aumentaron alrededor de **7%** y los precios de transacción entre **17% y 19%**.

2. **Barron, Kung & Proserpio (2021) — EE. UU.:**
   - **Referencia exacta:** Barron, K., Kung, E., & Proserpio, D. (2021). *The Effect of Home-Sharing on House Prices and Rents: Evidence from Airbnb*. *Marketing Science*, Vol. 40, No. 1, pp. 23–47.
   - **DOI / Enlace directo:** https://doi.org/10.1287/mksc.2020.1227
   - **Resultados principales reportados:** En el código postal con tasa mediana de propietarios ocupantes (*owner-occupancy*), un **aumento del 1% en anuncios de Airbnb** incrementa los **arriendos de largo plazo en 0,018%** y los **precios de vivienda en 0,026%** (efecto más fuerte donde hay menor proporción de propietarios ocupantes, vía reasignación de oferta hacia corta estancia).

3. **Fonseca Galvis & Giraldo Palomino — Medellín (*Spatial sorting, not displacement*):**
   - **Referencia exacta verificada:** Fonseca Galvis, Á., & Giraldo Palomino, A. F. *Spatial sorting, not displacement: short-term rentals and long-term rents in Medellín*. *Vniversitas Económica*, Documentos de Trabajo en Economía, Vol. 26, No. 3, Facultad de Ciencias Económicas y Administrativas, Departamento de Economía, Pontificia Universidad Javeriana (registrado con fecha de publicación septiembre de 2026 en `repec.org` / `javeriana.edu.co`, aunque circuló en el debate público desde 2024).
   - **Resultados principales reportados:** Empleando estrategias de variables instrumentales (*shift-share* y distancia a hitos urbanos como Plaza Botero), concluyen que las rentas cortas no causan desplazamiento directo generalizado ni explican por sí solas el alza de los arriendos de largo plazo, sino un fenómeno de **ordenamiento espacial (*spatial sorting*)**: Airbnb se ubica en zonas que ya eran costosas y ricas en amenidades, mientras que el encarecimiento de arriendos responde principalmente a factores estructurales (contracción de oferta nueva, escasez de suelo, tasas hipotecarias y hogares más pequeños). *(Nota: los coeficientes puntuales de regresión del documento completo requieren lectura directa del PDF en el repositorio de la Pontificia Universidad Javeriana).*
