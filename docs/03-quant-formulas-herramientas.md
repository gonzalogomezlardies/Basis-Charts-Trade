# 03 · Quant finance aplicada al trading: datos, herramientas y fórmulas

> **Honestidad previa:** ninguna fórmula "predice" el precio de forma fiable. Los modelos estiman **distribuciones** (rango probable, riesgo, correlaciones, régimen), no certezas. Un modelo con buen ajuste histórico suele ser sobreajuste. Cada bloque indica **cuándo usarlo** y **cuándo no**.
> Las fórmulas están en LaTeX (GitHub las renderiza).

## Índice
1. [Datos: Yahoo Finance y otras fuentes](#1-datos)
2. [Código base (Python)](#2-código-base)
3. [Rendimientos y estadística descriptiva](#3-rendimientos-y-estadística)
4. [Riesgo y rendimiento ajustado](#4-riesgo-y-métricas)
5. [Gestión de posición y dinero](#5-tamaño-de-posición)
6. [Series temporales y predicción](#6-series-temporales)
7. [Volatilidad](#7-volatilidad)
8. [Estrategias estadísticas (pairs, reversión, momentum)](#8-estrategias-estadísticas)
9. [Opciones y derivados](#9-opciones)
10. [Carteras](#10-carteras)
11. [Machine learning y su uso responsable](#11-machine-learning)
12. [Backtesting y validación](#12-backtesting)
13. [Indicadores técnicos como fórmulas](#13-indicadores-como-fórmulas)
14. [Tabla maestra: qué fórmula, cuándo](#14-tabla-maestra)

---

## 1. Datos

### 1.1 Yahoo Finance (`yfinance`)
Librería **no oficial** (scraping de endpoints de Yahoo). Uso personal/educativo; los datos pueden tener huecos, errores y cambios sin aviso. Para producción o dinero real, valida con una fuente de pago.

```bash
pip install yfinance pandas numpy scipy statsmodels matplotlib mplfinance
```

**Límites históricos por intervalo (aprox.):**

| Intervalo | Historial máximo |
|---|---|
| `1m` | 7 días |
| `2m, 5m, 15m, 30m, 90m` | 60 días |
| `60m / 1h` | 730 días |
| `1d, 5d, 1wk, 1mo, 3mo` | Toda la historia |

**Datos disponibles:** OHLCV, dividendos, splits, `info` (fundamentales), estados financieros, cadenas de opciones, recomendaciones, holders, calendario de earnings, noticias.

### 1.2 Otras fuentes
| Fuente | Qué ofrece | Notas |
|---|---|---|
| **Alpaca** (paper/live) | API de datos + trading | Hay *paper trading* para probar sin dinero real |
| **FRED** (St. Louis Fed) | Macro: tipos, inflación, empleo | Gratuito con clave |
| **Stooq** | Históricos diarios | Gratuito |
| **Alpha Vantage / Twelve Data / Polygon / Tiingo / Finnhub** | OHLCV y fundamentales | Planes gratuitos con límites |
| **SEC EDGAR** | 10-K, 10-Q, 13F, Form 4 | Oficial y gratuito |
| **CFTC COT** | Posicionamiento de futuros | Semanal |
| **Nasdaq Data Link** | Datos alternativos y macro | Mixto |
| **CCXT / Binance API** | Criptomonedas | Datos de exchanges |
| **Interactive Brokers API** | Datos + ejecución | Cuenta necesaria |
| **TradingView** (Lightweight Charts / Pine) | Visualización y scripts | Gráficos |
| **OpenBB** | Plataforma de investigación | Conecta varias fuentes |

### 1.3 Precauciones de datos
- **Ajustes:** `auto_adjust=True` ajusta por splits y dividendos (adecuado para retornos); precios sin ajustar para niveles históricos reales de S/R (usa el que corresponda y anótalo).
- **Sesgo de supervivencia:** los listados actuales excluyen empresas fallidas.
- **Look-ahead bias:** usar información que no existía en ese momento.
- **Zonas horarias y sesiones** (intradía).
- **Datos erróneos:** revisa saltos extremos, volumen cero, duplicados.

---

## 2. Código base

### 2.1 Descarga y limpieza
```python
import numpy as np
import pandas as pd
import yfinance as yf

def descargar(ticker: str, inicio="2015-01-01", fin=None, intervalo="1d") -> pd.DataFrame:
    df = yf.download(ticker, start=inicio, end=fin, interval=intervalo,
                     auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):      # yfinance reciente devuelve MultiIndex
        df.columns = df.columns.get_level_values(0)
    df = df.dropna().loc[~df.index.duplicated()]
    return df[["Open", "High", "Low", "Close", "Volume"]]
```

### 2.2 Indicadores básicos
```python
def sma(s, n): return s.rolling(n).mean()
def ema(s, n): return s.ewm(span=n, adjust=False).mean()

def rsi(close, n=14):
    d = close.diff()
    up, dn = d.clip(lower=0), (-d).clip(lower=0)
    rs = up.ewm(alpha=1/n, adjust=False).mean() / dn.ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100 / (1 + rs)

def atr(df, n=14):
    pc = df.Close.shift()
    tr = pd.concat([df.High - df.Low, (df.High - pc).abs(), (df.Low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1/n, adjust=False).mean()

def macd(close, a=12, b=26, c=9):
    line = ema(close, a) - ema(close, b)
    sig = ema(line, c)
    return line, sig, line - sig

def bollinger(close, n=20, k=2):
    m, s = close.rolling(n).mean(), close.rolling(n).std()
    return m - k * s, m, m + k * s

def vwap_anclado(df, desde):
    d = df.loc[desde:]
    tp = (d.High + d.Low + d.Close) / 3
    return (tp * d.Volume).cumsum() / d.Volume.cumsum()
```

### 2.3 Swings, suelos y doble suelo
```python
from scipy.signal import argrelextrema

def swings(df, orden=5):
    lows = df.index[argrelextrema(df.Low.values, np.less_equal, order=orden)[0]]
    highs = df.index[argrelextrema(df.High.values, np.greater_equal, order=orden)[0]]
    return lows, highs

def dobles_suelos(df, orden=5, tol_atr=1.0, min_barras=15):
    """Pares de mínimos en la misma zona con rebote entre ellos. Devuelve (t1, t2, neckline)."""
    lows, _ = swings(df, orden)
    a = atr(df).bfill()
    res = []
    for i in range(len(lows) - 1):
        t1, t2 = lows[i], lows[i + 1]
        n = df.index.get_loc(t2) - df.index.get_loc(t1)
        if n < min_barras: continue
        p1, p2 = df.Low[t1], df.Low[t2]
        if abs(p1 - p2) <= tol_atr * a[t2]:
            cuello = df.High[t1:t2].max()
            res.append((t1, t2, cuello))
    return res
```

### 2.4 Niveles Fibonacci
```python
FIB_RET = [0, .236, .382, .5, .618, .705, .786, 1]
FIB_EXT = [1.0, 1.272, 1.414, 1.618, 2.0, 2.618, 3.618, 4.236]

def fib_retrocesos(low, high, alcista=True):
    r = high - low
    return {x: (high - x * r if alcista else low + x * r) for x in FIB_RET}

def fib_extensiones(low, high, alcista=True):
    r = high - low
    return {x: (low + x * r if alcista else high - x * r) for x in FIB_EXT}

def fib_abc(a, b, c):
    """Proyección AB=CD: objetivos desde C."""
    ab = b - a
    return {x: c + x * ab for x in (0.618, 1.0, 1.272, 1.618)}
```

### 2.5 Volume Profile (POC y Value Area)
```python
def volume_profile(df, bins=60, va=0.70):
    precios = (df.High + df.Low + df.Close) / 3
    hist, edges = np.histogram(precios, bins=bins, weights=df.Volume)
    centros = (edges[:-1] + edges[1:]) / 2
    i_poc = hist.argmax()
    total, acum = hist.sum(), hist[i_poc]
    lo = hi = i_poc
    while acum < va * total and (lo > 0 or hi < len(hist) - 1):
        sube = hist[hi + 1] if hi < len(hist) - 1 else -1
        baja = hist[lo - 1] if lo > 0 else -1
        if sube >= baja: hi += 1; acum += hist[hi]
        else: lo -= 1; acum += hist[lo]
    return {"POC": centros[i_poc], "VAL": centros[lo], "VAH": centros[hi],
            "perfil": pd.Series(hist, index=centros)}
```

### 2.6 Pivotes
```python
def pivotes_clasicos(h, l, c):
    p = (h + l + c) / 3
    return {"P": p, "R1": 2*p - l, "S1": 2*p - h, "R2": p + (h - l), "S2": p - (h - l),
            "R3": h + 2*(p - l), "S3": l - 2*(h - p)}
```

### 2.7 Métricas y tamaño de posición
```python
def drawdown(equity):
    pico = equity.cummax()
    return equity / pico - 1

def sharpe(ret, rf=0.0, periodos=252):
    ex = ret - rf / periodos
    return np.sqrt(periodos) * ex.mean() / ex.std(ddof=1)

def sortino(ret, rf=0.0, periodos=252):
    ex = ret - rf / periodos
    dd = np.sqrt((np.minimum(ex, 0) ** 2).mean())
    return np.sqrt(periodos) * ex.mean() / dd

def tamano_posicion(capital, riesgo_pct, entrada, stop):
    """Unidades a comprar para arriesgar riesgo_pct del capital."""
    riesgo_unit = abs(entrada - stop)
    return int((capital * riesgo_pct) // riesgo_unit) if riesgo_unit > 0 else 0

def kelly(p, b):
    """f* = p - (1-p)/b ; usar fracción (¼–½ Kelly)."""
    return p - (1 - p) / b
```

### 2.8 Gráfico con marcas (mplfinance)
```python
import mplfinance as mpf

def grafico(df, niveles=None, titulo=""):
    niveles = niveles or []
    mpf.plot(df.tail(250), type="candle", mav=(21, 50, 200), volume=True,
             hlines=dict(hlines=niveles, colors=["#888"] * len(niveles), linestyle="--"),
             title=titulo, style="yahoo", warn_too_much_data=10_000)
```

---

## 3. Rendimientos y estadística

| Concepto | Fórmula | Cuándo |
|---|---|---|
| **Rendimiento simple** | $r_t = \dfrac{P_t - P_{t-1}}{P_{t-1}}$ | Carteras (agrega entre activos) |
| **Rendimiento logarítmico** | $\ell_t = \ln\dfrac{P_t}{P_{t-1}}$ | Series temporales (se suma en el tiempo) |
| **Acumulado** | $\prod (1+r_t) - 1$ | Curva de capital |
| **CAGR** | $\left(\dfrac{V_f}{V_i}\right)^{1/T} - 1$ | Comparar plazos |
| **Media** | $\bar r = \dfrac1N\sum r_t$ | Resumen |
| **Varianza / desviación** | $\sigma^2 = \dfrac1{N-1}\sum (r_t-\bar r)^2$ | Riesgo |
| **Anualización** | $\sigma_{anual} = \sigma_{diaria}\sqrt{252}$ | Comparar |
| **Asimetría (skew)** | $\dfrac{E[(r-\mu)^3]}{\sigma^3}$ | Cola izquierda/derecha |
| **Curtosis** | $\dfrac{E[(r-\mu)^4]}{\sigma^4}$ | Colas gordas (>3) |
| **Autocorrelación** | $\rho_k = \dfrac{\mathrm{Cov}(r_t,r_{t-k})}{\mathrm{Var}(r_t)}$ | Momentum (+) o reversión (−) |
| **Covarianza / correlación** | $\rho_{xy} = \dfrac{\mathrm{Cov}(x,y)}{\sigma_x\sigma_y}$ | Diversificación |
| **Z-score** | $z = \dfrac{x - \mu}{\sigma}$ | Extremos y reversión |
| **Percentil / rank** | — | Normalizar |
| **Intervalo de confianza de la media** | $\bar r \pm t\,\dfrac{s}{\sqrt N}$ | ¿El edge es real? |
| **t-stat de una estrategia** | $t = \dfrac{\bar r}{s/\sqrt N}$ | Significancia (t>3 recomendable por múltiples tests) |

**Notas:** los rendimientos financieros **no son normales** (colas gordas, volatilidad que cambia). No uses ±2σ como "95 % seguro".

---

## 4. Riesgo y métricas

| Métrica | Fórmula | Uso |
|---|---|---|
| **Sharpe** | $S = \dfrac{E[r-r_f]}{\sigma}$ | Rendimiento por riesgo total |
| **Sortino** | $\dfrac{E[r-r_f]}{\sigma_{abajo}}$ | Solo riesgo bajista |
| **Calmar** | $\dfrac{CAGR}{|MaxDD|}$ | Sensibilidad a drawdowns |
| **Información** | $IR = \dfrac{\alpha}{\text{Tracking Error}}$ | Gestores vs benchmark |
| **Treynor** | $\dfrac{E[r]-r_f}{\beta}$ | Riesgo sistemático |
| **Max Drawdown** | $\max_t\left(\dfrac{\max_{s\le t}E_s - E_t}{\max_{s\le t}E_s}\right)$ | Dolor máximo |
| **Ulcer Index** | $\sqrt{\dfrac1N\sum DD_t^2}$ | Profundidad y duración |
| **VaR** (paramétrico) | $\mathrm{VaR}_\alpha = -(\mu + z_\alpha \sigma)\,V$ | Pérdida máx. con prob. $\alpha$ |
| **VaR histórico** | Percentil $\alpha$ de pérdidas pasadas | Sin supuesto de normalidad |
| **CVaR / ES** | $E[L \mid L > \mathrm{VaR}]$ | Cola (mejor que VaR) |
| **Beta** | $\beta = \dfrac{\mathrm{Cov}(r_i, r_m)}{\mathrm{Var}(r_m)}$ | Sensibilidad al mercado |
| **Alfa (CAPM)** | $\alpha = r_i - [r_f + \beta(r_m-r_f)]$ | Valor añadido |
| **Profit factor** | $\dfrac{\sum \text{ganancias}}{\sum |\text{pérdidas}|}$ | >1,5 razonable |
| **Expectativa (E)** | $E = p\,\overline{W} - (1-p)\,\overline{L}$ | Valor por operación |
| **Expectativa en R** | $E_R = p\,R_{ganador} - (1-p)$ | Independiente del tamaño |
| **Win rate / payoff** | $p$; $b=\overline{W}/\overline{L}$ | Punto de equilibrio: $p_{BE} = 1/(1+b)$ |
| **Recuperación de drawdown** | $\dfrac{1}{1-DD} - 1$ | −50 % exige +100 % |
| **Riesgo de ruina** | $\left(\dfrac{1-E}{1+E}\right)^{N}$ (aprox. simple) | Con edge $E$ y $N$ unidades de riesgo |
| **Racha de pérdidas** | $P(k\ \text{seguidas}) = (1-p)^k$ | Prepararte mentalmente |
| **Capture ratios** | Up/Down capture | Perfil vs benchmark |

**Tabla de recuperación:** −10 % → +11 %; −20 % → +25 %; −30 % → +43 %; −50 % → +100 %; −75 % → +300 %.

---

## 5. Tamaño de posición

| Método | Fórmula | Cuándo |
|---|---|---|
| **Riesgo fijo por operación** | $Q = \dfrac{C \cdot r}{|P_{ent}-P_{stop}|}$ (con $r$ = 0,25–1 %) | Estándar |
| **ATR stop** | $\text{stop} = P - k\cdot ATR$, $k \in [1.5, 3]$ | Se adapta a la volatilidad |
| **Volatility targeting** | $w = \dfrac{\sigma_{obj}}{\sigma_{act}}$ | Estabilizar riesgo de cartera |
| **Kelly** | $f^* = p - \dfrac{1-p}{b}$ | Límite teórico: usa ¼–½ Kelly; muy sensible a errores en $p,b$ |
| **Kelly continuo** | $f^* = \dfrac{\mu - r_f}{\sigma^2}$ | Activo con retorno esperado estimado (muy ruidoso) |
| **Optimal f (Vince)** | Maximiza el crecimiento geométrico | Agresivo; drawdowns enormes |
| **Fixed ratio (Ryan Jones)** | Aumenta contratos por Δ beneficio | Futuros |
| **Pirámide** | Añade 50 % del tamaño anterior en cada nuevo pivote | Solo con ganancia y stop arriba |
| **Heat de cartera** | $\sum$ riesgos abiertos ≤ 5–6 % | Límite global |
| **Correlación** | Cuenta posiciones correlacionadas como una | Evitar riesgo oculto |

**Ejemplo:** capital 50.000 €, riesgo 0,5 % = 250 €. Entrada 100, stop 94 → 6 por acción → 41 acciones (4.100 € de posición, 8,2 % del capital).

---

## 6. Series temporales

| Modelo | Fórmula / idea | Cuándo usarlo | Limitaciones |
|---|---|---|---|
| **Paseo aleatorio** | $P_t = P_{t-1} + \varepsilon_t$ | Hipótesis nula | Si el mercado es eficiente, lo mejor |
| **Movimiento browniano geométrico** | $dS = \mu S\,dt + \sigma S\,dW$ | Simulación Monte Carlo y Black-Scholes | Volatilidad constante (irreal) |
| **AR(p)** | $r_t = c + \sum_{i=1}^p\phi_i r_{t-i}+\varepsilon_t$ | Autocorrelación | Efecto débil |
| **MA(q)** | $r_t = \mu + \varepsilon_t + \sum\theta_j\varepsilon_{t-j}$ | Choques | — |
| **ARMA / ARIMA(p,d,q)** | AR+MA sobre serie diferenciada | Predicción corto plazo | Rara vez gana a *naïve* en precios |
| **SARIMA** | ARIMA con estacionalidad | Datos con estacionalidad (volumen, ventas) | — |
| **Test ADF** | $\Delta y_t = \alpha+\gamma y_{t-1}+\ldots$ | Estacionariedad | $H_0$: raíz unitaria |
| **KPSS** | Estacionariedad (hip. contraria) | Complementar ADF | — |
| **Cointegración (Engle-Granger, Johansen)** | Combinación lineal estacionaria | Pairs trading | Se rompe con el tiempo |
| **Vector autoregresivo (VAR)** | Multivariante | Macro, relaciones | Muchos parámetros |
| **Modelo de espacio de estados / Kalman** | $x_t = Ax_{t-1}+w$, $y_t = Hx_t+v$ | Hedge ratios dinámicos, tendencia latente | Requiere supuestos |
| **HMM (Hidden Markov)** | Régimen oculto con transiciones | Detectar régimen (tendencia/rango/crisis) | Retrasado |
| **Cadenas de Markov** | $P(s_{t+1}\mid s_t)$ | Probabilidades de transición entre estados | Estados bien definidos |
| **Proceso Ornstein–Uhlenbeck** | $dX = \theta(\mu - X)dt + \sigma dW$ | Reversión a la media; vida media $= \ln 2/\theta$ | Estimación inestable |
| **Exponente de Hurst** | $E[R/S] \sim n^H$ | $H>0{,}5$ tendencia; $<0{,}5$ reversión | Estimadores sesgados |
| **Fourier / wavelets** | Descomposición en frecuencias | Ciclos, filtrado | Sobreajuste fácil |
| **Filtro HP / Baxter-King** | Tendencia vs ciclo | Macro | Retraso final |
| **Tests de rachas / variance ratio** | Eficiencia | ¿Hay estructura? | — |
| **Regresión lineal** | $y = \alpha + \beta x + \varepsilon$ ; $\hat\beta = \dfrac{\sum (x-\bar x)(y-\bar y)}{\sum (x-\bar x)^2}$ | Tendencia, beta, factores | Supuestos de residuos |
| **Regresión múltiple / Ridge / Lasso** | Penalizan coeficientes | Muchos predictores | Estabilidad |
| **Regresión logística** | $P(y=1)=\sigma(w^Tx)$ | Probabilidad de subida | Poco poder en precios |
| **Teorema de Bayes** | $P(H\mid D)=\dfrac{P(D\mid H)P(H)}{P(D)}$ | Actualizar probabilidades con nueva información | Prior subjetivo |
| **Monte Carlo** | Simular miles de trayectorias | Distribución de resultados, riesgo de ruina | Depende del modelo |
| **Bootstrap** | Remuestreo de operaciones/retornos | Intervalo de confianza de métricas | Ignora dependencia (usa *block bootstrap*) |

**Lo que sí es útil:** (1) estimar **volatilidad** y **rango esperado**; (2) **detectar régimen**; (3) **estimar riesgo**; (4) **pairs/estacionariedad**. **Poco útil:** predecir el signo del precio a 1 día con ARIMA.

---

## 7. Volatilidad

| Modelo | Fórmula | Uso |
|---|---|---|
| **Volatilidad histórica** | $\sigma = \sqrt{\dfrac{252}{N-1}\sum (\ell_t-\bar\ell)^2}$ | Estándar |
| **Parkinson** | $\sigma^2 = \dfrac{1}{4N\ln 2}\sum \ln^2\!\dfrac{H_t}{L_t}$ | Usa H/L |
| **Garman-Klass** | Usa OHLC | Más eficiente |
| **Rogers-Satchell / Yang-Zhang** | Con deriva y gaps | Mejor estimador |
| **EWMA (RiskMetrics)** | $\sigma_t^2=\lambda\sigma_{t-1}^2+(1-\lambda)r_{t-1}^2$, $\lambda=0{,}94$ | Pronóstico simple |
| **GARCH(1,1)** | $\sigma_t^2=\omega+\alpha\varepsilon_{t-1}^2+\beta\sigma_{t-1}^2$ | Agrupamiento de volatilidad (volatilidad persistente) |
| **EGARCH / GJR-GARCH** | Asimetría (efecto apalancamiento) | Bajadas elevan más vol. |
| **Volatilidad implícita** | Invertir Black-Scholes | Expectativas del mercado |
| **Regla de rango esperado** | $\text{Rango}_{1\sigma} \approx S\cdot IV\sqrt{T/365}$ | Movimiento esperado por opciones |
| **VRP (prima de riesgo de vol.)** | $IV - RV$ | Estrategias de venta de volatilidad |
| **Regla de la raíz del tiempo** | $\sigma_T = \sigma_1\sqrt{T}$ | Escalar (con cautela) |
| **ATR%** | $ATR/Precio$ | Stop dinámico |

**Uso:** definir stops, tamaños, rango diario esperado y detectar contracciones (previas a expansión) o picos (pánico).

---

## 8. Estrategias estadísticas

| Estrategia | Señal | Fórmulas | Riesgos |
|---|---|---|---|
| **Tendencia / momentum** | Precio > máximo de n días; MA; retorno 12–1 meses | $MOM = \dfrac{P_{t-1}}{P_{t-12}}-1$ (salta el último mes) | *Whipsaws*, crashes de momentum |
| **Momentum de series temporales** | Signo del retorno pasado | $w = \mathrm{sign}(r_{12m})\cdot \dfrac{\sigma_{obj}}{\sigma}$ | Cambios de régimen |
| **Reversión a la media** | Z-score del precio vs MA | $z = \dfrac{P-\mu_n}{\sigma_n}$; entrar $|z|>2$ | "Cuchillo que cae" |
| **Pairs trading** | Spread cointegrado | $S_t = y_t - \beta x_t$; $z = \dfrac{S-\mu}{\sigma}$ | Ruptura de la relación |
| **Statistical arbitrage** | Cartera neutral a factores | Residuos de regresión | Costes, capacidad |
| **Carry** | Diferencial de tipos/futuros | $Carry = F - S$ | Crashes súbitos |
| **Valor / calidad / baja vol. (factores)** | Rankings | Fama-French | Largos periodos sin rendir |
| **Breakout Donchian (Turtles)** | Máx/Mín 20/55 días, stop 2N | $N = ATR_{20}$; unidad = $\dfrac{1\%\,C}{N\cdot\text{mult.}}$ | Muchas pérdidas pequeñas, pocas grandes ganancias |
| **Cruce de medias** | EMA rápida/lenta | — | Laterales |
| **RSI(2) de Connors** | Compra RSI(2)<10 sobre MA200 | — | Mercados bajistas |
| **Opening Range Breakout** | Ruptura del rango inicial | — | Intradía |
| **Seasonality** | Mes/día | Media por periodo | Efecto débil |
| **Event-driven (PEAD)** | Deriva post-resultados | CAR (rendimiento anormal acumulado) | Gaps |
| **Market making / microestructura** | Spread y flujo | Avellaneda-Stoikov | Infraestructura |

**Pairs:** (1) Cointegración (Engle-Granger). (2) $\beta$ por OLS/Kalman. (3) $z$ del spread; entrar $|z|>2$, salir $z\approx0$; stop $|z|>3-4$. (4) **Vida media** del OU para dimensionar el horizonte.

---

## 9. Opciones

**Black-Scholes-Merton** (europeas, sin dividendos):

$$C = S N(d_1) - K e^{-rT} N(d_2),\quad P = K e^{-rT} N(-d_2) - S N(-d_1)$$

$$d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)T}{\sigma\sqrt T},\quad d_2 = d_1 - \sigma\sqrt T$$

| Griega | Fórmula (call) | Significado |
|---|---|---|
| **Delta** | $N(d_1)$ | Sensibilidad al precio; ~prob. ITM |
| **Gamma** | $\dfrac{\phi(d_1)}{S\sigma\sqrt T}$ | Cambio de delta |
| **Vega** | $S\phi(d_1)\sqrt T$ | Sensibilidad a la volatilidad |
| **Theta** | $-\dfrac{S\phi(d_1)\sigma}{2\sqrt T} - rKe^{-rT}N(d_2)$ | Decaimiento temporal |
| **Rho** | $KTe^{-rT}N(d_2)$ | Sensibilidad a tipos |

- **Paridad put-call:** $C - P = S - Ke^{-rT}$.
- **Binomial (CRR):** $u = e^{\sigma\sqrt{\Delta t}}$, $d=1/u$, $p=\dfrac{e^{r\Delta t}-d}{u-d}$ (americanas).
- **Movimiento esperado:** straddle ATM ≈ $0{,}8\,S\,\sigma\sqrt{T}$.
- **Gamma exposure (GEX):** dónde los *market makers* amortiguan o amplifican; los strikes con alto OI actúan como imanes.
- **Estrategias:** *covered call, cash-secured put, spreads (vertical, calendar), straddle, strangle, iron condor, collar.* **Riesgo:** vender opciones desnudas puede llevar a pérdidas ilimitadas; las opciones requieren aprobación y formación específica.

---

## 10. Carteras

| Modelo | Fórmula | Uso |
|---|---|---|
| **Rendimiento de cartera** | $\mu_p = w^T\mu$ | — |
| **Riesgo** | $\sigma_p^2 = w^T\Sigma w$ | — |
| **Markowitz (mín. varianza)** | $\min w^T\Sigma w$ s.a. $w^T\mu = \mu^*$, $\sum w = 1$ | Frontera eficiente; sensible a errores en $\mu$ |
| **Mínima varianza global** | $w = \dfrac{\Sigma^{-1}\mathbf 1}{\mathbf 1^T\Sigma^{-1}\mathbf 1}$ | Robusto (no usa $\mu$) |
| **Tangente (máx. Sharpe)** | $w \propto \Sigma^{-1}(\mu - r_f)$ | Teórico |
| **Paridad de riesgo** | Contribuciones iguales al riesgo | Diversificar por riesgo |
| **Black-Litterman** | Combina equilibrio con opiniones | Reduce inestabilidad |
| **HRP (Hierarchical Risk Parity)** | Clustering jerárquico | Evita invertir $\Sigma$ |
| **CAPM** | $E[r_i] = r_f + \beta_i(E[r_m]-r_f)$ | Coste de capital |
| **Fama-French 3/5 factores** | $r_i - r_f = \alpha + \beta_{M}MKT + \beta_{S}SMB + \beta_{V}HML+\ldots$ | Atribución |
| **APT** | Múltiples factores | Idem |
| **PCA** | Autovalores de $\Sigma$ | Factores ocultos y riesgo común |
| **Shrinkage de covarianza (Ledoit-Wolf)** | Mezcla con matriz estructurada | Estabilizar $\Sigma$ |
| **Correlación dinámica (DCC-GARCH)** | Varía en el tiempo | Crisis: la correlación sube a 1 |

**Regla:** en crisis, las correlaciones suben; diversificación "de papel" falla.

---

## 11. Machine learning

| Técnica | Uso razonable | Peligro |
|---|---|---|
| **Regresión regularizada** | Selección de factores | Sobreajuste |
| **Random Forest / Gradient Boosting** | Clasificar régimen o dirección con *features* | Fuga de datos |
| **Redes (LSTM, Transformers)** | Series con muchos datos | Ruido > señal; suelen fallar fuera de muestra |
| **Clustering (k-means, HDBSCAN)** | Agrupar activos/regímenes | Estabilidad |
| **NLP / sentimiento** | Noticias, earnings calls | Saturación de la señal |
| **Reinforcement Learning** | Ejecución y asignación | Simulador irreal |
| **Meta-labeling (López de Prado)** | Filtrar señales de una estrategia | Complejidad |

**Reglas:** (1) valida con *purged k-fold* y *walk-forward*; (2) **no uses información futura**; (3) controla el número de pruebas (*multiple testing*): **Sharpe deflactado**; (4) empieza con modelos simples y compáralos con "comprar y mantener".

---

## 12. Backtesting

**Procedimiento:**
1. Hipótesis económica *antes* de buscar datos.
2. Datos limpios, ajustados, sin sesgo de supervivencia.
3. Señal con retraso de 1 barra (ejecutas con la apertura siguiente).
4. **Costes:** comisiones, spread, deslizamiento (*slippage*), impuestos, financiación.
5. **Dentro/fuera de muestra** y **walk-forward**.
6. **Parámetros robustos:** meseta, no pico; pequeñas variaciones no deben destruir resultados.
7. **Monte Carlo** de la secuencia de operaciones.
8. **Compara** con benchmark y con estrategia aleatoria.

**Errores:** *look-ahead*, *survivorship*, *data snooping*, *overfitting*, ignorar costes, liquidez y tamaño, cherry-picking de periodo.

**Métricas mínimas:** CAGR, Sharpe, Sortino, MaxDD, profit factor, nº operaciones (≥ 100–200), % acierto, payoff, expectativa en R, racha máxima de pérdidas, tiempo en mercado, t-stat.

**Fórmulas útiles:**
- **Sharpe deflactado** (Bailey–López de Prado): ajusta por número de pruebas.
- **Probabilidad de overfitting (PBO)**.
- **Tamaño de muestra mínimo:** $N \approx \left(\dfrac{z\,\sigma}{\text{error}}\right)^2$.

---

## 13. Indicadores como fórmulas

| Indicador | Fórmula |
|---|---|
| **SMA** | $SMA_n = \dfrac1n\sum_{i=0}^{n-1}P_{t-i}$ |
| **EMA** | $EMA_t = \alpha P_t + (1-\alpha)EMA_{t-1}$, $\alpha=\dfrac{2}{n+1}$ |
| **WMA** | $\dfrac{\sum_{i=1}^n i\,P_{t-n+i}}{n(n+1)/2}$ |
| **HMA** | $WMA\big(2\,WMA(P,\tfrac n2)-WMA(P,n),\sqrt n\big)$ |
| **DEMA / TEMA** | $2E_1-E_2$ ; $3E_1-3E_2+E_3$ |
| **MACD** | $EMA_{12}-EMA_{26}$ ; señal $EMA_9$ ; histograma = diferencia |
| **RSI** | $100-\dfrac{100}{1+RS}$, $RS=\dfrac{\text{media subidas}}{\text{media bajadas}}$ (Wilder) |
| **Estocástico** | $\%K=\dfrac{C-LL_n}{HH_n-LL_n}\times100$ |
| **Williams %R** | $\dfrac{HH_n-C}{HH_n-LL_n}\times(-100)$ |
| **CCI** | $\dfrac{TP-SMA_{TP}}{0{,}015\cdot MD}$ |
| **ATR** | $TR=\max(H-L,|H-C_{-1}|,|L-C_{-1}|)$ ; $ATR$ = media Wilder |
| **Bollinger** | $SMA_{20}\pm 2\sigma_{20}$ ; $\%B=\dfrac{P-L}{U-L}$ |
| **Keltner** | $EMA_{20}\pm 2\,ATR_{10}$ |
| **Donchian** | $\max(H_n),\ \min(L_n)$ |
| **ADX** | $+DI,-DI$ de movimientos direccionales; $DX=\dfrac{|{+DI}-{-DI}|}{{+DI}+{-DI}}\times 100$, $ADX$ = media de $DX$ |
| **OBV** | $OBV_t=OBV_{t-1}\pm V_t$ |
| **A/D** | $CLV=\dfrac{(C-L)-(H-C)}{H-L}$ ; $AD=\sum CLV\cdot V$ |
| **CMF** | $\dfrac{\sum_{21} CLV\cdot V}{\sum_{21}V}$ |
| **MFI** | RSI sobre $TP\cdot V$ |
| **VWAP** | $\dfrac{\sum TP_i V_i}{\sum V_i}$ |
| **Parabolic SAR** | $SAR_{t+1}=SAR_t+AF\,(EP-SAR_t)$ |
| **Supertrend** | $\dfrac{H+L}{2}\pm m\cdot ATR$ con regla de bandas |
| **Ichimoku** | Tenkan $=\dfrac{HH_9+LL_9}{2}$; Kijun (26); Senkou A $=\dfrac{T+K}{2}$; Senkou B (52) |
| **Pivote** | $P=\dfrac{H+L+C}{3}$ |
| **Fibonacci** | $nivel=H-x\,(H-L)$ |
| **Z-score de precio** | $\dfrac{P-SMA_n}{\sigma_n}$ |
| **Regresión lineal canal** | $\hat y\pm k\,\sigma_{res}$ |

---

## 14. Tabla maestra

| Pregunta | Herramienta | Sección |
|---|---|---|
| ¿Cuánto comprar? | Riesgo fijo, ATR, ¼ Kelly | 5 |
| ¿Dónde pongo el stop? | Estructura + 1,5–3 ATR | 5, 7 |
| ¿Cuál es el rango esperado? | $\sigma\sqrt T$, IV, ATR | 7, 9 |
| ¿Hay tendencia o rango? | ADX, Hurst, Choppiness, HMM | 6, 13 |
| ¿Este edge es real? | t-stat, deflated Sharpe, walk-forward | 3, 12 |
| ¿Cuánto puedo perder? | VaR/CVaR, Monte Carlo, MaxDD | 4, 6 |
| ¿Cómo combino activos? | Min-var, riesgo-paridad, HRP | 10 |
| ¿Dos activos se mueven juntos? | Cointegración, spread z-score | 6, 8 |
| ¿Qué probabilidad tiene un escenario? | Bayes, histórico condicionado | 6 |
| ¿Está caro o barato respecto a su historia? | Z-score, percentil, valor intrínseco | 3 |
| ¿Qué espera el mercado de opciones? | IV, movimiento esperado, GEX | 9 |
| ¿Qué régimen es este? | HMM, volatilidad, tendencia, macro | 6, 7 |

> **Recordatorio:** las fórmulas **ordenan la incertidumbre**, no la eliminan. Si un resultado depende de un único parámetro afinado, desconfía.
