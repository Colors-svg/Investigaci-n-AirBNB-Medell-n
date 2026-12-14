# Reporte de Series de Tarifa Diaria (ADR), Ocupación, Anuncios por Comuna y Hotelería Tradicional en Medellín (2021–2024)

**Proyecto:** Investigación Microeconomía II — Universidad de Antioquia  
**Objetivo:** Recopilar, verificar y estructurar datos públicos sobre alquileres de corta estancia (Airbnb / vivienda turística) y hotelería tradicional en Medellín (2021–2024), especificando moneda, unidad, cobertura espacial, frecuencia y brechas de información.  
**Regla de verificación:** Solo se reportan cifras, citas y URLs directamente verificadas. Las ventanas 2025–2026 de plataformas analíticas se incluyen únicamente cuando no existe serie pública 2021–2024, diferenciándolas explícitamente del periodo base.

---

## 1. Tabla resumen de disponibilidad

| Variable | Cobertura espacial | Frecuencia y años | Dato hallado | Fuente y fecha | URL exacta |
|---|---|---|---|---|---|
| **ADR (Tarifa Promedio Diaria)** | El Poblado / zonas premium de Medellín | Cortes agregados 2020–2023 y ajuste 2024–2025 | USD 40 → USD 105 / noche (2020–2023); caída de 18 %–25 % en 2024–2025 desde el pico (promedio) | InvertirCasa citando *AirDNA Market Reports 2020–2025* (2026) | https://invertircasa.com/co/articulos/medellin-airbnb-regulacion-2026/ |
| **ADR (Tarifa Promedio Diaria)** | Antioquia (incluye Medellín) | Corte octubre 2025 (publicado dic. 2025) | $276.700 COP / noche (promedio ponderado) | Camacol, *Informe Económico No. 124* citando AirDNA (19 dic. 2025) | https://camacol.co/sites/default/files/descargables/InformeEcon%C3%B3mico_124.pdf |
| **ADR (Tarifa Promedio Diaria)** | Medellín total y por barrios (propiedades administradas) | Promedio anual 2025 (act. feb. 2026) | Medellín: $210.000 COP; El Poblado: $320.000; Ciudad del Río: $260.000; Laureles: $240.000; Envigado: $210.000 | Renteo, *Reporte Rentas Cortas* (Q1 2026) | https://www.renteo.com.co/reporte-mercado |
| **ADR (Tarifa Promedio Diaria)** | Medellín total y El Poblado | TTM sep. 2025–ago. 2026 (+ variación 3Y vs. ~2022–2023) | Medellín: COP 174.376 (US$55) (+27,3 % 3Y); El Poblado: COP 291.684 (US$92) (+46,8 % 3Y) (promedio) | Airbtics (act. 16 oct. 2026) | https://airbtics.com/annual-airbnb-revenue-in-medellin-columbia/ y https://airbtics.com/annual-airbnb-revenue-in-el-poblado-columbia/ |
| **ADR (Tarifa Promedio Diaria)** | Medellín total | Mensual oct. 2025–sep. 2026 y TTM nov. 2025–oct. 2026 | TTM: COP 362.088 (US$99); rango mensual COP 344.677 (feb. 2026) a COP 380.595 (ago. 2026) (promedio, TRM COP 3.664/USD) | AirROI (act. 31 oct. 2026) | https://www.airroi.com/airbnb-data/colombia/antioquia/medell%C3%ADn |
| **Ocupación Airbnb (%)** | Medellín total y El Poblado | Corte reciente (jul. 2026) y ajuste 2024–2025 | Medellín ~63 %, El Poblado ~67 % (jul. 2026); caída de 8–12 p.p. en 2024–2025 vs. pico 2022–2023 | *El Colombiano* (22 jul. 2026) e InvertirCasa citando AirDNA | https://www.elcolombiano.com/negocios/airbnb-medellin-lidera-antioquia-con-435-mil-millones-2025-HC39082885 |
| **Ocupación e ingreso por anuncio** | Antioquia, Medellín y Envigado | Corte oct. 2025 (anualizado x12) | Antioquia: 57 % ocup., $50,5M COP/año; Medellín: $54,9M COP/año; Envigado: $41,0M COP/año | Camacol, *Informe Económico No. 124* citando AirDNA (19 dic. 2025) | https://camacol.co/sites/default/files/descargables/InformeEcon%C3%B3mico_124.pdf |
| **Ingresos agregados de anfitriones** | Antioquia y Medellín | Anual 2024 y 2025 | Antioquia 2024: >$500.000M COP; Medellín 2025: >$435.000M COP (~+15 % vs. 2024, ≈$378.000M COP en 2024) | *Valora Analitik* (1 oct. 2025) y *El Colombiano* (22 jul. 2026) citando Airbnb | https://www.valoraanalitik.com/airbnb-ingresos-de-los-anfitriones-2024/ |
| **Viviendas turísticas (RNT) y anuncios** | Medellín (y mención a comunas) | Cortes puntuales 2019, 2023, 2024, 2026 (sin serie anual por comuna) | RNT vivienda turística: 521 (2019) → 8.322–8.761 (2026; estabilización desde 2024). Alojamientos en plataformas: >14.000 en Medellín y ~6.000 en El Poblado (abr. 2024) | Alcaldía de Medellín (2025, 2026), *La Silla Vacía* (7 abr. 2024), `datos.gov.co` (`thwd-ivmp`) | https://www.medellin.gov.co/es/sala-de-prensa/noticias/vivienda-turistica-y-pot-donde-si-donde-no-y-con-que-reglas/ |
| **Ocupación hotelera tradicional** | Medellín | Anual 2022, mensual may. 2024 (y ref. may. 2023), etapas 2021–2025 | 2S 2021: >60 %; 2022 anual: 77 % (pico 2022–2023: 83,3 %); may. 2024: 61 % (-9 p.p. vs. may. 2023); 2024–abr. 2025: 63 %–71 % | Cotelco Antioquia vía *El Colombiano* (26 ene. 2023) y *Telemedellín* (14 jun. 2024); Alcaldía de Medellín (31 jul. 2025) | https://www.elcolombiano.com/antioquia/medellin-rompio-record-en-ocupacion-hotelera-GK20195298 |
| **Ocupación hotelera tradicional (serie mensual completa)** | Antioquia y Total Nacional (no desagrega Medellín) | **Mensual 2021–2024 (48 meses)** | Antioquia promedio anual: **42,72 %** (2021), **58,88 %** (2022), **54,91 %** (2023), **51,76 %** (2024) | DANE — Encuesta Mensual de Alojamiento (EMA), anexo `anex-EMA-sep2026.xlsx` (2026) | https://www.dane.gov.co/files/operaciones/EMA/anex-EMA-sep2026.xlsx |

