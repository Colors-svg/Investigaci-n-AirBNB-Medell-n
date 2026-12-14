"""Procesamiento de series oficiales del DANE (IPC, ICCV/ICOCED, ELIC) 2021-2024."""

import os
import openpyxl
import xlrd
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

BASE_DIR = r"d:\Feria investigación\datos_investigacion"
RAW_DIR = os.path.join(BASE_DIR, "raw")
IPC_DIR = os.path.join(RAW_DIR, "ipc_mensual")

MONTHS_ES = [
    "ene", "feb", "mar", "abr", "may", "jun",
    "jul", "ago", "sep", "oct", "nov", "dic"
]
MONTHS_FULL_ES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12
}

records = []


def add_rec(fecha, ciudad, indicador, valor, unidad):
    if valor is None or valor == "" or valor == "-":
        return
    try:
        val = float(valor)
    except (TypeError, ValueError):
        return
    records.append({
        "Fecha": fecha,
        "Ciudad": ciudad,
        "Indicador": indicador,
        "Valor": round(val, 4),
        "Unidad": unidad
    })


# ==============================================================================
# 1. IPC MENSUAL (2021-2024)
# ==============================================================================
print("Procesando IPC 2021-2024...")
for yr in [2021, 2022, 2023, 2024]:
    for m_idx, m_es in enumerate(MONTHS_ES, start=1):
        fecha = f"{yr}-{m_idx:02d}-01"
        fpath = os.path.join(IPC_DIR, f"{yr}_{m_es}.xlsx")
        wb = openpyxl.load_workbook(fpath, read_only=True, data_only=True)

        # --- Hoja 6: Variación anual por ciudades y divisiones ---
        ws6 = wb["6"]
        rows6 = list(ws6.iter_rows(values_only=True))
        header6 = None
        for idx_r, r in enumerate(rows6[:12]):
            if r and r[0] and str(r[0]).strip().lower() in ("ciudades", "ciudad"):
                header6 = [str(c).strip() if c is not None else "" for c in r]
                start_row6 = idx_r + 1
                break
        if header6:
            col_map = {}
            for idx, cname in enumerate(header6):
                cl = cname.lower()
                if "alojamiento" in cl:
                    col_map["IPC_Div_Alojamiento_VarAnual"] = idx
                elif "restaurantes" in cl:
                    col_map["IPC_Div_Restaurantes_Hoteles_VarAnual"] = idx
                elif cl == "total":
                    col_map["IPC_Total_VarAnual"] = idx

            for r in rows6[start_row6:]:
                if not r or not r[0]:
                    continue
                city_raw = str(r[0]).strip()
                cl = city_raw.lower()
                if cl == "total ipc":
                    city_norm = "Total Nacional"
                elif "medell" in cl:
                    city_norm = "Medellín"
                elif "bogot" in cl:
                    city_norm = "Bogotá, D.C."
                else:
                    continue
                for ind, cidx in col_map.items():
                    add_rec(fecha, city_norm, ind, r[cidx], "Variación anual (%)")

        # --- Hoja 8: Subclases (Total Nacional) ---
        ws8 = wb["8"]
        for r in ws8.iter_rows(values_only=True):
            if not r or not r[0]:
                continue
            code = str(r[0]).strip()
            # r[2]=Índice, r[3]=Mensual, r[4]=Año corrido, r[5]=Anual
            if code == "04130100":
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Arriendo_Efectivo_Indice", r[2], "Índice (dic 2018=100)")
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Arriendo_Efectivo_VarAnual", r[5], "Variación anual (%)")
            elif code == "04230100":
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Arriendo_Imputado_VarAnual", r[5], "Variación anual (%)")
            elif code == "11210100":
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Hoteles_Alojamiento_Indice", r[2], "Índice (dic 2018=100)")
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Hoteles_Alojamiento_VarAnual", r[5], "Variación anual (%)")
            elif code == "11110100":
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Comidas_Mesa_Autoservicio_Indice", r[2], "Índice (dic 2018=100)")
                add_rec(fecha, "Total Nacional", "IPC_Subclase_Comidas_Mesa_Autoservicio_VarAnual", r[5], "Variación anual (%)")

        wb.close()


