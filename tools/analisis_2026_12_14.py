"""Reproduce TODAS las cifras de docs/analisis/2026-12-15-junta-5-mercados.md.

Entrada: data/snapshots/2026-12-14/ (datos congelados, ver METADATA.json).
Salida:  docs/analisis/datos/2026-12-14/*.csv y resumen.json
Uso:     python tools/analisis_2026_12_14.py
"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "tools"))
import openmarket  # noqa: E402

SNAP = RAIZ / "data/snapshots/2026-12-14"
OUT = RAIZ / "docs/analisis/datos/2026-12-14"
OUT.mkdir(parents=True, exist_ok=True)
META = json.load(open(SNAP / "METADATA.json"))
CORTE = pd.Timestamp("2026-12-14")
UNIVERSO = [t for t in META["series"] if t != "UUP"]
SELECCION = ["SPY", "DX-Y.NYB", "TLT", "GLD", "BTC-USD"]
CAL = {t: ("24x7" if t in ("BTC-USD", "ETH-USD") else "bolsa_eeuu") for t in META["series"]}


def cargar(t, ajuste):
    d = pd.read_csv(SNAP / META["series"][t][ajuste]["archivo"], index_col=0, parse_dates=True)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        d, inf = openmarket.validar_ohlcv(d, permitir_precios_no_positivos=(t == "CL=F"))
    return d.loc[:CORTE], inf


def remuestrear(d, regla):
    r = d.resample(regla).agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna(subset=["Close"])
    return r[r.index <= d.index[-1]]  # elimina el periodo en curso (sin cerrar)


# ------------------------------------------------------------------ 1. tabla de régimen (18 activos)
filas, validacion = [], {}
for t in UNIVERSO:
    q, infq = cargar(t, "cotizado")
    a, _ = cargar(t, "ajustado")
    validacion[t] = infq
    c, ca = q.Close, a.Close
    ult = c.iloc[-1]
    filas.append({
        "ticker": t, "nombre": META["series"][t]["nombre"], "fecha": c.index[-1].date(), "ultimo_cotizado": ult,
        "max_cierre_cotizado": c.max(), "fecha_max_cierre": c.idxmax().date(), "max_intradia_cotizado": q.High.max(),
        "vs_max_cierre_pct": 100 * (ult / c.max() - 1), "vs_max_intradia_pct": 100 * (ult / q.High.max() - 1),
        "vs_sma200_cotizado_pct": 100 * (ult / c.rolling(200).mean().iloc[-1] - 1),
        "vs_sma200_ajustado_pct": 100 * (ca.iloc[-1] / ca.rolling(200).mean().iloc[-1] - 1),
        "ret_63_sesiones_ajustado_pct": 100 * (ca.iloc[-1] / ca.iloc[-64] - 1),
        "ret_252_sesiones_ajustado_pct": 100 * (ca.iloc[-1] / ca.iloc[-253] - 1),
        "vol_anual_1a_pct": 100 * ca.pct_change().tail(openmarket.PERIODOS_POR_ANIO[CAL[t]]).std() * np.sqrt(openmarket.PERIODOS_POR_ANIO[CAL[t]]),
        "calendario": CAL[t],
    })
regimen = pd.DataFrame(filas)
regimen.to_csv(OUT / "regimen_18_activos.csv", index=False, float_format="%.4f")

# ------------------------------------------------------------------ 2. correlaciones (3 años, días de bolsa EEUU)
cierres = {t: cargar(t, "ajustado")[0].Close for t in UNIVERSO}
dias = cargar("SPY", "ajustado")[0].index
dias = dias[dias > CORTE - pd.DateOffset(years=3)]
panel = pd.DataFrame({t: s.reindex(dias, method="ffill") for t, s in cierres.items()})
ret = panel.pct_change(fill_method=None).iloc[1:]
corr = ret.corr()
corr.round(3).to_csv(OUT / "correlaciones_3a.csv")
sel = corr.loc[SELECCION, SELECCION]
mask = ~np.eye(len(SELECCION), dtype=bool)

# ------------------------------------------------------------------ 3. niveles por mercado (cotizado)
niveles = {}
for t in SELECCION + ["UUP"]:
    q, _ = cargar(t, "cotizado")
    c = q.Close
    w, m = remuestrear(q, "W-FRI"), remuestrear(q, "ME")
    sw_w, sw_m = openmarket.swings_confirmados(w, 13), openmarket.swings_confirmados(m, 6)
    ult = c.iloc[-1]
    niveles[t] = {
        "ultimo": ult, "fecha": str(c.index[-1].date()),
        "ultima_semana_cerrada": str(w.index[-1].date()), "ultimo_mes_cerrado": str(m.index[-1].date()),
        "sma50": c.rolling(50).mean().iloc[-1], "sma100": c.rolling(100).mean().iloc[-1], "sma200": c.rolling(200).mean().iloc[-1],
        "ema21": openmarket.ema(c, 21).iloc[-1], "sma40_semanal": w.Close.rolling(40).mean().iloc[-1],
        "atr14_diario": openmarket.atr(q).iloc[-1], "atr14_semanal": openmarket.atr(w).iloc[-1],
        "rsi14_semanal": openmarket.rsi(w.Close).iloc[-1],
        "max_cierre": c.max(), "max_intradia": q.High.max(), "fecha_max": str(q.High.idxmax().date()),
        "swings_semanales_13_confirmados": [
            {"tipo": r.tipo, "fecha": str(r.fecha_extremo.date()), "precio": round(r.precio, 4), "confirmado": str(r.fecha_confirmacion.date())}
            for r in sw_w[sw_w.fecha_extremo >= w.index[-1] - pd.Timedelta(days=1500)].itertuples()],
        "provisionales_semanal_13": {k: [str(v[0].date()), round(v[1], 4)] for k, v in openmarket.extremos_provisionales(w, 13).items()},
    }
    # Fibonacci macro en escala LOG: último mínimo mensual confirmado (orden 6) antes del máximo → máximo intradía
    mins = sw_m[(sw_m.tipo == "minimo") & (sw_m.fecha_extremo < q.High.idxmax())]
    if len(mins):
        base = mins.iloc[-1]
        niveles[t]["fib_macro_log"] = {"desde": [str(base.fecha_extremo.date()), base.precio], "hasta": [niveles[t]["fecha_max"], q.High.max()],
                                       "niveles": {str(k): round(v, 4) for k, v in openmarket.fib_retrocesos(base.precio, q.High.max(), "log").items()}}

# ------------------------------------------------------------------ 4. planes: R con rango de entrada y salida estándar
# Regla del proyecto (docs/04 §0): R ponderado con fracciones IGUALES entre los objetivos del plan,
# calculado con la PEOR entrada del rango, debe ser >= 2. Además T1 debe quedar por encima (largo)
# o por debajo (corto) de TODA entrada posible.
N = niveles
PLANES = [
    {"id": "SPY-L", "vehiculo": "SPY", "lado": "largo", "gatillo": "cierre semanal > SMA200 diaria",
     "entrada": (round(N["SPY"]["sma200"], 2), 745.0), "stop": 685.0, "objetivos": [round(N["SPY"]["max_intradia"], 2)]},
    {"id": "SPY-C", "vehiculo": "SPY", "lado": "corto", "gatillo": "cierre semanal < 686,75 (mínimo provisional 20-nov)",
     "entrada": (675.0, 686.75), "stop": 712.0, "objetivos": [629.28]},
    {"id": "UUP-L", "vehiculo": "UUP", "lado": "largo", "gatillo": "retroceso a SMA50–EMA21 de UUP con vela de rechazo",
     "entrada": (round(N["UUP"]["sma50"], 2), round(N["UUP"]["ema21"], 2)), "stop": 28.10, "objetivos": [30.76]},
    {"id": "TLT-L", "vehiculo": "TLT", "lado": "largo", "gatillo": "retroceso a SMA50–EMA21 con vela de rechazo",
     "entrada": (round(N["TLT"]["sma50"], 2), round(N["TLT"]["ema21"], 2)), "stop": 76.0, "objetivos": [87.79, 90.86]},
    {"id": "GLD-L", "vehiculo": "GLD", "lado": "largo", "gatillo": "barrido bajo 313,96 y cierre semanal de vuelta por encima (spring)",
     "entrada": (313.96, 318.0), "stop": round(313.96 - N["GLD"]["atr14_semanal"], 2),
     "objetivos": [round(N["GLD"]["sma50"], 2), round(N["GLD"]["sma200"], 2), 429.42]},
    {"id": "BTC-A", "vehiculo": "BTC-USD", "lado": "largo", "gatillo": "zona actual 44.000–46.000 con vela de rechazo",
     "entrada": (44000.0, 46000.0), "stop": 39500.0, "objetivos": [round(N["BTC-USD"]["ema21"], 0), round(N["BTC-USD"]["sma50"], 0), 73750.07]},
    {"id": "BTC-B", "vehiculo": "BTC-USD", "lado": "largo", "gatillo": "cierre semanal > EMA21 diaria",
     "entrada": (round(N["BTC-USD"]["ema21"], 0), 54000.0), "stop": round(N["BTC-USD"]["ema21"] - N["BTC-USD"]["atr14_semanal"], 0),
     "objetivos": [round(N["BTC-USD"]["sma50"], 0), 73750.07]},
]
filas_plan = []
for p in PLANES:
    e_peor = p["entrada"][1] if p["lado"] == "largo" else p["entrada"][0]
    e_mejor = p["entrada"][0] if p["lado"] == "largo" else p["entrada"][1]
    fr = [1 / len(p["objetivos"])] * len(p["objetivos"])
    r_obj = [(round(openmarket.r_multiplo(e_peor, p["stop"], o, p["lado"]), 2), round(openmarket.r_multiplo(e_mejor, p["stop"], o, p["lado"]), 2)) for o in p["objetivos"]]
    rp_peor = openmarket.r_ponderado(e_peor, p["stop"], p["objetivos"], fr, p["lado"])
    rp_mejor = openmarket.r_ponderado(e_mejor, p["stop"], p["objetivos"], fr, p["lado"])
    t1_ok = all(openmarket.r_multiplo(e, p["stop"], p["objetivos"][0], p["lado"]) > 0 for e in p["entrada"])
    riesgo_pct = abs(e_peor - p["stop"]) / e_peor * 100
    filas_plan.append({**{k: p[k] for k in ("id", "vehiculo", "lado", "gatillo", "stop")},
                       "entrada_rango": f"{p['entrada'][0]}–{p['entrada'][1]}", "objetivos": p["objetivos"],
                       "R_por_objetivo_peor_mejor": r_obj, "R_ponderado_peor": round(rp_peor, 2), "R_ponderado_mejor": round(rp_mejor, 2),
                       "riesgo_por_unidad_pct_peor": round(riesgo_pct, 2), "T1_valido": t1_ok,
                       "pasa_regla": bool(t1_ok and rp_peor >= 2)})
planes = pd.DataFrame(filas_plan)
planes.to_csv(OUT / "planes_rr.csv", index=False)

resumen = {"corte": str(CORTE.date()), "metadata": META["descargado_utc"], "proveedor": META["proveedor"],
           "correlacion_media_seleccion": float(sel.values[mask].mean()), "correlaciones_seleccion": sel.round(3).to_dict(),
           "niveles": niveles, "planes": filas_plan, "validacion_datos": validacion}
json.dump(resumen, open(OUT / "resumen.json", "w"), indent=1, ensure_ascii=False, default=lambda o: float(o) if isinstance(o, (np.floating, np.integer)) else str(o))

pd.set_option("display.width", 250)
print(regimen[["ticker", "ultimo_cotizado", "vs_max_cierre_pct", "vs_max_intradia_pct", "vs_sma200_cotizado_pct", "vs_sma200_ajustado_pct",
               "ret_63_sesiones_ajustado_pct", "ret_252_sesiones_ajustado_pct", "vol_anual_1a_pct"]].round(2).to_string(index=False))
print("\nCorrelación media de la selección:", round(float(sel.values[mask].mean()), 3))
print(sel.round(2).to_string())
print(planes[["id", "entrada_rango", "stop", "objetivos", "R_por_objetivo_peor_mejor", "R_ponderado_peor", "R_ponderado_mejor", "riesgo_por_unidad_pct_peor", "T1_valido", "pasa_regla"]].to_string(index=False))
for t in SELECCION + ["UUP"]:
    n = niveles[t]
    print(t, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in n.items() if k not in ("swings_semanales_13_confirmados",)})