---

## 2. Tablas numéricas extraídas

### 2.1 Tarifa Promedio Diaria (ADR) de Airbnb / vivienda turística en Medellín

> **Nota metodológica:** No existe una serie pública mensual o anual continua 2021–2024 de ADR para Medellín por comuna. Las cifras abiertas provienen de reportes que citan a AirDNA (2020–2025), agregadores de mercado con ventanas 2025–2026 (con variación a 3 años frente a ~2022–2023) y operadores profesionales.

| Fuente | Cobertura espacial | Periodo | ADR reportado | Moneda / Estadístico | Observaciones / cita textual |
|---|---|---|---|---|---|
| **InvertirCasa** (citando *AirDNA Market Reports 2020–2025*) | El Poblado / zonas premium de Medellín | 2020–2023 y 2024–2025 | **USD 40 → USD 105 / noche** (2020–2023); **-18 % a -25 %** en 2024–2025 | USD / Promedio | *"ADR promedio pasó de USD 40 a USD 105 en zonas premium"* (2020–2023); *"en El Poblado los precios efectivos cayeron 18-25% desde el pico"* (2024–2025). |
| **Camacol — Informe Económico No. 124** (citando AirDNA) | Antioquia (incluye Medellín) | Oct. 2025 (base oferta abr. 2025) | **$276.700 COP / noche** | COP / Promedio ponderado | Promedio ponderado entre mercados activos de Antioquia en octubre de 2025. |
| **Renteo — Reporte Rentas Cortas** | Medellín y barrios clave (administración profesional) | Año 2025 (act. feb. 2026) | Medellín: **$210.000 COP**<br>El Poblado: **$320.000 COP**<br>Ciudad del Río: **$260.000 COP**<br>Laureles: **$240.000 COP**<br>Envigado: **$210.000 COP** | COP / Promedio anual | Refleja inventario bajo gestión profesional, superior al promedio general de mercado en varias zonas. |
| **Airbtics** | Medellín total | Sep. 2025 – Ago. 2026 | **COP 174.376 (US$55) / noche** | COP y USD / Promedio | Variación: **+21,7 % (1 año)** y **+27,3 % (3 años, vs. ~2022–2023)**. Muestra adicional en la misma vista: Santa Cruz COP 63.409 (4 anuncios), Manrique COP 107.796 (8 anuncios). |
| **Airbtics** | El Poblado | Sep. 2025 – Ago. 2026 | **COP 291.684 (US$92) / noche** | COP y USD / Promedio | Variación: **+16,7 % (1 año)** y **+46,8 % (3 años, vs. ~2022–2023)**. |
| **AirDNA** (vista pública gratuita) | Medellín total | TTM a nov. 2026 (act. 8 dic. 2026) | **US$72 / noche** (RevPAR US$45) | USD / Promedio | Único corte gratuito visible en el panel público. |
| **AirROI** | Medellín total | Nov. 2025 – Oct. 2026 | **COP 362.088 (US$99) / noche** | COP y USD / Promedio | Rango mensual oct. 2025–sep. 2026: COP 344.677 (feb. 2026) a COP 380.595 (ago. 2026). Por tamaño: Estudio US$50; 1 hab. US$66; 2 hab. US$95; 3 hab. US$125; 4 hab. US$238; 5+ hab. US$589. |

