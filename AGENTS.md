# AGENTS.md — Instrucciones operativas del repositorio

Repositorio: Sustitución hacia alquileres de corta estancia y asequibilidad del arriendo residencial en el municipio de Medellín, 2023-2024.\
Autores: Juan Manuel Giraldo, Juan P. Mesa y Yuber Londoño.\
Institución: Facultad de Ciencias Económicas, Universidad de Antioquia (Microeconomía II, Categoría II).

Este archivo define las reglas obligatorias para cualquier agente o colaborador que redacte, edite, organice o revise archivos en este repositorio. Toda modificación debe respetar estas directrices sin excepción.

## 1. Arquitectura del repositorio y reglas de ubicación

El repositorio se divide estrictamente en cinco directorios principales. No se deben crear carpetas paralelas en la raíz ni mezclar archivos entre niveles.

```text
.
├── README.md
├── AGENTS.md
├── 01_reglas_y_recursos_auxiliares/
├── 02_fuentes_primarias/
│   ├── normativa/
│   ├── reportes_verificados/
│   └── literatura_indexada/
├── 03_datos_y_calculos/
│   ├── series_dane_banrep/
│   ├── libro_maestro_calculo/
│   └── Guia_Definitiva_Datos_y_Sheets_Airbnb_Medellin.md
├── 04_documento_academico/
│   ├── documento_final/
│   └── referencias_apa7/
└── 05_poster_y_visuales/
    ├── vectores_svg/
    └── graficas_poster/
```

### Reglas de manejo de archivos

* `01_reglas_y_recursos_auxiliares/` aloja exclusivamente los términos de referencia de la Feria de Microeconomía, la guía del póster académico, la paleta institucional UdeA y la guía metodológica de Rosario Martínez. Ningún archivo de esta carpeta puede citarse en el texto académico ni aparecer en la bibliografía.
* `02_fuentes_primarias/` es de solo lectura como insumo de referencia. Si se agrega un nuevo reporte o artículo verificado, se guarda en la subcarpeta correspondiente sin alterar ni sobrescribir los archivos de verificación previos.
* `03_datos_y_calculos/` concentra series limpias, scripts de procesamiento y el libro maestro. Nunca se modifican cifras originales del DANE o BanRep a mano; cualquier transformación (como la deflactación de Fisher o empalmes) debe quedar documentada en el libro maestro o en el script correspondiente.
* `04_documento_academico/` y `05_poster_y_visuales/` contienen únicamente productos finales limpios, libres de notas de borrador, comentarios internos o marcas de revisión.
* Nomenclatura de archivos nuevos: usar `snake_case` en minúsculas, sin tildes, sin espacios y con nombres descriptivos (por ejemplo, `estado_del_arte_unificado.md`, `borrador_marco_teorico.md`).

## 2. Alcance metodológico y requisitos de Categoría II

* El diseño de la investigación es descriptivo-analítico no experimental. Se fundamenta en la teoría de Microeconomía II, la deflactación mediante la ecuación de Fisher y el análisis comparado con literatura empírica verificada.
* No atribuir al proyecto estimaciones econométricas propias, pruebas de causalidad inferencial ni modelos que no existan en `03_datos_y_calculos/`.
* Por tratarse de un trabajo de Categoría II (semestres 4 a 6, Microeconomía II), el documento y el póster deben mantener la estructura exigida por la Facultad: motivación y planteamiento del problema, pregunta de investigación, objetivos redactados con verbos claros, marco teórico, metodología, resultados preliminares, conclusiones y bibliografía en APA 7.
* Para el póster académico (`05_poster_y_visuales/`): formato vertical de 90 × 120 cm en digital, síntesis en viñetas sin bloques largos de texto, gráficas legibles y etiquetadas, y estructura pensada para una defensa oral de 5 a 10 minutos.

## 3. Protocolo de manejo de contradicciones y excepciones

Cuando dos fuentes difieran en una cifra, interpretación o atribución, el agente nunca debe elegir una de forma silenciosa ni promediar valores incompatibles. Debe aplicar las siguientes reglas según el tipo de conflicto.

### 3.1 Jerarquía de fuentes ante contradicciones

1. Registros oficiales primarios (DANE, Banco de la República, MinCIT/RNT, Concejo de Medellín, DAP/Alcaldía de Medellín, normativa vigente).
2. Literatura académica indexada y documentos de trabajo verificados en `02_fuentes_primarias/literatura_indexada/`.
3. Comunicados corporativos oficiales (por ejemplo, Airbnb Newsroom) y reportes gremiales directos (Camacol, Cotelco, Asohost).
4. Prensa verificada (únicamente cuando documenta declaraciones textuales o cifras no publicadas en PDF oficial, declarando siempre su carácter de fuente secundaria).

