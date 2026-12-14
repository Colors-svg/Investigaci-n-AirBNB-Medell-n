"""Exporta toda la información numérica verificada del proyecto en 5 CSVs limpios
y 1 archivo Excel maestro (.xlsx) listos para importar a Google Sheets.
"""

import os
import pandas as pd
import openpyxl

BASE_DIR = r"d:\Feria investigación\datos_investigacion"
RAW_DIR = os.path.join(BASE_DIR, "raw")
OUT_DIR = os.path.join(BASE_DIR, "export_sheets")
os.makedirs(OUT_DIR, exist_ok=True)

# ------------------------------------------------------------------------------
# 1. DANE: IPC, ICCV/ICOCED, ELIC (2021-2024)
# ------------------------------------------------------------------------------
df_dane = pd.read_csv(os.path.join(BASE_DIR, "series_dane_limpias.csv"))
p1 = os.path.join(OUT_DIR, "01_dane_ipc_costos_licencias.csv")
df_dane.to_csv(p1, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------------------------
# 2. BANREP: Tasas de interés hipotecarias (2021-2024)
# ------------------------------------------------------------------------------
df_br_raw = pd.read_csv(
    os.path.join(RAW_DIR, "banrep_tasas_vivienda.csv"),
    sep=";",
    decimal=",",
    encoding="utf-8"
)
df_br_raw["Fecha"] = pd.to_datetime(df_br_raw["DateTime"], format="%Y/%m/%d")
df_br_21_24 = df_br_raw[(df_br_raw["Fecha"] >= "2021-01-01") & (df_br_raw["Fecha"] <= "2024-12-31")].copy()
df_br_21_24["Fecha"] = df_br_21_24["Fecha"].dt.strftime("%Y-%m-%d")

cols_keep = {
    "Fecha": "Fecha",
    "Adquisición de vivienda diferente de VIS (colocación en COP), Tasa de interés, mensual": "Adq_No_VIS_COP_EA_pct",
    "Adquisición de vivienda VIS (colocación en COP), Tasa de interés, mensual": "Adq_VIS_COP_EA_pct",
    "Adquisición de vivienda diferente de VIS (colocación en UVR), Tasa de interés, mensual": "Adq_No_VIS_UVR_EA_pct",
    "Adquisición de vivienda VIS (colocación en UVR), Tasa de interés, mensual": "Adq_VIS_UVR_EA_pct",
    "Construcción de vivienda diferente de VIS (colocación en COP), Tasa de interés, mensual": "Const_No_VIS_COP_EA_pct",
    "Construcción de vivienda VIS (colocación en COP), Tasa de interés, mensual": "Const_VIS_COP_EA_pct",
    "Tasa de interés de colocación Banco de la República, mensual": "Colocacion_BanRep_pct",
}
df_banrep = df_br_21_24[list(cols_keep.keys())].rename(columns=cols_keep).sort_values("Fecha")
df_banrep["Fuente"] = "Banco de la República - SIE"
p2 = os.path.join(OUT_DIR, "02_banrep_tasas_hipotecarias.csv")
df_banrep.to_csv(p2, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------------------------
# 3. DANE EMA: Ocupación hotelera mensual Antioquia y Nacional (2021-2024)
# ------------------------------------------------------------------------------
MONTHS_ES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12
}
wb_ema = openpyxl.load_workbook(os.path.join(RAW_DIR, "anex-EMA-sep2026.xlsx"), data_only=True)
ws_ema = wb_ema["4.2 Porc Mens Ocupación.reg"]
ema_rows = []
cur_y = None
for r in range(13, ws_ema.max_row + 1):
    y_val = ws_ema.cell(r, 1).value
    if y_val is not None:
        try:
            cur_y = int(str(y_val).strip()[:4])
        except ValueError:
            cur_y = None
    m_val = ws_ema.cell(r, 2).value
    if cur_y in (2021, 2022, 2023, 2024) and m_val:
        m_num = MONTHS_ES.get(str(m_val).strip().lower())
        nat = ws_ema.cell(r, 3).value
        ant = ws_ema.cell(r, 9).value
        if m_num and isinstance(nat, (int, float)) and isinstance(ant, (int, float)):
            ema_rows.append({
                "Fecha": f"{cur_y}-{m_num:02d}-01",
                "Anio": cur_y,
                "Mes": str(m_val).strip(),
                "Antioquia_Ocupacion_pct": round(float(ant), 2),
                "Total_Nacional_Ocupacion_pct": round(float(nat), 2),
                "Fuente": "DANE - EMA (anex-EMA-sep2026.xlsx)"
            })
wb_ema.close()
df_ema = pd.DataFrame(ema_rows)
p3 = os.path.join(OUT_DIR, "03_dane_ema_ocupacion_hotelera.csv")
df_ema.to_csv(p3, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------------------------
# 4. CÁNONES DE ARRIENDO, VARIACIONES Y TENENCIA EN MEDELLÍN / AMVA
# ------------------------------------------------------------------------------
canones_rows = [
    # La Lonja 2024 COP/m2 (p. 7)
    ("2024", "El Poblado", "Estrato 5", "Canon promedio por m2", 41800, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "El Poblado", "Estrato 6", "Canon promedio por m2", 44900, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Envigado", "Estrato 5", "Canon promedio por m2", 36600, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Envigado", "Estrato 6", "Canon promedio por m2", 43100, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Belén", "Estrato 4", "Canon promedio por m2", 34600, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Belén", "Estrato 5", "Canon promedio por m2", 37100, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Laureles-Estadio", "Estrato 5", "Canon promedio por m2", 34300, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Sabaneta", "Estrato 4", "Canon promedio por m2", 34400, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Boston", "Estrato 4", "Canon promedio por m2", 33600, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Occidente", "Estrato 4", "Canon promedio por m2", 31900, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Occidente", "Estrato 5", "Canon promedio por m2", 32400, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "La América", "Estrato 4", "Canon promedio por m2", 29800, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "La América", "Estrato 5", "Canon promedio por m2", 31900, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    ("2024", "Bello", "Estrato 4", "Canon promedio por m2", 27100, "COP/m2", "Mercado inmobiliario", "La Lonja (2024, p. 7)"),
    # La República May 2023 m2
    ("2023-05", "Medellín", "Apartaestudio", "Canon promedio por m2", 35000, "COP/m2", "Oferta mercado", "La República (2 may 2023)"),
    ("2023-05", "Medellín", "Apartamento >100 m2", "Canon promedio por m2", 26000, "COP/m2", "Oferta mercado", "La República (2 may 2023)"),
    # La Lonja crecimiento anual cánones (p. 9)
    ("2019", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 11.4, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    ("2020", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 10.1, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    ("2021", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 10.5, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    ("2022", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 21.0, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    ("2023", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 27.0, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    ("2024 (parcial)", "Valle de Aburrá", "Vivienda", "Crecimiento anual canon", 6.3, "% anual", "Mercado inmobiliario", "La Lonja (2024, p. 9)"),
    # Topes Ley 820
    ("2021", "Colombia / Medellín", "Contratos vigentes", "Tope legal Ley 820 (IPC año previo)", 1.61, "% anual", "Regulación", "Ley 820 / DANE"),
    ("2022", "Colombia / Medellín", "Contratos vigentes", "Tope legal Ley 820 (IPC año previo)", 5.62, "% anual", "Regulación", "Fedelonjas / Ley 820"),
    ("2023", "Colombia / Medellín", "Contratos vigentes", "Tope legal Ley 820 (IPC año previo)", 13.12, "% anual", "Regulación", "Fedelonjas / La República (2023)"),
    ("2024", "Colombia / Medellín", "Contratos vigentes", "Tope legal Ley 820 (IPC año previo)", 9.28, "% anual", "Regulación", "Fedelonjas / Ley 820"),
    # La República May 2023 variaciones por barrio
    ("2023-05", "Guayabal", "Apartamentos", "Variación anual canon", 42.70, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "La América", "Apartamentos", "Variación anual canon", 23.31, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "El Poblado", "Apartamentos", "Variación anual canon", 23.29, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "San Cristóbal", "Apartamentos", "Variación anual canon", 23.20, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "Aranjuez", "Apartamentos", "Variación anual canon", 21.00, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "Aranjuez", "Casas", "Variación anual canon", 36.10, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "Belén", "Casas", "Variación anual canon", 27.88, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "El Poblado", "Casas", "Variación anual canon", 23.70, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "La América", "Casas", "Variación anual canon", 14.62, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    ("2023-05", "Castilla", "Casas", "Variación anual canon", 10.67, "% anual", "Oferta mercado", "La República / Consejo Inmobiliario (2023)"),
    # ECV / Medellín Cómo Vamos tenencia (p. 27)
    ("2004", "Medellín", "Total hogares", "Hogares en arriendo o subarriendo", 34.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2012", "Medellín", "Total hogares", "Hogares en arriendo o subarriendo", 35.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2018", "Medellín", "Total hogares", "Hogares en arriendo o subarriendo", 36.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "Medellín", "Total hogares", "Hogares en arriendo o subarriendo", 44.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "Santa Elena", "Corregimiento", "Hogares en arriendo o subarriendo", 58.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "Manrique", "Comuna 3", "Hogares en arriendo o subarriendo", 51.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "La Candelaria", "Comuna 10", "Hogares en arriendo o subarriendo", 50.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "Buenos Aires", "Comuna 9", "Hogares en arriendo o subarriendo", 47.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "Villa Hermosa", "Comuna 8", "Hogares en arriendo o subarriendo", 47.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    ("2024", "El Poblado", "Comuna 14", "Hogares en arriendo o subarriendo", 26.0, "% hogares", "Encuesta ECV", "Medellín Cómo Vamos (2025, p. 27)"),
    # La Lonja tamaño mercado AMVA (p. 6)
    ("2024", "Medellín", "Residencial", "Viviendas en arriendo", 311214, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
    ("2024", "Bello", "Residencial", "Viviendas en arriendo", 57071, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
    ("2024", "Itagüí", "Residencial", "Viviendas en arriendo", 42702, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
    ("2024", "Envigado", "Residencial", "Viviendas en arriendo", 27243, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
    ("2024", "Sabaneta", "Residencial", "Viviendas en arriendo", 13824, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
    ("2024", "Valle de Aburrá", "Residencial total", "Viviendas en arriendo", 491698, "Viviendas", "Censo/Mercado", "La Lonja (2024, p. 6)"),
]
df_canones = pd.DataFrame(
    canones_rows,
    columns=["Periodo", "Zona_Comuna", "Estrato_Segmento", "Indicador", "Valor", "Unidad", "Tipo_Dato", "Fuente"]
)
p4 = os.path.join(OUT_DIR, "04_canones_arriendo_y_tenencia_medellin.csv")
df_canones.to_csv(p4, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------------------------
# 5. AIRBNB, RNT, HOTELERÍA MEDELLÍN Y POT
# ------------------------------------------------------------------------------
airbnb_rows = [
    # ADR y ocupación Airbnb
    ("2020-2023", "El Poblado / zonas premium", "ADR promedio (inicio periodo)", 40, "USD/noche", "InvertirCasa citando AirDNA (2026)"),
    ("2020-2023", "El Poblado / zonas premium", "ADR promedio (pico 2023)", 105, "USD/noche", "InvertirCasa citando AirDNA (2026)"),
    ("2025-10", "Antioquia", "ADR promedio ponderado", 276700, "COP/noche", "Camacol Informe 124 citando AirDNA (dic 2025)"),
    ("2025-10", "Antioquia", "Ocupación promedio ponderada", 57.0, "%", "Camacol Informe 124 citando AirDNA (dic 2025)"),
    ("2025-10", "Antioquia", "Ingreso anual promedio por anuncio", 50500000, "COP/año", "Camacol Informe 124 citando AirDNA (dic 2025)"),
    ("2025-10", "Medellín", "Ingreso anual promedio por anuncio", 54900000, "COP/año", "Camacol Informe 124 citando AirDNA (dic 2025)"),
    ("2025-10", "Envigado", "Ingreso anual promedio por anuncio", 41000000, "COP/año", "Camacol Informe 124 citando AirDNA (dic 2025)"),
    ("2025", "Medellín (gestión profesional)", "ADR promedio anual", 210000, "COP/noche", "Renteo (Q1 2026)"),
    ("2025", "El Poblado (gestión profesional)", "ADR promedio anual", 320000, "COP/noche", "Renteo (Q1 2026)"),
    ("2025", "Ciudad del Río (gestión profesional)", "ADR promedio anual", 260000, "COP/noche", "Renteo (Q1 2026)"),
    ("2025", "Laureles (gestión profesional)", "ADR promedio anual", 240000, "COP/noche", "Renteo (Q1 2026)"),
    ("2025", "Envigado (gestión profesional)", "ADR promedio anual", 210000, "COP/noche", "Renteo (Q1 2026)"),
    ("2025", "Medellín (gestión profesional)", "Ocupación promedio anual", 72.0, "%", "Renteo (Q1 2026)"),
    ("2025", "El Poblado (gestión profesional)", "Ocupación promedio anual", 75.0, "%", "Renteo (Q1 2026)"),
    ("2025", "Laureles (gestión profesional)", "Ocupación promedio anual", 72.0, "%", "Renteo (Q1 2026)"),
    ("2025", "Medellín (gestión profesional)", "Ingreso mensual promedio por anuncio", 5200000, "COP/mes", "Renteo (Q1 2026)"),
    ("2025-09 a 2026-08", "Medellín", "ADR promedio", 174376, "COP/noche", "Airbtics (oct 2026)"),
    ("2025-09 a 2026-08", "Medellín", "Ocupación mediana", 54.0, "%", "Airbtics (oct 2026)"),
    ("2025-09 a 2026-08", "El Poblado", "ADR promedio", 291684, "COP/noche", "Airbtics (oct 2026)"),
    ("2025-09 a 2026-08", "El Poblado", "Ocupación mediana", 60.0, "%", "Airbtics (oct 2026)"),
    ("2025-11 a 2026-10", "Medellín", "ADR promedio", 362088, "COP/noche", "AirROI (oct 2026)"),
    ("2025-11 a 2026-10", "Medellín", "Ocupación promedio", 41.0, "%", "AirROI (oct 2026)"),
    ("2025-11 a 2026-10", "Medellín", "Ingreso mensual mediano", 3040000, "COP/mes", "AirROI (oct 2026)"),
    ("2026-07", "Medellín", "Ocupación estimada", 63.0, "%", "El Colombiano citando AirDNA (22 jul 2026)"),
    ("2026-07", "El Poblado", "Ocupación estimada", 67.0, "%", "El Colombiano citando AirDNA (22 jul 2026)"),
    # Ingresos agregados anfitriones
    ("2024", "Antioquia", "Ingresos brutos anfitriones Airbnb", 500000000000, "COP/año (>500 mil M)", "Valora Analitik (1 oct 2025)"),
    ("2025", "Medellín", "Ingresos brutos anfitriones Airbnb", 435000000000, "COP/año (>435 mil M)", "El Colombiano / Airbnb Newsroom (2026)"),
    ("2025", "Antioquia", "Ingresos brutos anfitriones Airbnb", 552000000000, "COP/año (>552 mil M)", "El Colombiano / Airbnb Newsroom (2026)"),
    # RNT y oferta
    ("2019", "Medellín", "Viviendas turísticas activas RNT", 521, "Establecimientos", "Alcaldía de Medellín (3 nov 2026)"),
    ("2024-04", "Medellín", "Alojamientos reportados en plataformas", 14000, "Unidades (>14 mil)", "La Silla Vacía / Alcaldía (7 abr 2024)"),
    ("2024-04", "El Poblado", "Alojamientos reportados en plataformas", 6000, "Unidades (~6 mil)", "La Silla Vacía / Alcaldía (7 abr 2024)"),
    ("2026-09", "Medellín", "Viviendas turísticas activas en plataforma oficial", 8643, "Establecimientos", "Concejo de Medellín (25 sep 2026)"),
    ("2026-09", "Medellín (baja mixtura)", "Viviendas turísticas RNT en zonas baja mixtura", 2927, "Establecimientos", "Concejo de Medellín / Andrés Tobón (2026)"),
    ("2026-10", "Medellín", "Viviendas turísticas activas RNT (corte oficial)", 8761, "Establecimientos", "Datos Abiertos RNT thwd-ivmp (oct 2026)"),
    ("2026-10", "Medellín", "Hoteles activos RNT (corte oficial)", 637, "Establecimientos", "Datos Abiertos RNT thwd-ivmp (oct 2026)"),
    # Hotelería Medellín (Cotelco / Alcaldía)
    ("2022", "Medellín", "Ocupación hotelera anual promedio", 77.0, "%", "Cotelco Antioquia / El Colombiano (26 ene 2023)"),
    ("2022-2023", "Medellín", "Ocupación hotelera pico máximo", 83.3, "%", "Alcaldía de Medellín (31 jul 2025)"),
    ("2024-05", "Medellín", "Ocupación hotelera mensual", 61.0, "%", "Cotelco Antioquia / Telemedellín (14 jun 2024)"),
    # POT Medellín
    ("2026-09", "Medellín", "Potencial constructivo vivienda turística POT", 179521, "Viviendas", "Alcaldía / DAP Medellín (24 sep 2026)"),
    ("2026-09", "Medellín", "Lotes con potencial para vivienda turística POT", 16232, "Lotes", "Alcaldía / DAP Medellín (24 sep 2026)"),
    ("2026-09", "Medellín", "Familias anfitrionas estimadas (gremio)", 4500, "Familias", "Asohost / Caracol Radio (2026)"),
]
df_airbnb = pd.DataFrame(
    airbnb_rows,
    columns=["Periodo", "Zona_Cobertura", "Indicador", "Valor", "Unidad", "Fuente"]
)
p5 = os.path.join(OUT_DIR, "05_airbnb_rnt_y_pot_medellin.csv")
df_airbnb.to_csv(p5, index=False, encoding="utf-8-sig")

# ------------------------------------------------------------------------------
# EXCEL MAESTRO (5 PESTAÑAS PARA SUBIR DIRECTO A GOOGLE SHEETS)
# ------------------------------------------------------------------------------
xlsx_path = os.path.join(OUT_DIR, "datos_investigacion_medellin_master.xlsx")
with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
    df_dane.to_excel(writer, sheet_name="01_DANE_IPC_Costos_ELIC", index=False)
    df_banrep.to_excel(writer, sheet_name="02_BanRep_Tasas", index=False)
    df_ema.to_excel(writer, sheet_name="03_DANE_EMA_Hoteles", index=False)
    df_canones.to_excel(writer, sheet_name="04_Canones_Tenencia", index=False)
    df_airbnb.to_excel(writer, sheet_name="05_Airbnb_RNT_POT", index=False)

print("Exportación completada:")
for p, d in [
    (p1, df_dane),
    (p2, df_banrep),
    (p3, df_ema),
    (p4, df_canones),
    (p5, df_airbnb),
]:
    print(f" - {os.path.basename(p)}: {len(d)} filas")
print(f" - {os.path.basename(xlsx_path)} (5 pestañas)")