---

### 2.2 Ocupación (%) e ingresos por anuncio de Airbnb / vivienda turística

| Fuente | Cobertura espacial | Periodo | Ocupación (%) | Ingreso por anuncio / agregado | Observaciones |
|---|---|---|---|---|---|
| **Valora Analitik** (citando Airbnb) | Antioquia (agregado) | Año 2024 | N/D | **>$500.000 millones COP** totales en Antioquia (>30 % de $1,6 billones en Colombia); ingreso mensual típico estimado en **$9.000.000 COP** | Nota publicada el 1 de octubre de 2025. |
| **El Colombiano** (citando Airbnb y AirDNA) | Medellín y El Poblado | Año 2025 (con var. vs. 2024) y corte jul. 2026 | Medellín **~63 %**; El Poblado **~67 %** (jul. 2026) | Medellín 2025: **>$435.000 millones COP** totales (~+15 % frente a 2024, lo que implica **~$378.000 millones COP en 2024**) | 79 % de los $552.000 millones COP facturados en Antioquia en 2025 se concentraron en Medellín. |
| **Camacol — Informe Económico No. 124** (citando AirDNA) | Antioquia, Medellín y Envigado | Oct. 2025 (anualizado x12) | Antioquia: **57 %** | Antioquia: **$50,5 millones COP/año**<br>Medellín: **$54,9 millones COP/año**<br>Envigado: **$41,0 millones COP/año** | Gráficas 6, 8 y 9 del informe; ingreso anual = 12 × ingreso mensual de octubre de 2025. |
| **InvertirCasa** (citando AirDNA) | Medellín por zonas | Ajuste 2024–2025 vs. 2022–2023 | Caída de **8–12 p.p.** en 2024–2025 vs. pico 2022–2023. Ref. operativa: Laureles-Estadio 70 %, El Poblado res. 68 %, Envigado-Sabaneta 66 %, El Poblado zona rosa 62 %, Centro-Prado 55 % | N/D | Diferencia entre saturación de zona rosa y resiliencia de sectores residenciales. |
| **Renteo** (gestión profesional) | Medellín y barrios | Año 2025 (act. feb. 2026) | Medellín **72 %**; El Poblado **75 %**; Laureles **72 %**; Envigado **68 %**; Ciudad del Río **65 %** | Medellín: **$5.200.000 COP/mes** (+27 % YoY) | Solo propiedades administradas profesionalmente. |
| **Airbtics** | Medellín y El Poblado | Sep. 2025 – Ago. 2026 | Medellín: **54 % mediana** (-12,9 % 1Y; **-15,6 % 3Y**)<br>El Poblado: **60 % mediana** (-9,1 % 1Y; **-13,0 % 3Y**) | Medellín: **COP 35M (US$11K)/año** (+7,2 % 3Y)<br>El Poblado: **COP 65M (US$21K)/año** (+26,8 % 3Y) | Las variaciones a 3 años implican medianas cercanas a ~64 % en Medellín y ~69 % en El Poblado hacia 2022–2023. |
| **AirDNA** (público) | Medellín total | TTM a nov. 2026 | **62 %** | **$15.500 USD/año** (promedio) | Panel gratuito de AirDNA. |
| **AirROI** | Medellín total | Nov. 2025 – Oct. 2026 | **41,0 % promedio** (mensual entre 39,8 % may. 2026 y 51,2 % dic. 2025) | Promedio anual: **COP 41,2M (US$11.244)** (-5,3 % YoY); mediana mensual: **COP 3,04M (US$829)** | Incluye anuncios con baja disponibilidad en el denominador. |