### 3.2 Contradicciones conocidas del proyecto (tratamiento obligatorio)

* **Restricción del 72 % del suelo urbano en el POT:** la cifra (72 % baja mixtura, 24,5 % media, 3,4 % alta) proviene de interpretaciones de plataformas y gremios citadas en prensa (*El Colombiano*), sin documento técnico primario propio. El DAP y el Concejo de Medellín aclaran que el Acuerdo 48 de 2014 nunca permitió vivienda turística en baja mixtura y que el 86 % de los usos del suelo se mantiene (10 % pasa de alta a media y 4 % incrementa mixtura). Al mencionar el 72 %, se debe atribuir explícitamente a las plataformas o al gremio y contrastarlo con la precisión oficial del DAP y el Concejo.
* **4.500 familias afectadas vs. \~2.927 viviendas en baja mixtura:** la cifra de más de 4.500 familias (o 4.000 a 4.500 emprendedores) proviene de Asohost y del consultor de Airbnb, no de Fenalco Antioquia. El Concejo de Medellín, con base en el RNT, reporta alrededor de 2.927 viviendas registradas en baja mixtura sobre 8.643 activas. Prohibido atribuir esta cifra a Fenalco; siempre presentar ambas cifras señalando su origen y la discrepancia.
* **Ingresos de COP 435.000 millones:** provienen de datos internos de Airbnb Newsroom sobre ingresos brutos de anfitriones en Medellín durante 2025 (frente a más de COP 552.000 millones en Antioquia). No provienen de Fenalco ni de Camacol, y no deben presentarse como valor agregado neto ni como pérdida fiscal.
* **Potencial de 179.521 viviendas en 16.232 lotes (10,4 % del suelo urbano):** es una simulación del DAP sobre capacidad constructiva máxima para obra nueva de vivienda turística, no de vivienda residencial general. No confundirla con el diagnóstico de ejecución del corredor del río (potencial estimado de 111.000 viviendas con 3.049 ejecutadas, equivalente al 2,7 %).
* **Tensión empírica en Medellín:** Fonseca Galvis y Giraldo Palomino (2026) concluyen que predomina el desplazamiento selectivo por capacidad de pago sin desplazamiento directo generalizado, mientras Santana Rivas y Aristizábal Silva (2025) documentan alta concentración profesionalizada (8 % de grandes gestores controla el 47 % del stock). Ambos hallazgos son complementarios y deben exponerse en contraste, sin forzar un consenso artificial.
* **Construcciones grises cerca del río Medellín:** toda referencia a "los grises" corresponde específicamente a edificaciones densas construidas cerca del río Medellín que han resultado soluciones habitacionales deficientes en habitabilidad e integración urbana, nunca a "zonas grises regulatorias".
* **Crítica metodológica a Barron, Kung y Proserpio (2021):** debe dejarse explícito que es un estudio controversial porque sus variables instrumentales son débiles y pueden correlacionarse con choques locales de demanda turística.

### 3.3 Incompatibilidades de cobertura, periodo y metodología en datos

* **DANE IPC (2021-2024):** la desagregación por ciudades (Medellín y Bogotá, D.C.) existe a nivel de División COICOP (Hoja 6: División 04 Alojamiento y División 11 Restaurantes y Hoteles). Las subclases (Arriendo efectivo `04130100`, Arriendo imputado `04230100`, Hoteles `11210100`) solo existen en los anexos estándar a nivel Total Nacional (Hoja 8). Prohibido atribuir variaciones de subclases nacionales al municipio de Medellín sin declarar explícitamente la limitación de escala.
* **Empalme ICCV e ICOCED:** el ICCV finalizó en diciembre de 2021 y fue reemplazado por el ICOCED (base diciembre de 2021 = 100), cuya variación anual inicia en diciembre de 2022 y la de insumos desagregados en enero de 2023. No presentar ambas series como continuas sin advertir el cambio metodológico.
* **DANE EMA (hotelería):** reporta la serie mensual 2021-2024 para Antioquia y Total Nacional, pero no desagrega Medellín. Además, publica variaciones anuales de índices tarifarios, no ADR absolutos en COP. Para Medellín puntual, usar los cortes verificados de Cotelco Antioquia y la Alcaldía sin mezclarlos en la misma columna con la serie departamental del DANE.
* **Ventanas temporales en plataformas (AirDNA, Airbtics, AirROI, Renteo, RNT):** el periodo base de la investigación es 2023-2024 (con contexto 2021-2024). Las plataformas abiertas solo exponen ventanas 2025-2026 y el dataset abierto del RNT (`thwd-ivmp`) conserva únicamente el corte vigente (octubre de 2026) sin columna de comuna. Cada vez que se use un dato de 2025 o 2026, debe marcarse como referencia posterior fuera del periodo base.
* **No promediar agregadores incompatibles:** cada plataforma usa universos y estadísticos distintos (por ejemplo, Airbtics reporta mediana de ocupación de 54 %, AirROI promedio de 41 % con anuncios de baja disponibilidad y Renteo promedio de 72 % en gestión profesional). Indicar siempre fuente, moneda, estadístico (promedio o mediana), periodo y cobertura geográfica.

