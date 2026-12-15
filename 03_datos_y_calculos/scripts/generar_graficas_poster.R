# Instalar una sola vez si te falta algún paquete:
# install.packages(c("dplyr", "ggplot2", "lubridate", "svglite"))

library(dplyr)
library(ggplot2)
library(lubridate)
library(svglite)

# Detectar la raíz del repositorio automáticamente (funciona desde la raíz o desde 03_datos_y_calculos/scripts/)
if (file.exists("03_datos_y_calculos/series_dane_banrep/01_dane_ipc_costos_licencias.csv")) {
  root_dir <- "."
} else if (file.exists("../../03_datos_y_calculos/series_dane_banrep/01_dane_ipc_costos_licencias.csv")) {
  root_dir <- "../.."
} else {
  stop("No se encontró la raíz del repositorio. Ejecuta el script desde la raíz del proyecto o desde 03_datos_y_calculos/scripts/.")
}

csv_dane    <- file.path(root_dir, "03_datos_y_calculos", "series_dane_banrep", "01_dane_ipc_costos_licencias.csv")
csv_banrep  <- file.path(root_dir, "03_datos_y_calculos", "series_dane_banrep", "02_banrep_tasas_hipotecarias.csv")
csv_canones <- file.path(root_dir, "03_datos_y_calculos", "series_dane_banrep", "04_canones_arriendo_y_tenencia_medellin.csv")
out_dir     <- file.path(root_dir, "05_poster_y_visuales", "graficas_poster")
if (!dir.exists(out_dir)) dir.create(out_dir, recursive = TRUE)

dane_df    <- read.csv(csv_dane, stringsAsFactors = FALSE, fileEncoding = "UTF-8") %>%
  mutate(Fecha = as.Date(Fecha))
banrep_df  <- read.csv(csv_banrep, stringsAsFactors = FALSE, fileEncoding = "UTF-8") %>%
  mutate(Fecha = as.Date(Fecha))
canones_df <- read.csv(csv_canones, stringsAsFactors = FALSE, fileEncoding = "UTF-8")

# ==============================================================================
# PALETA UdeA Y TEMA COMÚN
# ==============================================================================
udea_verde_osc <- "#026937" # p349
udea_verde_med <- "#35944B" # p7740
udea_menta     <- "#069A7E" # p334
udea_azul      <- "#137598" # p633
udea_rojo      <- "#EF434D" # p032
udea_naranja   <- "#F9A12C" # p137
udea_morado    <- "#532D87" # p1007
udea_vino      <- "#70205B" # p7650

tema_poster <- theme_minimal(base_size = 12) +
  theme(
    plot.title       = element_text(face = "bold", color = udea_verde_osc, size = 13),
    plot.subtitle    = element_text(color = "#475569", size = 10),
    plot.caption     = element_text(color = "#64748B", size = 8.5, hjust = 0),
    legend.position  = "top",
    panel.grid.minor = element_blank()
  )

# ==============================================================================
# GRÁFICA 1: Mercado dual (La Lonja vs. Tope Ley 820 y Canon real Fisher)
# ==============================================================================
ipc_dic_med <- dane_df %>%
  filter(Ciudad == "Medellín", Indicador == "IPC_Total_VarAnual", month(Fecha) == 12) %>%
  transmute(anio_num = year(Fecha), ipc_med = as.numeric(Valor))

mercado_nuevo <- canones_df %>%
  filter(Indicador == "Crecimiento anual canon", Periodo %in% c("2021", "2022", "2023", "2024 (parcial)")) %>%
  transmute(
    anio_num    = as.numeric(substr(Periodo, 1, 4)),
    anio        = ifelse(Periodo == "2024 (parcial)", "2024*", Periodo),
    canon_nuevo = as.numeric(Valor)
  )

topes_ley <- canones_df %>%
  filter(Indicador == "Tope legal Ley 820 (IPC año previo)", Periodo %in% c("2021", "2022", "2023", "2024")) %>%
  transmute(anio_num = as.numeric(Periodo), tope_ley820 = as.numeric(Valor))

df1 <- mercado_nuevo %>%
  left_join(topes_ley, by = "anio_num") %>%
  left_join(ipc_dic_med, by = "anio_num") %>%
  mutate(
    anio       = factor(anio, levels = c("2021", "2022", "2023", "2024*")),
    canon_real = ((1 + canon_nuevo / 100) / (1 + ipc_med / 100) - 1) * 100
  )