---

### 2.3 Evolución de viviendas turísticas registradas (RNT) y anuncios activos en Medellín

No existe una serie histórica pública anual 2021–2024 desagregada por comuna en `datos.gov.co`, MEData ni SITUR. Los cortes verificados muestran la trayectoria agregada y su concentración territorial:

| Año / Corte | Indicador | Magnitud verificada | Cobertura / Comunas mencionadas | Fuente y fecha |
|---|---|---|---|---|
| **2014 vs. 2024** | Prestadores turísticos RNT totales en Medellín (todas las categorías) | **1.210 (2014) → casi 12.000 (2024)**; **>70 % son viviendas turísticas** (~8.400+ en 2024) | Medellín total | Alcaldía de Medellín (31 jul. 2025) |
| **2019 vs. 2026** | Viviendas turísticas activas en RNT | **521 (2019) → 8.322 (2026)** (*"desde 2024 el registro se estabiliza"*) | Concentración en **El Poblado, Laureles-Estadio y La Candelaria** (DAP); operativos también en **San Cristóbal** | Alcaldía de Medellín (3 nov. 2026) e *Infobae* (27 sep. 2026) |
| **2020–2023** | Expansión comparada de habitaciones (vivienda turística vs. hoteles) | Vivienda turística: **+7.000 habitaciones**; Hotelería: **+1.000 habitaciones** | Medellín | Cotelco Antioquia vía *Telemedellín* (14 jun. 2024) |
| **Abril 2024** | Alojamientos reportados en plataformas digitales | **>14.000 alojamientos** en Medellín; **~6.000 en El Poblado** (~43 % del total) | Medellín y El Poblado | *La Silla Vacía* citando reportes de Alcaldía (7 abr. 2024) |
| **Sep. 2026 (debate POT)** | Viviendas turísticas activas en plataforma institucional vs. uso del suelo | **8.643 viviendas turísticas** registradas y activas (**>2.900** en zonas de baja mixtura) | Medellín (zonas de baja mixtura vs. alta mixtura) | Concejo de Medellín (25 sep. 2026) |
| **Oct. 2026 (corte vigente)** | RNT oficial (`datos.gov.co`, `thwd-ivmp`, `cod_mun=5001`) | **8.761 viviendas turísticas activas** (6.492 aptos., 1.272 otros tipos, 756 casas, 238 fincas, 3 otros) vs. 637 hoteles, 126 apartahoteles, 112 hostales, 18 albergues | Medellín total (el dataset no incluye columna de comuna/barrio) | MinCIT / Confecámaras — Datos Abiertos (`thwd-ivmp`, oct. 2026) |
| **2025–2026 (plataformas)** | Anuncios activos en plataformas | AirDNA (nov. 2026): **15.168** anuncios; AirROI (oct. 2026): **14.181** (+18 % YoY; 94 % con RNT visible); Airbtics muestra: **1.991** en Medellín (**+116,3 % en 3 años**) y **380** en El Poblado (**+98,4 % en 3 años**) | Medellín y El Poblado | AirDNA, AirROI, Airbtics (2026) |