# ==============================================================================
# 2. ICCV 2021 (.xls)
# ==============================================================================
print("Procesando ICCV 2021...")
book_c = xlrd.open_workbook(os.path.join(RAW_DIR, "anexo-iccv-variacion-anual-ciudades-dic21.xls"))
sh_c = book_c.sheet_by_index(0)
in_2021 = False
for r in range(sh_c.nrows):
    c0 = str(sh_c.cell_value(r, 0)).strip()
    if "variaciones anuales 2021" in c0.lower():
        in_2021 = True
        continue
    if in_2021:
        if c0.lower().startswith("fuente"):
            break
        if c0.lower() in ("total iccv", "medellín"):
            city = "Total Nacional" if "total" in c0.lower() else "Medellín"
            for m_idx in range(1, 13):
                val = sh_c.cell_value(r, m_idx)
                add_rec(f"2021-{m_idx:02d}-01", city, "ICCV_Total_VarAnual", val, "Variación anual (%)")

book_g = xlrd.open_workbook(os.path.join(RAW_DIR, "anexo-iccv-variacion-anual-grupos-de-costos-dic21.xls"))
sh_g = book_g.sheet_by_index(0)
in_2021 = False
for r in range(sh_g.nrows):
    c0 = str(sh_g.cell_value(r, 0)).strip()
    if "variaciones anuales 2021" in c0.lower():
        in_2021 = True
        continue
    if in_2021:
        if c0.lower().startswith("fuente"):
            break
        if c0.lower() in ("materiales", "mano de obra", "maquinaria y equipo"):
            ind = f"ICCV_{c0.replace(' ', '_')}_VarAnual"
            for m_idx in range(1, 13):
                val = sh_g.cell_value(r, m_idx)
                add_rec(f"2021-{m_idx:02d}-01", "Total Nacional", ind, val, "Variación anual (%)")


# ==============================================================================
# 3. ICOCED 2022-2024 (anex-ICOCED-oct2026.xlsx)
# ==============================================================================
print("Procesando ICOCED 2022-2024...")
wb_ico = openpyxl.load_workbook(os.path.join(RAW_DIR, "anex-ICOCED-oct2026.xlsx"), read_only=True, data_only=True)

# Anexo 1: Total Nacional (cols 2..5) & Valle del Aburrá (cols 6..9)
ws_a1 = wb_ico["Anexo 1"]
cur_yr = None
for r in ws_a1.iter_rows(values_only=True):
    if r[0] is not None and str(r[0]).strip().isdigit():
        cur_yr = int(str(r[0]).strip())
    if cur_yr not in (2022, 2023, 2024):
        continue
    m_str = str(r[1] or "").strip().lower()
    if m_str not in MONTHS_FULL_ES:
        continue
    m_num = MONTHS_FULL_ES[m_str]
    fecha = f"{cur_yr}-{m_num:02d}-01"
    # Total Nacional
    add_rec(fecha, "Total Nacional", "ICOCED_Total_Indice", r[2], "Índice (dic 2021=100)")
    add_rec(fecha, "Total Nacional", "ICOCED_Total_VarAnual", r[5], "Variación anual (%)")
    # Valle del Aburrá
    add_rec(fecha, "Valle del Aburrá", "ICOCED_Total_Indice", r[6], "Índice (dic 2021=100)")
    add_rec(fecha, "Valle del Aburrá", "ICOCED_Total_VarAnual", r[9], "Variación anual (%)")

