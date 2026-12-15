"""Basis Charts Trade · utilidades de análisis (fuente canónica de los ejemplos de docs/03).

Estado: código educativo con pruebas automáticas de casos de borde (tests/test_bct.py).
No es una herramienta de ejecución de órdenes ni garantiza resultados.

Convenciones obligatorias
- Toda serie declara su ajuste: "ajustado" (dividendos/splits, para RENDIMIENTOS) o
  "cotizado" (precios negociados, para NIVELES, STOPS y ÓRDENES).
- Los extremos (swings) solo se consideran confirmados cuando han cerrado las `orden` barras
  posteriores; cada swing lleva su fecha de confirmación.
- Los ratios R se calculan con el signo del lado (largo/corto); un objetivo por debajo de la
  entrada en un largo da R negativo, nunca se oculta.
"""
from __future__ import annotations

import math
import warnings
from dataclasses import dataclass

import numpy as np
import pandas as pd

AJUSTES = ("ajustado", "cotizado")
PERIODOS_POR_ANIO = {"bolsa_eeuu": 252, "24x7": 365, "semanal": 52, "mensual": 12}


# --------------------------------------------------------------------------- datos
def validar_ohlcv(df: pd.DataFrame, permitir_precios_no_positivos: bool = False) -> tuple[pd.DataFrame, dict]:
    """Valida y limpia OHLCV. Devuelve (df_limpio, informe). Nunca silencia lo que elimina."""
    if df is None or len(df) == 0:
        raise ValueError("Serie vacía: no hay datos que analizar.")
    faltan = {"Open", "High", "Low", "Close", "Volume"} - set(df.columns)
    if faltan:
        raise ValueError(f"Faltan columnas: {sorted(faltan)}")
    d = df[["Open", "High", "Low", "Close", "Volume"]].copy()
    inf = {"filas_entrada": len(d)}
    if not d.index.is_monotonic_increasing:
        d = d.sort_index()
        inf["reordenada"] = True
    dup = d.index.duplicated()
    inf["duplicadas_eliminadas"] = int(dup.sum())
    d = d[~dup]
    nan_ohlc = d[["Open", "High", "Low", "Close"]].isna().any(axis=1)
    inf["filas_nan_ohlc_eliminadas"] = int(nan_ohlc.sum())
    d = d[~nan_ohlc]
    inf["volumen_nan_puesto_a_0"] = int(d.Volume.isna().sum())
    d["Volume"] = d.Volume.fillna(0)
    if not permitir_precios_no_positivos:
        np_ = (d[["Open", "High", "Low", "Close"]] <= 0).any(axis=1)
        inf["filas_precio_no_positivo_eliminadas"] = int(np_.sum())
        d = d[~np_]
    imposible = (d.High < d[["Open", "Close", "Low"]].max(axis=1) - 1e-9) | (d.Low > d[["Open", "Close", "High"]].min(axis=1) + 1e-9)
    inf["filas_ohlc_imposibles_eliminadas"] = int(imposible.sum())
    d = d[~imposible]
    neg = d.Volume < 0
    inf["filas_volumen_negativo_eliminadas"] = int(neg.sum())
    d = d[~neg]
    inf["filas_salida"] = len(d)
    inf["tasa_eliminadas"] = 1 - len(d) / inf["filas_entrada"]
    if len(d) == 0:
        raise ValueError(f"Tras validar no queda ninguna fila: {inf}")
    if inf["tasa_eliminadas"] > 0.01:
        warnings.warn(f"Se eliminó más del 1 % de las barras: {inf}")
    return d, inf