---

### 2.4 Ocupación hotelera tradicional: Medellín (Cotelco/Alcaldía) y Antioquia (DANE — EMA, 2021–2024)

#### A. Cortes verificados para Medellín (Cotelco Antioquia y Alcaldía de Medellín)
- **2S 2021:** superó el **60 %** tras la caída pandémica de abr.–may. 2020 (3,7 %) (Alcaldía de Medellín, 31 jul. 2025).
- **2022 (anual):** **77 %** de ocupación promedio en Medellín (récord histórico hasta ese cierre; 53,1 % huéspedes extranjeros y 46,9 % nacionales; camas instaladas pasaron de 31.000 en 2019 a 45.000 en 2022) (Cotelco Antioquia vía *El Colombiano*, 26 ene. 2023).
- **Pico 2022–2023:** alcanzó un máximo de **83,3 %** (Alcaldía de Medellín, 31 jul. 2025).
- **Mayo 2023 vs. Mayo 2024:** mayo de 2024 cerró en **61 % en Medellín** y **57 % en Antioquia**, *"nueve puntos menos que lo registrado en el mismo mes de 2023"* (implicando ~70 % en Medellín y ~66 % en Antioquia en mayo de 2023) (Cotelco Antioquia vía *Telemedellín*, 14 jun. 2024).
- **2024 – abr. 2025:** fluctuó entre **63 % y 71 %** (Alcaldía de Medellín, 31 jul. 2025).

#### B. Serie mensual completa 2021–2024 — DANE Encuesta Mensual de Alojamiento (EMA)
*(Fuente: `anex-EMA-sep2026.xlsx`, hoja `4.2 Porc Mens Ocupación.reg`. Cubre establecimientos formales de alojamiento; el DANE desagrega **Antioquia** pero no Medellín por separado.)*