g1 <- ggplot(df1, aes(x = anio)) +
  geom_col(aes(y = canon_nuevo, fill = "Mercado nuevo (La Lonja)"),
           width = 0.55, alpha = 0.55, color = udea_verde_osc, linewidth = 0.7) +
  geom_line(aes(y = tope_ley820, group = 1, color = "Tope renovaciones (Ley 820)"),
            linetype = "dashed", linewidth = 1.1) +
  geom_point(aes(y = tope_ley820, color = "Tope renovaciones (Ley 820)"), size = 3) +
  geom_line(aes(y = canon_real, group = 1, color = "Canon real (Fisher)"), linewidth = 1.1) +
  geom_point(aes(y = canon_real, color = "Canon real (Fisher)"), size = 3) +
  geom_text(aes(y = canon_nuevo, label = paste0("+", canon_nuevo, "%")),
            vjust = -0.6, fontface = "bold", color = udea_verde_osc, size = 3.6) +
  scale_fill_manual(values = c("Mercado nuevo (La Lonja)" = udea_verde_med)) +
  scale_color_manual(values = c(
    "Tope renovaciones (Ley 820)" = udea_rojo,
    "Canon real (Fisher)"         = udea_azul
  )) +
  scale_y_continuous(limits = c(0, 32), labels = function(x) paste0(x, "%")) +
  labs(
    title    = "1. Mercado dual de arriendo en Medellín (2021–2024*)",
    subtitle = "Crecimiento nominal en contratos nuevos vs. tope Ley 820 y variación real (Fisher)",
    x = NULL, y = "Variación anual (%)", fill = NULL, color = NULL,
    caption  = "Fuentes: La Lonja (2024), DANE (IPC Medellín) y Ley 820/2003. *2024: corte parcial jul-2024."
  ) +
  tema_poster

# ==============================================================================
# GRÁFICA 2: Licencias ELIC Medellín + Tasa Hipotecaria Real Fisher (BanRep)
# ==============================================================================
elic_anual <- dane_df %>%
  filter(Ciudad == "Medellín", Indicador == "ELIC_Area_Vivienda") %>%
  mutate(anio = as.character(year(Fecha))) %>%
  group_by(anio) %>%
  summarise(lic_med_miles = sum(as.numeric(Valor), na.rm = TRUE) / 1000, .groups = "drop")

ipc_nal <- dane_df %>%
  filter(Ciudad == "Total Nacional", Indicador == "IPC_Total_VarAnual") %>%
  transmute(anio_mes = format(Fecha, "%Y-%m"), ipc_nal = as.numeric(Valor))

tasas_anual <- banrep_df %>%
  transmute(
    anio_mes = format(Fecha, "%Y-%m"),
    anio     = as.character(year(Fecha)),
    tasa_nom = Adq_No_VIS_COP_EA_pct
  ) %>%
  left_join(ipc_nal, by = "anio_mes") %>%
  mutate(tasa_real_m = ((1 + tasa_nom / 100) / (1 + ipc_nal / 100) - 1) * 100) %>%
  group_by(anio) %>%
  summarise(tasa_real = mean(tasa_real_m, na.rm = TRUE), .groups = "drop")

df2 <- left_join(elic_anual, tasas_anual, by = "anio") %>%
  mutate(anio = factor(anio, levels = c("2021", "2022", "2023", "2024")))

escala <- 120

g2 <- ggplot(df2, aes(x = anio)) +
  geom_col(aes(y = lic_med_miles, fill = "Licencias Medellín (miles m²)"),
           width = 0.55, alpha = 0.55, color = udea_azul, linewidth = 0.7) +
  geom_line(aes(y = tasa_real * escala, group = 1,
                color = "Tasa hipotecaria real Fisher (%)"), linewidth = 1.2) +
  geom_point(aes(y = tasa_real * escala,
                 color = "Tasa hipotecaria real Fisher (%)"), size = 3.2) +
  geom_text(aes(y = lic_med_miles, label = paste0(round(lic_med_miles, 0), "k")),
            vjust = -0.6, fontface = "bold", color = udea_azul, size = 3.5) +
  geom_text(aes(y = tasa_real * escala, label = paste0(round(tasa_real, 2), "%")),
            vjust = -1.1, fontface = "bold", color = udea_vino, size = 3.4) +
  scale_fill_manual(values = c("Licencias Medellín (miles m²)" = udea_azul)) +
  scale_color_manual(values = c("Tasa hipotecaria real Fisher (%)" = udea_vino)) +
  scale_y_continuous(
    name     = "Área licenciada en Medellín (miles de m²)",
    limits   = c(0, 980),
    sec.axis = sec_axis(~ . / escala, name = "Tasa real No VIS Fisher (%)",
                        labels = function(x) paste0(round(x, 1), "%"))
  ) +
  labs(
    title    = "2. Rigidez de oferta nueva y encarecimiento real del crédito",
    subtitle = "Caída de licencias ELIC (-39,4% en 2023) frente al repunte de la tasa hipotecaria real",
    x = NULL, fill = NULL, color = NULL,
    caption  = "Fuentes: DANE (ELIC 2021–2024) y Banco de la República (Adq. No VIS COP deflactada con IPC Nal)."
  ) +
  tema_poster