# Anexo 7.2: Insumos clave en Valle de Aburra AM
ws_a72 = wb_ico["Anexo 7.2"]
rows72 = list(ws_a72.iter_rows(values_only=True))
# Build column map from rows 6, 7, 8, 9 (0-indexed: 5, 6, 7, 8)
yr_row = rows72[5]
mo_row = rows72[6]
sub_row = rows72[8]
col_72 = []
cur_y = None
cur_m = None
for c_idx in range(5, len(sub_row)):
    if yr_row[c_idx] is not None and str(yr_row[c_idx]).strip().isdigit():
        cur_y = int(str(yr_row[c_idx]).strip())
    if mo_row[c_idx] is not None and str(mo_row[c_idx]).strip().lower() in MONTHS_FULL_ES:
        cur_m = MONTHS_FULL_ES[str(mo_row[c_idx]).strip().lower()]
    sub_lbl = str(sub_row[c_idx] or "").strip().lower()
    if cur_y in (2022, 2023, 2024) and cur_m and ("anual" in sub_lbl or sub_lbl == ""):
        # Check row 7 (0-indexed 7) for "Número índice"
        hdr7 = str(rows72[7][c_idx] or "").strip().lower()
        if "índice" in hdr7 or "indice" in hdr7:
            col_72.append((c_idx, f"{cur_y}-{cur_m:02d}-01", "Indice"))
        elif "anual" in sub_lbl:
            col_72.append((c_idx, f"{cur_y}-{cur_m:02d}-01", "VarAnual"))

TARGET_INSUMOS = {
    "Acero corrugado": "ICOCED_Acero_Corrugado",
    "Acero": "ICOCED_Acero",
    "Cemento": "ICOCED_Cemento",
    "Equipos de energía e iluminación": "ICOCED_Equipos_Energia",
    "Transporte de materiales sólidos": "ICOCED_Transporte_Solidos"
}
for r in rows72[9:]:
    dom = str(r[1] or "").strip()
    ins = str(r[3] or "").strip()
    if "aburra" in dom.lower() and ins in TARGET_INSUMOS:
        base_ind = TARGET_INSUMOS[ins]
        for c_idx, fecha, kind in col_72:
            if c_idx < len(r):
                unit = "Índice (dic 2021=100)" if kind == "Indice" else "Variación anual (%)"
                add_rec(fecha, "Valle del Aburrá", f"{base_ind}_{kind}", r[c_idx], unit)

wb_ico.close()


# ==============================================================================
# 4. ELIC 2021-2024 (anex-ELIC-SerieTipoBaseMun-sep2026.xlsx)
# ==============================================================================
print("Procesando ELIC 2021-2024...")
MUNI_MAP = {
    "001": "Medellín",
    "088": "Bello",
    "266": "Envigado",
    "360": "Itagüí",
    "631": "Sabaneta"
}
wb_el = openpyxl.load_workbook(os.path.join(RAW_DIR, "anex-ELIC-SerieTipoBaseMun-sep2026.xlsx"), read_only=True, data_only=True)
ws_el = wb_el["elic"]
elic_agg = {}  # (fecha, muni) -> [area, unidades]

for i, r in enumerate(ws_el.iter_rows(values_only=True)):
    if i == 0:
        continue
    try:
        yr = int(r[0])
    except (TypeError, ValueError):
        continue
    if yr not in (2021, 2022, 2023, 2024):
        continue
    depto = str(r[2]).zfill(2)
    muni = str(r[3]).zfill(3)
    destino = str(r[7]).strip()
    if depto != "05" or muni not in MUNI_MAP or destino != "1":
        continue
    mo = int(r[1])
    fecha = f"{yr}-{mo:02d}-01"
    area = float(r[11] or 0)
    unid = float(r[12] or 0)
    for m_name in (MUNI_MAP[muni], "AMVA (5 municipios)"):
        k = (fecha, m_name)
        if k not in elic_agg:
            elic_agg[k] = [0.0, 0.0]
        elic_agg[k][0] += area
        elic_agg[k][1] += unid