def descargar(ticker: str, ajuste: str, inicio: str = "1900-01-01", fin: str | None = None, intervalo: str = "1d"):
    """Descarga con yfinance (fuente no oficial). `ajuste` es obligatorio: 'ajustado' o 'cotizado'.
    `fin` es exclusivo. Devuelve (df_validado, informe)."""
    if ajuste not in AJUSTES:
        raise ValueError(f"ajuste debe ser uno de {AJUSTES}")
    import yfinance as yf  # import diferido: el resto del módulo no depende de la red

    df = yf.download(ticker, start=inicio, end=fin, interval=intervalo,
                     auto_adjust=(ajuste == "ajustado"), actions=False, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        if len(set(df.columns.get_level_values(1))) != 1:
            raise ValueError("Se esperaba un único ticker.")
        df.columns = df.columns.get_level_values(0)
    d, inf = validar_ohlcv(df)
    inf.update(ticker=ticker, ajuste=ajuste, inicio=inicio, fin=fin, intervalo=intervalo)
    return d, inf


# --------------------------------------------------------------------------- indicadores
def sma(s: pd.Series, n: int) -> pd.Series:
    return s.rolling(n).mean()


def ema(s: pd.Series, n: int) -> pd.Series:
    return s.ewm(span=n, adjust=False).mean()


def rsi(close: pd.Series, n: int = 14, calentamiento: int | None = None) -> pd.Series:
    """RSI de Wilder. Política explícita:
    - Primeras `calentamiento` barras (por defecto 3·n, regla de este proyecto): NaN = 'sin señal'.
    - Tramo plano (subidas y bajadas medias = 0): 50.
    - Solo subidas (bajadas medias = 0): 100. Solo bajadas: 0."""
    calentamiento = 3 * n if calentamiento is None else calentamiento
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d).clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    out = pd.Series(np.nan, index=close.index, dtype=float)
    ambos0 = (up == 0) & (dn == 0)
    solo_up = (dn == 0) & (up > 0)
    normal = dn > 0
    out[normal] = 100 - 100 / (1 + up[normal] / dn[normal])
    out[solo_up] = 100.0
    out[ambos0] = 50.0
    out.iloc[:calentamiento] = np.nan
    return out


def atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    pc = df.Close.shift()
    tr = pd.concat([df.High - df.Low, (df.High - pc).abs(), (df.Low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def macd(close: pd.Series, a: int = 12, b: int = 26, c: int = 9):
    linea = ema(close, a) - ema(close, b)
    senal = ema(linea, c)
    return linea, senal, linea - senal


def bollinger(close: pd.Series, n: int = 20, k: float = 2):
    m, s = close.rolling(n).mean(), close.rolling(n).std()
    return m - k * s, m, m + k * s


def vwap_anclado(df: pd.DataFrame, desde) -> pd.Series:
    """VWAP anclado (precio típico). Error si el ancla no está en la serie.
    Donde el volumen acumulado es 0 el valor es NaN (indefinido), nunca un nivel inventado."""
    desde = pd.Timestamp(desde)
    if desde < df.index[0] or desde > df.index[-1]:
        raise ValueError("El ancla está fuera del rango de la serie.")
    d = df.loc[desde:]
    tp = (d.High + d.Low + d.Close) / 3
    vol = d.Volume.cumsum()
    v = (tp * d.Volume).cumsum() / vol.replace(0, np.nan)
    if v.isna().all():
        warnings.warn("Volumen acumulado 0 en todo el tramo: VWAP indefinido.")
    return v


def perfil_aproximado_precio_tipico(df: pd.DataFrame, bins: int = 50, va: float = 0.70) -> dict:
    """APROXIMACIÓN, no Volume Profile real: asigna TODO el volumen de cada barra a su precio
    típico (H+L+C)/3, porque OHLCV no dice a qué precios se negoció. Sus niveles NO son volumen
    ejecutado a ese precio y no deben usarse como soporte preciso. Para un VP real hacen falta
    operaciones precio-volumen o barras intradía finas."""
    if len(df) < 20:
        raise ValueError("Se necesitan al menos 20 barras.")
    if (df.Volume <= 0).all() or df.Volume.sum() <= 0:
        raise ValueError("Volumen total no positivo: no se puede construir el perfil.")
    p = (df.High + df.Low + df.Close) / 3
    h, e = np.histogram(p, bins=bins, weights=df.Volume)
    i = int(h.argmax())
    lo = hi = i
    acc, tot = h[i], h.sum()
    while acc < va * tot and (lo > 0 or hi < len(h) - 1):
        s = h[hi + 1] if hi < len(h) - 1 else -1
        b = h[lo - 1] if lo > 0 else -1
        if s >= b:
            hi += 1; acc += h[hi]
        else:
            lo -= 1; acc += h[lo]
    return {"metodo": "perfil aproximado por precio típico diario", "bins": bins, "va": va,
            "poc_bin": (e[i], e[i + 1]), "val_borde_inferior": e[lo], "vah_borde_superior": e[hi + 1],
            "hist": pd.Series(h, index=(e[:-1] + e[1:]) / 2)}


# --------------------------------------------------------------------------- estructura
def swings_confirmados(df: pd.DataFrame, orden: int) -> pd.DataFrame:
    """Swings causales: un mínimo/máximo en i se confirma al cierre de i+orden.
    Las últimas `orden` barras nunca producen swings confirmados."""
    n = len(df)
    lows, highs = df.Low.values, df.High.values
    filas = []
    for i in range(orden, n - orden):
        ventana_l = lows[i - orden:i + orden + 1]
        ventana_h = highs[i - orden:i + orden + 1]
        if lows[i] == ventana_l.min():
            filas.append(("minimo", df.index[i], lows[i], df.index[i + orden]))
        if highs[i] == ventana_h.max():
            filas.append(("maximo", df.index[i], highs[i], df.index[i + orden]))
    return pd.DataFrame(filas, columns=["tipo", "fecha_extremo", "precio", "fecha_confirmacion"])


def extremos_provisionales(df: pd.DataFrame, orden: int) -> dict:
    """Mínimo y máximo de las últimas `orden` barras: candidatos SIN confirmar."""
    t = df.iloc[-orden:]
    return {"minimo_provisional": (t.Low.idxmin(), t.Low.min()), "maximo_provisional": (t.High.idxmax(), t.High.max())}


def dobles_suelos(df: pd.DataFrame, orden: int = 5, tol_atr: float = 1.0, min_barras: int = 15,
                  rebote_min_atr: float = 2.0) -> pd.DataFrame:
    """Pares de mínimos CONFIRMADOS a ±tol_atr·ATR, separados >= min_barras y con rebote entre
    ellos >= rebote_min_atr·ATR. Estado 'candidato' hasta un cierre por encima del cuello posterior
    a la confirmación del 2.º mínimo; entonces 'confirmado' con su fecha de señal."""
    sw = swings_confirmados(df, orden)
    mins = sw[sw.tipo == "minimo"].reset_index(drop=True)
    a = atr(df).bfill()
    res = []
    for k in range(len(mins) - 1):
        t1, p1 = mins.fecha_extremo[k], mins.precio[k]
        t2, p2, c2 = mins.fecha_extremo[k + 1], mins.precio[k + 1], mins.fecha_confirmacion[k + 1]
        if df.index.get_loc(t2) - df.index.get_loc(t1) < min_barras:
            continue
        if abs(p1 - p2) > tol_atr * a[t2]:
            continue
        cuello = df.High[t1:t2].max()
        if cuello - max(p1, p2) < rebote_min_atr * a[t2]:
            continue
        posterior = df.loc[c2:]
        rupt = posterior.index[posterior.Close > cuello]
        res.append({"t1": t1, "t2": t2, "confirmacion_t2": c2, "cuello": cuello,
                    "estado": "confirmado" if len(rupt) else "candidato",
                    "fecha_senal": rupt[0] if len(rupt) else pd.NaT})
    return pd.DataFrame(res)


# --------------------------------------------------------------------------- Fibonacci
FIB_RET = (0.236, 0.382, 0.5, 0.618, 0.705, 0.786)
FIB_EXT = (1.0, 1.272, 1.414, 1.618, 2.0, 2.618, 3.618, 4.236)


def _interp(a: float, b: float, x: float, escala: str) -> float:
    if escala == "lineal":
        return a + x * (b - a)
    if escala == "log":
        if a <= 0 or b <= 0:
            raise ValueError("Escala log requiere precios positivos.")
        return math.exp(math.log(a) + x * (math.log(b) - math.log(a)))
    raise ValueError("escala debe ser 'lineal' o 'log'")


def fib_retrocesos(minimo: float, maximo: float, escala: str, direccion: str = "alcista") -> dict:
    """Retrocesos de un impulso. Alcista (mínimo→máximo): nivel 0 = máximo, 1 = mínimo.
    Bajista (máximo→mínimo): nivel 0 = mínimo, 1 = máximo. `escala` obligatoria."""
    if direccion == "alcista":
        return {x: _interp(maximo, minimo, x, escala) for x in FIB_RET}
    if direccion == "bajista":
        return {x: _interp(minimo, maximo, x, escala) for x in FIB_RET}
    raise ValueError("direccion debe ser 'alcista' o 'bajista'")


def fib_extensiones(minimo: float, maximo: float, escala: str, direccion: str = "alcista") -> dict:
    """Extensiones del mismo impulso medidas desde su origen (1,0 = el extremo final)."""
    if direccion == "alcista":
        return {x: _interp(minimo, maximo, x, escala) for x in FIB_EXT}
    return {x: _interp(maximo, minimo, x, escala) for x in FIB_EXT}


def fib_abc(a: float, b: float, c: float, escala: str) -> dict:
    """Proyección AB=CD desde C."""
    if escala == "lineal":
        return {x: c + x * (b - a) for x in (0.618, 1.0, 1.272, 1.618)}
    return {x: math.exp(math.log(c) + x * (math.log(b) - math.log(a))) for x in (0.618, 1.0, 1.272, 1.618)}


def pivotes_clasicos(h: float, l: float, c: float) -> dict:
    p = (h + l + c) / 3
    return {"P": p, "R1": 2 * p - l, "S1": 2 * p - h, "R2": p + (h - l), "S2": p - (h - l),
            "R3": h + 2 * (p - l), "S3": l - 2 * (h - p)}


# --------------------------------------------------------------------------- riesgo de la operación
def _signo(lado: str) -> int:
    if lado not in ("largo", "corto"):
        raise ValueError("lado debe ser 'largo' o 'corto'")
    return 1 if lado == "largo" else -1


def r_multiplo(entrada: float, stop: float, objetivo: float, lado: str = "largo") -> float:
    """R de un objetivo. El stop debe estar en el lado de protección (debajo en largo, encima en corto)."""
    s = _signo(lado)
    riesgo = s * (entrada - stop)
    if riesgo <= 0:
        raise ValueError("Stop en el lado equivocado o igual a la entrada.")
    return s * (objetivo - entrada) / riesgo


def r_rango(entrada_a: float, entrada_b: float, stop: float, objetivo: float, lado: str = "largo") -> tuple[float, float]:
    """(R mínimo, R máximo) de un objetivo para cualquier entrada dentro del rango [a, b]."""
    r1, r2 = r_multiplo(entrada_a, stop, objetivo, lado), r_multiplo(entrada_b, stop, objetivo, lado)
    return (min(r1, r2), max(r1, r2))


def r_ponderado(entrada: float, stop: float, objetivos: list[float], fracciones: list[float], lado: str = "largo") -> float:
    """R medio si se sale por fracciones en cada objetivo (suma de fracciones = 1), suponiendo que
    se alcanzan todos. No es una esperanza: no incorpora probabilidad de acierto."""
    if abs(sum(fracciones) - 1) > 1e-9:
        raise ValueError("Las fracciones deben sumar 1.")
    return sum(f * r_multiplo(entrada, stop, t, lado) for t, f in zip(objetivos, fracciones))


def stop_atr(referencia: float, valor_atr: float, k: float, lado: str) -> float:
    """Largo: referencia − k·ATR. Corto: referencia + k·ATR. `referencia` = entrada o extremo
    estructural (decláralo en el plan)."""
    return referencia - _signo(lado) * k * valor_atr


@dataclass
class Tamano:
    unidades: int
    riesgo_planificado: float
    nocional: float
    limitado_por: str
    aviso: str = ""


def tamano_posicion(capital: float, riesgo_pct: float, entrada: float, stop: float, lado: str = "largo",
                    multiplicador: float = 1.0, coste_ida_vuelta_por_unidad: float = 0.0,
                    exposicion_max_pct: float = 1.0) -> Tamano:
    """Unidades = mín(por riesgo al stop, por exposición máxima). Para una compra sin margen
    exposicion_max_pct <= 1. El riesgo planificado incluye costes, NO es la pérdida máxima posible:
    un gap puede ejecutar peor que el stop."""
    s = _signo(lado)
    if capital <= 0 or riesgo_pct <= 0:
        raise ValueError("Capital y riesgo deben ser positivos.")
    dist = s * (entrada - stop)
    if dist <= 0:
        raise ValueError("Stop en el lado equivocado o igual a la entrada.")
    riesgo_unidad = dist * multiplicador + coste_ida_vuelta_por_unidad
    por_riesgo = math.floor(capital * riesgo_pct / riesgo_unidad + 1e-9)
    por_exposicion = math.floor(capital * exposicion_max_pct / (entrada * multiplicador) + 1e-9)
    u = max(0, min(por_riesgo, por_exposicion))
    lim = "riesgo" if por_riesgo <= por_exposicion else "exposicion"
    aviso = "" if u > 0 else "Tamaño viable 0: el capital no alcanza una unidad con estos límites."
    return Tamano(u, u * riesgo_unidad, u * entrada * multiplicador, lim, aviso)


def riesgo_abierto_bruto(riesgos: list[float]) -> float:
    """Suma nominal de los riesgos al stop de TODAS las posiciones abiertas. La correlación no
    descuenta: se informa aparte."""
    return float(sum(riesgos))


# --------------------------------------------------------------------------- métricas
def sharpe(ret: pd.Series, periodos: int, rf_anual: float = 0.0) -> float:
    """`periodos` obligatorio: 252 bolsa EEUU diaria, 365 cripto 24x7 diaria, 52 semanal…"""
    ex = ret - rf_anual / periodos
    return math.sqrt(periodos) * ex.mean() / ex.std(ddof=1)


def sortino(ret: pd.Series, periodos: int, rf_anual: float = 0.0) -> float:
    ex = ret - rf_anual / periodos
    dd = math.sqrt((np.minimum(ex, 0) ** 2).mean())
    return math.sqrt(periodos) * ex.mean() / dd


def drawdown(serie: pd.Series) -> pd.Series:
    return serie / serie.cummax() - 1


def var_historico(ret: pd.Series, confianza: float = 0.95) -> float:
    """Umbral de pérdida (positivo) que, en la muestra, se supera ~ (1−confianza) de las veces
    en el horizonte de `ret`. NO es la pérdida máxima."""
    return float(-np.quantile(ret.dropna(), 1 - confianza))


def es_historico(ret: pd.Series, confianza: float = 0.95) -> float:
    """Expected Shortfall: pérdida media cuando se supera el VaR."""
    r = ret.dropna()
    q = np.quantile(r, 1 - confianza)
    return float(-r[r <= q].mean())


def ruina_paseo_simetrico(p: float, n_unidades: int) -> float:
    """SOLO válido para operaciones independientes con resultado +1/−1 unidad, prob. p de ganar,
    capital inicial n_unidades y horizonte infinito: (q/p)^N si p>q; 1 si p<=q."""
    q = 1 - p
    return 1.0 if p <= q else (q / p) ** n_unidades


def ruina_montecarlo(resultados_r: list[float], riesgo_por_op: float, umbral_perdida: float,
                     n_ops: int, n_sim: int = 5000, semilla: int = 0) -> float:
    """Probabilidad de que el capital caiga por debajo de (1−umbral_perdida) en n_ops operaciones,
    remuestreando resultados en R (bootstrap independiente: ignora dependencia entre operaciones)."""
    rng = np.random.default_rng(semilla)
    r = np.asarray(resultados_r, dtype=float)
    ruinas = 0
    for _ in range(n_sim):
        cap = 1.0
        for x in rng.choice(r, size=n_ops):
            cap *= 1 + riesgo_por_op * x
            if cap <= 1 - umbral_perdida:
                ruinas += 1
                break
    return ruinas / n_sim


def black_scholes_call(S: float, K: float, T: float, r: float, sigma: float) -> dict:
    """Call europea sin dividendos. delta = N(d1) (sensibilidad); prob_neutral_riesgo_itm = N(d2)
    (probabilidad bajo la medida neutral al riesgo del modelo, no probabilidad real)."""
    from math import erf, exp, log, sqrt
    N = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
    d1 = (log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * sqrt(T))
    d2 = d1 - sigma * sqrt(T)
    return {"precio": S * N(d1) - K * exp(-r * T) * N(d2), "delta": N(d1), "prob_neutral_riesgo_itm": N(d2)}