# ==============================================================================
# GRÁFICA 3: Prima de arbitraje (La Lonja 2024 apto 65 m² vs. Airbnb)
# ==============================================================================
zonas_clave <- c("El Poblado", "Laureles-Estadio", "Belén", "La América")

df3 <- canones_df %>%
  filter(Periodo == "2024", Indicador == "Canon promedio por m2", Zona_Comuna %in% zonas_clave) %>%
  filter(!(Zona_Comuna == "Belén" & Estrato_Segmento == "Estrato 5"),
         !(Zona_Comuna == "La América" & Estrato_Segmento == "Estrato 5")) %>%
  transmute(
    zona        = paste0(Zona_Comuna, " (", gsub("Estrato ", "E", Estrato_Segmento), ")"),
    canon_lp_M  = (as.numeric(Valor) * 65) / 1e6,
    airbnb_M    = 4.575,  # $54,9M/año promedio Medellín (Camacol/AirDNA oct-2025)
    prima_veces = airbnb_M / canon_lp_M
  ) %>%
  mutate(zona = reorder(zona, canon_lp_M))

g3 <- ggplot(df3, aes(y = zona)) +
  geom_col(aes(x = canon_lp_M, fill = "Arriendo tradicional 65 m² (La Lonja 2024)"),
           width = 0.6, alpha = 0.55, color = udea_menta, linewidth = 0.7) +
  geom_vline(xintercept = 4.575, linetype = "dashed", color = udea_morado, linewidth = 1.1) +
  annotate("text", x = 4.48, y = 1.2,
           label = "Ref. ingreso bruto Airbnb\nMedellín: $4,58 M/mes*",
           hjust = 1, color = udea_morado, fontface = "bold", size = 3.2) +
  geom_text(aes(x = canon_lp_M,
                label = paste0("$", round(canon_lp_M, 2), "M  (", round(prima_veces, 1), "x)")),
            hjust = -0.1, fontface = "bold", color = "#1E293B", size = 3.4) +
  scale_fill_manual(values = c("Arriendo tradicional 65 m² (La Lonja 2024)" = udea_menta)) +
  scale_x_continuous(limits = c(0, 5.4), labels = function(x) paste0("$", x, "M")) +
  labs(
    title    = "3. Incentivo de sustitución: arriendo tradicional vs. renta corta",
    subtitle = "Canon mensual estimado (apto. 65 m²) frente al ingreso bruto mensual en Airbnb",
    x = "Millones de COP al mes", y = NULL, fill = NULL,
    caption  = "Fuentes: La Lonja (2024) y Camacol Informe 124 / AirDNA (*corte oct-2025, ingreso bruto antes de gastos)."
  ) +
  tema_poster

# ==============================================================================
# GRÁFICA 4: Derrame territorial (desde 04_canones_arriendo_y_tenencia_medellin.csv)
# ==============================================================================
df4 <- canones_df %>%
  filter(Periodo == "2023-05", Indicador == "Variación anual canon") %>%
  filter(!(Zona_Comuna %in% c("La América", "Castilla") & Estrato_Segmento == "Casas")) %>%
  transmute(
    barrio = paste0(Zona_Comuna, " (", ifelse(Estrato_Segmento == "Apartamentos", "Aptos", "Casas"), ")"),
    alza   = as.numeric(Valor),
    tipo   = ifelse(Zona_Comuna == "El Poblado",
                    "Polo turístico (26% en arriendo)",
                    "Barrio residencial / intermedio")
  ) %>%
  mutate(barrio = reorder(barrio, alza))