wb_el.close()

for (fecha, m_name), (area, unid) in sorted(elic_agg.items()):
    add_rec(fecha, m_name, "ELIC_Area_Vivienda", area, "m² licenciados")
    add_rec(fecha, m_name, "ELIC_Unidades_Vivienda", unid, "Unidades de vivienda")


# ==============================================================================
# 5. EXPORTAR CSV LIMPIO
# ==============================================================================
df = pd.DataFrame(records)
df["Fecha_dt"] = pd.to_datetime(df["Fecha"])
df = df.sort_values(["Indicador", "Ciudad", "Fecha_dt"]).drop(columns=["Fecha_dt"])
csv_path = os.path.join(BASE_DIR, "series_dane_limpias.csv")
df.to_csv(csv_path, index=False, encoding="utf-8-sig")
print(f"CSV exportado: {csv_path} ({len(df)} filas)")


# ==============================================================================
# 6. GRÁFICOS PNG
# ==============================================================================
plt.rcParams.update({
    "font.sans-serif": "DejaVu Sans",
    "axes.edgecolor": "#CCCCCC",
    "axes.linewidth": 0.8,
    "grid.color": "#E6E6E6",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6
})

df["Fecha_dt"] = pd.to_datetime(df["Fecha"])

# --- Gráfico 1: Arriendos y Alojamiento Medellín vs Bogotá ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8.5), sharex=True)

for city, col, ls in [
    ("Medellín", "#D62728", "-"),
    ("Bogotá, D.C.", "#1F77B4", "-"),
    ("Total Nacional", "#555555", "--")
]:
    sub = df[(df["Ciudad"] == city) & (df["Indicador"] == "IPC_Div_Alojamiento_VarAnual")]
    ax1.plot(sub["Fecha_dt"], sub["Valor"], label=f"Alojamiento y Servicios ({city})", color=col, linestyle=ls, linewidth=2.0)

ax1.set_title("A. IPC División 04 (Alojamiento, Agua, Electricidad y Gas): Medellín vs. Bogotá D.C. (2021–2024)", fontsize=11, fontweight="bold", pad=8)
ax1.set_ylabel("Variación anual (%)")
ax1.grid(True)
ax1.legend(loc="upper left", fontsize=8.5, frameon=True)

# Panel B: IPC Subclase Arriendo Efectivo Nacional vs IPC Total Medellín/Bogotá
sub_arr = df[(df["Ciudad"] == "Total Nacional") & (df["Indicador"] == "IPC_Subclase_Arriendo_Efectivo_VarAnual")]
sub_med = df[(df["Ciudad"] == "Medellín") & (df["Indicador"] == "IPC_Total_VarAnual")]
sub_bog = df[(df["Ciudad"] == "Bogotá, D.C.") & (df["Indicador"] == "IPC_Total_VarAnual")]

ax2.plot(sub_arr["Fecha_dt"], sub_arr["Valor"], label="Arriendo Efectivo (Subclase 04130100, Total Nacional)", color="#2CA02C", linewidth=2.2)
ax2.plot(sub_med["Fecha_dt"], sub_med["Valor"], label="IPC Total (Medellín)", color="#D62728", linestyle=":", linewidth=1.8)
ax2.plot(sub_bog["Fecha_dt"], sub_bog["Valor"], label="IPC Total (Bogotá, D.C.)", color="#1F77B4", linestyle=":", linewidth=1.8)

ax2.set_title("B. Subclase Arriendo Efectivo (Nacional) frente a Inflación General (IPC Total) por Ciudad", fontsize=11, fontweight="bold", pad=8)
ax2.set_ylabel("Variación anual (%)")
ax2.set_xlabel("Fecha (mensual, 2021–2024)")
ax2.grid(True)
ax2.legend(loc="upper left", fontsize=8.5, frameon=True)
ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))