### 3.4 Vacíos de información y muros de pago

* Cuando un dato no exista en acceso abierto o falte en el insumo verificado, conservar literalmente la etiqueta `No disponible en acceso abierto` o `[NO DISPONIBLE]`.
* Esto aplica, entre otros, a los periodos o cifras detrás de muro de pago en Koster et al. (2021), Valentin (2021) y Wachsmuth y Weisler (2018); las tablas completas de regresión de Fonseca Galvis y Giraldo Palomino (2026) y Garrido-Rodríguez (2025); las series mensuales 2021-2024 de AirDNA, Inside Airbnb (sin dataset de Medellín), SITUR Antioquia y Cotelco pago; y el déficit habitacional agregado de todo el Valle de Aburrá en 2024.
* Prohibido rellenar vacíos con estimaciones propias, redondeos sin respaldo o búsquedas externas no verificadas.

## 4. Higiene editorial, tono y presentación visual

* **Cero filtraciones de proceso:** no escribir dentro de textos académicos, tablas o gráficos frases internas de revisión o chat (por ejemplo, "no se estiman regresiones econométricas", "sin econometría", "auditoría", "revisado por el agente").
* **Cero referencias a guías auxiliares:** prohibido mencionar a Rosario Martínez, rúbricas, términos de referencia o instrucciones de prompt en cualquier entregable de `04_documento_academico/` o `05_poster_y_visuales/`.
* **Cero expresiones coloquiales del usuario:** no trasladar muletillas, giros informales ni comentarios conversacionales del chat hacia los documentos del repositorio.
* **Nivel y tono académico calibrado:** redactar en español formal, claro y directo, propio de estudiantes de quinto semestre de Economía. Evitar tanto la informalidad como la prosa innecesariamente recargada o pretenciosa.
* **Puntuación limpia:** evitar el uso abusivo de rayas de inciso (`—`) y las cadenas de citas sin explicación analítica.
* **Sobriedad visual tipo LaTeX:** usar negrillas solo donde cumplan una función estructural clara (encabezados o términos clave puntuales, nunca frases completas). Evitar paletas saturadas, íconos decorativos o exceso de elementos en una misma página; priorizar la claridad, el espacio en blanco y la legibilidad.
* **Trazabilidad estricta y cero subsidios:** ninguna recomendación ni conclusión puede aparecer en el documento final, el póster o la capa web si no se deriva explícitamente de un problema, dato o mecanismo desarrollado en el cuerpo del texto. Queda prohibida toda mención a subsidios de arriendo; las medidas distributivas bajo el criterio de Rawls se orientan a planes de habitabilidad digna entendidos como **provisión pública** (no bienes públicos puros, pues la vivienda es rival y excluible), junto con expansión de transporte público integrado y mecanismos de Ley de financiamiento e incentivos catastrales.
* **Prosa continua y español uniforme:** en el documento escrito final, evitar tablas y sobrecarga algebraica; redactar en prosa continua y lógica integrando las cifras con coma decimal en español (`27,0 %`, `2,25 %`). Reemplazar anglicismos innecesarios por equivalentes claros en español (*desplazamiento selectivo por capacidad de pago*, *efecto derrame*, *alquileres de corta estancia*). Reservar las tablas y archivos JSON estructurados para `03_datos_y_calculos/` y la capa visual interactiva.

## 5. Lista de verificación antes de confirmar cambios

Antes de dar por terminado cualquier archivo en el repositorio, el agente debe comprobar:

1. El archivo está guardado en el directorio correcto de los cinco niveles definidos.
2. Ninguna cifra contradice `02_fuentes_primarias/` o `03_datos_y_calculos/`, y toda discrepancia entre fuentes quedó explícitamente documentada.
3. No existe ninguna mención a `01_reglas_y_recursos_auxiliares/` ni a comentarios internos de chat o proceso.
4. Todos los datos faltantes mantienen la marca `No disponible en acceso abierto` o `[NO DISPONIBLE]` sin rellenos inventados.
5. Las unidades, monedas, periodos, escalas geográficas (Medellín vs. Antioquia vs. Nacional) y citas en formato APA 7 son consistentes de principio a fin.
6. La redacción es sobria, clara y sin exceso de negrillas ni rayas.