g4 <- ggplot(df4, aes(x = alza, y = barrio, fill = tipo)) +
  geom_col(width = 0.65, alpha = 0.55, color = "#334155", linewidth = 0.5) +
  geom_vline(xintercept = 13.12, linetype = "dashed", color = udea_rojo, linewidth = 1) +
  annotate("text", x = 13.8, y = 1.4, label = "Tope Ley 820\n2023 (13,1%)",
           hjust = 0, color = udea_rojo, fontface = "bold", size = 3.1) +
  geom_text(aes(label = paste0("+", round(alza, 1), "%")),
            hjust = -0.15, fontface = "bold", color = "#1E293B", size = 3.3) +
  scale_fill_manual(values = c(
    "Polo turístico (26% en arriendo)" = udea_naranja,
    "Barrio residencial / intermedio"  = udea_verde_osc
  )) +
  scale_x_continuous(limits = c(0, 49), labels = function(x) paste0(x, "%")) +
  labs(
    title    = "4. Derrame espacial: alzas más allá del polo turístico (mayo 2023)",
    subtitle = "Variación anual de cánones por barrio vs. tope legal Ley 820 (Medellín: 44% hogares en arriendo)",
    x = "Variación anual del canon (%)", y = NULL, fill = NULL,
    caption  = "Fuentes: Consejo Inmobiliario / La República (may-2023) y Medellín Cómo Vamos (ECV 2025)."
  ) +
  tema_poster

# ==============================================================================
# GRÁFICA 5: IPC Alojamiento (Div. 04) Medellín vs. Bogotá y Nacional (2021–2024)
# ==============================================================================
df5 <- dane_df %>%
  filter(
    Indicador == "IPC_Div_Alojamiento_VarAnual",
    Ciudad %in% c("Medellín", "Bogotá, D.C.", "Total Nacional")
  ) %>%
  transmute(
    Fecha  = Fecha,
    ciudad = factor(Ciudad, levels = c("Medellín", "Bogotá, D.C.", "Total Nacional")),
    var    = as.numeric(Valor)
  )

g5 <- ggplot(df5, aes(x = Fecha, y = var, color = ciudad, linetype = ciudad)) +
  geom_line(linewidth = 1.3, alpha = 0.55) +
  geom_point(size = 1.4, alpha = 0.55) +
  geom_vline(xintercept = as.Date("2023-01-01"), linetype = "dotted", color = "#64748B", linewidth = 0.8) +
  annotate("text", x = as.Date("2023-01-15"), y = 11.4,
           label = "Periodo base (2023–2024)", hjust = 0, color = "#475569", size = 3.1, fontface = "bold") +
  scale_color_manual(values = c(
    "Medellín"       = udea_verde_osc,
    "Bogotá, D.C."   = udea_azul,
    "Total Nacional" = "#64748B"
  )) +
  scale_linetype_manual(values = c(
    "Medellín"       = "solid",
    "Bogotá, D.C."   = "solid",
    "Total Nacional" = "dashed"
  )) +
  scale_x_date(date_breaks = "6 months", date_labels = "%b\n%Y") +
  scale_y_continuous(limits = c(0, 12), labels = function(x) paste0(x, "%")) +
  labs(
    title    = "5. IPC División 04 (Alojamiento): Medellín vs. Bogotá y Nacional",
    subtitle = "Variación anual mensualizada (2021–2024, 47 observaciones disponibles)",
    x = NULL, y = "Variación anual (%)", color = NULL, linetype = NULL,
    caption  = "Fuente: DANE (Anexo IPC por ciudades, División 04 Alojamiento, agua, electricidad, gas y otros combustibles)."
  ) +
  tema_poster

# ==============================================================================
# EXPORTAR EN SVG VECTORIAL EN 05_poster_y_visuales/graficas_poster/
# ==============================================================================
ggsave(file.path(out_dir, "grafica_1_brecha_fisher.svg"),  g1, width = 7.5, height = 4.6)
ggsave(file.path(out_dir, "grafica_2_elic_tasa_real.svg"), g2, width = 7.5, height = 4.6)
ggsave(file.path(out_dir, "grafica_3_prima_arbitraje.svg"), g3, width = 7.5, height = 4.6)
ggsave(file.path(out_dir, "grafica_4_derrame_rawls.svg"),  g4, width = 7.5, height = 4.6)
ggsave(file.path(out_dir, "grafica_5_ipc_alojamiento.svg"), g5, width = 7.5, height = 4.6)

message("Gráficas SVG generadas correctamente en: ", normalizePath(out_dir))