fig.suptitle("Dinámica de Costos de Alojamiento y Arriendos (DANE – IPC, 2021–2024)", fontsize=13, fontweight="bold", y=0.98)
fig.text(0.01, 0.01, "Fuente: DANE (Anexos mensuales IPC 2021–2024). Nota: DANE reporta subclases a nivel Total Nacional y ciudades por división COICOP.", fontsize=8, color="#555555")
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
g1_path = os.path.join(BASE_DIR, "grafico_arriendos_med_vs_bog.png")
plt.savefig(g1_path, dpi=180)
plt.close()
print(f"Gráfico 1 guardado: {g1_path}")

# --- Gráfico 2: Proxies de Demanda Turística y Oferta/Costos en Medellín ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8.5))

for ind, lbl, col in [
    ("IPC_Div_Restaurantes_Hoteles_VarAnual", "Restaurantes y Hoteles (Medellín)", "#FF7F0E"),
    ("IPC_Div_Alojamiento_VarAnual", "Alojamiento y Servicios (Medellín)", "#D62728"),
    ("IPC_Total_VarAnual", "IPC Total (Medellín)", "#333333")
]:
    sub = df[(df["Ciudad"] == "Medellín") & (df["Indicador"] == ind)]
    ax1.plot(sub["Fecha_dt"], sub["Valor"], label=lbl, color=col, linewidth=2.0)

ax1.set_title("A. Presión de Precios en Medellín: Restaurantes/Hoteles vs. Alojamiento e IPC Total (2021–2024)", fontsize=11, fontweight="bold", pad=8)
ax1.set_ylabel("Variación anual (%)")
ax1.grid(True)
ax1.legend(loc="upper left", fontsize=8.5, frameon=True)
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))

# Panel B: ELIC Licencias anuales de vivienda (m2) en Medellín vs AMVA (5 municipios)
el_sub = df[df["Indicador"] == "ELIC_Area_Vivienda"].copy()
el_sub["Año"] = el_sub["Fecha_dt"].dt.year
el_yr = el_sub.groupby(["Año", "Ciudad"])["Valor"].sum().unstack()

years = [2021, 2022, 2023, 2024]
x = range(len(years))
w = 0.35
med_vals = [el_yr.loc[y, "Medellín"] / 1000.0 for y in years]
amva_vals = [el_yr.loc[y, "AMVA (5 municipios)"] / 1000.0 for y in years]

b1 = ax2.bar([i - w/2 for i in x], med_vals, width=w, label="Medellín", color="#1F77B4")
b2 = ax2.bar([i + w/2 for i in x], amva_vals, width=w, label="AMVA (5 municipios: Med, Bello, Env, Itag, Sab)", color="#9467BD")

for bar in list(b1) + list(b2):
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, h + 20, f"{h:,.0f}k", ha="center", va="bottom", fontsize=8.5)

ax2.set_title("B. Oferta Potencial de Vivienda Nueva: Área Licenciada Anual (ELIC, miles de m², 2021–2024)", fontsize=11, fontweight="bold", pad=8)
ax2.set_xticks(list(x))
ax2.set_xticklabels([str(y) for y in years])
ax2.set_ylabel("Miles de m² licenciados (Vivienda)")
ax2.grid(True, axis="y")
ax2.legend(loc="upper right", fontsize=8.5, frameon=True)

fig.suptitle("Indicadores Proxy de Demanda Turística y Oferta Habitacional en Medellín (DANE, 2021–2024)", fontsize=13, fontweight="bold", y=0.98)
fig.text(0.01, 0.01, "Fuente: DANE (IPC Anexos 2021–2024; ELIC Serie Histórica por Municipio sep-2026).", fontsize=8, color="#555555")
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
g2_path = os.path.join(BASE_DIR, "grafico_proxy_medellin.png")
plt.savefig(g2_path, dpi=180)
plt.close()
print(f"Gráfico 2 guardado: {g2_path}")