| Mes | 2021 Antioquia (%) | 2021 Nacional (%) | 2022 Antioquia (%) | 2022 Nacional (%) | 2023 Antioquia (%) | 2023 Nacional (%) | 2024 Antioquia (%) | 2024 Nacional (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Enero | 32,45 | 31,77 | 54,87 | 51,93 | 57,36 | 53,44 | 51,11 | 49,68 |
| Febrero | 34,83 | 31,35 | 52,38 | 50,34 | 55,87 | 54,19 | 51,35 | 51,31 |
| Marzo | 37,09 | 35,17 | 56,00 | 53,47 | 52,65 | 52,00 | 49,28 | 49,60 |
| Abril | 27,40 | 28,80 | 58,72 | 54,61 | 53,00 | 48,65 | 48,73 | 47,38 |
| Mayo | 28,43 | 25,54 | 53,45 | 49,88 | 53,92 | 48,30 | 48,87 | 46,55 |
| Junio | 36,10 | 36,06 | 57,93 | 54,16 | 52,98 | 51,66 | 50,06 | 50,43 |
| Julio | 47,22 | 43,22 | 63,32 | 59,05 | 58,06 | 54,27 | 53,27 | 51,13 |
| Agosto | 49,22 | 45,15 | 63,17 | 58,39 | 58,68 | 53,82 | 57,13 | 53,16 |
| Septiembre | 50,73 | 46,92 | 59,98 | 57,83 | 53,39 | 51,27 | 49,87 | 51,03 |
| Octubre | 53,36 | 52,18 | 61,59 | 58,73 | 49,08 | 49,80 | 50,18 | 52,42 |
| Noviembre | 58,05 | 55,70 | 63,13 | 60,24 | 60,01 | 56,99 | 55,24 | 56,44 |
| Diciembre | 57,71 | 54,20 | 62,06 | 56,20 | 53,99 | 51,17 | 56,01 | 51,32 |
| **Promedio anual** | **42,72** | **40,51** | **58,88** | **55,40** | **54,91** | **52,13** | **51,76** | **50,87** |

*(Nota sobre tarifas hoteleras en boletines EMA dic. 2021–2024 para Antioquia: el DANE no publica ADR absoluto en COP, sino variaciones anuales de índice de tarifa — dic. 2021: +26,1 % sencilla / +14,0 % doble; dic. 2022: +20,1 % / +26,4 %; dic. 2023: +16,6 % / +5,3 %; dic. 2024: +4,7 % / +4,4 %.)*

---

## 3. Brechas confirmadas de datos

1. **Inside Airbnb:** Medellín no cuenta con dataset público en `insideairbnb.com` (en Colombia solo figura Bogotá).
2. **AirDNA:** Las series históricas mensuales (2021–2024) de ADR, ocupación, ingresos y desglose por comuna están detrás de muro de pago; el acceso gratuito se limita al resumen TTM vigente y a citas puntuales en prensa o informes gremiales (como Camacol No. 124).
3. **Airbtics y AirROI:** En Airbtics, las series mensuales de 4 años y todos los submercados están restringidos a usuarios pagos en `app.airbtics.com`, y la ruta pública de Laureles arrojó `HTTP 404`. En AirROI, la vista abierta solo cubre el agregado de Medellín (sin tabla numérica por barrio) y el mapa interactivo `/atlas/map` está protegido por verificación antibot.
4. **SITUR Antioquia (`situr.gov.co`):** El portal presentó error `HTTP 522 (Connection timed out)` durante toda la consulta, impidiendo extraer sus boletines históricos.
5. **Datos Abiertos — RNT (`datos.gov.co`, `thwd-ivmp`):** El dataset oficial solo conserva el corte vigente (octubre 2026), no guarda históricos 2021–2024 ni incluye variable de comuna o barrio (solo dirección comercial).
6. **Cotelco Antioquia (`cotelcoantioquia.org`):** Sus boletines mensuales y el *Informe Estadístico de Ocupación Hotelera Anual 2024* tienen costo de $290.000 COP para público general ($0 afiliados), por lo que solo se dispone de cifras difundidas en prensa.
7. **DANE — EMA:** No desagrega el municipio de Medellín (reporta el agregado departamental de **Antioquia**) y no publica tarifas promedio absolutas (ADR en COP/USD), únicamente variaciones porcentuales de índices por acomodación sencilla y doble.

---

## 4. Referencias (APA 7)

- Airbtics. (2026a, 16 de octubre). *Medellín Airbnb statistics & revenue*. https://airbtics.com/annual-airbnb-revenue-in-medellin-columbia/
- Airbtics. (2026b, 16 de octubre). *El Poblado Airbnb statistics & revenue*. https://airbtics.com/annual-airbnb-revenue-in-el-poblado-columbia/
- AirDNA. (2026). *Medellín short-term rental market overview*. https://www.airdna.co/vacation-rental-data/app/co/default/medellin/overview
- AirROI. (2026, 31 de octubre). *Medellín Airbnb market data & analytics*. https://www.airroi.com/airbnb-data/colombia/antioquia/medell%C3%ADn
- Alcaldía de Medellín. (2025, 31 de julio). *Más de 10 millones de pasajeros ingresaron a Medellín por punto migratorio del José María Córdova en los últimos 10 años*. https://www.medellin.gov.co/es/sala-de-prensa/noticias/mas-de-10-millones-de-pasajeros-ingresaron-a-medellin-por-punto-migratorio-del-jose-maria-cordova-en-los-ultimos-10-anos/
- Alcaldía de Medellín. (2026, 3 de noviembre). *Vivienda turística y POT: dónde sí, dónde no y con qué reglas*. https://www.medellin.gov.co/es/sala-de-prensa/noticias/vivienda-turistica-y-pot-donde-si-donde-no-y-con-que-reglas/
- Cámara Colombiana de la Construcción [Camacol]. (2025, 19 de diciembre). *Informe Económico No. 124: Rentas cortas en Colombia: tendencias, retos y oportunidades en el mercado turístico*. https://camacol.co/sites/default/files/descargables/InformeEcon%C3%B3mico_124.pdf
- Concejo de Medellín. (2026, 25 de septiembre). *La revisión de mediano plazo del POT puso en el centro debate sobre vivienda turística*. https://www.concejodemedellin.gov.co/blog/2026/09/25/la-revision-de-mediano-plazo-del-pot-puso-en-el-centro-debate-sobre-vivienda-turistica/
- Departamento Administrativo Nacional de Estadística [DANE]. (2022–2025). *Boletines técnicos de la Encuesta Mensual de Alojamiento (EMA), diciembre 2021 a diciembre 2024*. https://www.dane.gov.co/index.php/estadisticas-por-tema/servicios/encuesta-mensual-de-alojamiento-ema/encuesta-mensual-de-alojamiento-ema-historicos
- Departamento Administrativo Nacional de Estadística [DANE]. (2026). *Anexos estadísticos de la Encuesta Mensual de Alojamiento (EMA): Serie enero 2019 – septiembre 2026* [Conjunto de datos]. https://www.dane.gov.co/files/operaciones/EMA/anex-EMA-sep2026.xlsx
- El Colombiano. (2023, 26 de enero). *Medellín rompió récord en ocupación hotelera*. https://www.elcolombiano.com/antioquia/medellin-rompio-record-en-ocupacion-hotelera-GK20195298
- El Colombiano. (2026, 22 de julio). *Medellín lidera ingresos de anfitriones de Airbnb en Antioquia con más de $435 mil millones en 2025*. https://www.elcolombiano.com/negocios/airbnb-medellin-lidera-antioquia-con-435-mil-millones-2025-HC39082885
- Infobae. (2026, 27 de septiembre). *Viviendas turísticas en Medellín en la mira de las autoridades: ya van 105 suspendidas por infracciones*. https://www.infobae.com/colombia/2026/09/27/viviendas-turisticas-en-medellin-en-la-mira-de-las-autoridades-ya-van-105-suspendidas-por-infracciones/
- InvertirCasa. (2026). *Medellín y la regulación de Airbnb 2026: análisis del mercado y zonas*. https://invertircasa.com/co/articulos/medellin-airbnb-regulacion-2026/
- La Silla Vacía. (2024, 7 de abril). *Narco, sexo y Airbnb: Medellín se mira en el espejo del boom turístico*. https://www.lasillavacia.com/silla-nacional/narco-sexo-y-airbnb-medellin-se-mira-en-el-espejo-del-boom-turistico/
- Ministerio de Comercio, Industria y Turismo [MinCIT] & Confecámaras. (2026, octubre). *Registro Nacional de Turismo — RNT* (`thwd-ivmp`) [Conjunto de datos]. Datos Abiertos Colombia. https://www.datos.gov.co/Comercio-Industria-y-Turismo/Registro-Nacional-de-Turismo-RNT/thwd-ivmp/about_data
- Renteo. (2026, febrero). *Reporte de mercado de rentas cortas en Colombia (Q1 2026)*. https://www.renteo.com.co/reporte-mercado
- Telemedellín. (2024, 14 de junio). *Cae la ocupación hotelera en Medellín*. https://telemedellin.tv/cae-la-ocupacion-hotelera-en-medellin/
- Valora Analitik. (2025, 1 de octubre). *Airbnb: ingresos de los anfitriones en Colombia superaron $1,6 billones en 2024*. https://www.valoraanalitik.com/airbnb-ingresos-de-los-anfitriones-2024/
