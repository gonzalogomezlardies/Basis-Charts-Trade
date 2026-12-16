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
- **Ajustes (obligatorio declararlo):** `auto_adjust=True` (**ajustado**) ajusta por splits y dividendos: úsalo para **rendimientos**, volatilidad y correlaciones. `auto_adjust=False` (**cotizado**) da los precios negociados: úsalo para **entradas, soportes/resistencias, stops y órdenes**. Cada nivel de un análisis indica de qué serie sale. En TLT (dic-2026) la SMA200 ajustada y la cotizada quedaban a lados distintos del precio.
- **Sesgo de supervivencia:** los listados actuales excluyen empresas fallidas.
- **Look-ahead bias:** usar información que no existía en ese momento.
- **Zonas horarias y sesiones** (intradía).
- **Datos erróneos:** `validar_ohlcv` (§2.1) elimina e **informa** de duplicados, NaN, precios no positivos, OHLC imposibles y volumen negativo; revisa además saltos extremos, volumen cero y huecos de sesión.
- **Corte y reproducibilidad:** fija `start`/`end` (end exclusivo), hora UTC de descarga, versión de librerías, y guarda copia de los datos usados (ej.: `data/snapshots/2026-12-14/`). Usa solo barras **cerradas**; no mezcles un activo con barra intradía y otro con cierre del día anterior.

---

## 2. Código base

> **Estado verificable:** el código canónico está en [`tools/openmarket.py`](../tools/openmarket.py) y se comprueba con `pytest tests/` ([`tests/test_openmarket.py`](../tests/test_openmarket.py): serie vacía, OHLC imposible, volumen cero, RSI plano y en calentamiento, swings sin barras futuras, doble suelo sin rebote, Fibonacci lineal frente a log, R con signo por lado, compra con capital insuficiente, riesgo bruto, Sharpe 252/365, VaR/ES, ruina, delta frente a N(d2)). Los fragmentos de esta sección son **extractos**: si difieren del archivo, manda el archivo. Versiones probadas: Python 3.13, pandas 3.0.5, numpy 2.5.3; `yfinance` 1.8.0 solo para descargar. No es una herramienta de ejecución de órdenes.
> **Reproducir el análisis de diciembre de 2026:** `python tools/analisis_2026_12_14.py` (lee la copia congelada `data/snapshots/2026-12-14/`).

### 2.1 Descarga y validación
```python
from openmarket import descargar, validar_ohlcv
# 'cotizado' (auto_adjust=False) para niveles, stops y órdenes; 'ajustado' (auto_adjust=True) para rendimientos.
df_q, informe = descargar("SPY", ajuste="cotizado", inicio="2015-01-01", fin="2026-12-15")  # fin exclusivo
df_a, _       = descargar("SPY", ajuste="ajustado",  inicio="2015-01-01", fin="2026-12-15")
print(informe)   # filas eliminadas por duplicado, NaN, precio no positivo, OHLC imposible, volumen negativo
```
`validar_ohlcv` lanza `ValueError` con una serie vacía o sin columnas OHLCV, ordena el índice, **informa** de cada fila eliminada y avisa si se elimina más del 1 % de las barras. No rellena huecos de sesión: compruébalos frente al calendario del mercado.

### 2.2 Indicadores básicos
```python
def rsi(close, n=14, calentamiento=None):
    """RSI de Wilder. Primeras 3·n barras: NaN = 'sin señal' (regla del proyecto para estabilizar
    la media de Wilder). Tramo plano: 50. Solo subidas: 100. Solo bajadas: 0."""
    ...  # ver tools/openmarket.py

def vwap_anclado(df, desde):
    """ValueError si el ancla está fuera de la serie; NaN (indefinido) donde el volumen acumulado es 0."""
```
`sma`, `ema`, `atr` (Wilder), `macd` y `bollinger` siguen las fórmulas de la §13.

### 2.3 Swings causales y doble suelo
```python
swings_confirmados(df, orden)      # un extremo en i se confirma al cierre de i+orden; las últimas `orden` barras nunca dan swing
extremos_provisionales(df, orden)  # mínimo/máximo de las últimas `orden` barras: candidatos SIN confirmar
dobles_suelos(df, orden=5, tol_atr=1.0, min_barras=15, rebote_min_atr=2.0)
# solo mínimos confirmados; exige rebote >= 2 ATR entre ellos; estado 'candidato' hasta un cierre sobre el cuello
# posterior a la confirmación del 2.º mínimo; 'fecha_senal' es esa fecha, nunca la del mínimo
```
Regla: en un análisis a fecha *t*, un fractal semanal de orden 13 solo existe si cerró 13 semanas después; mensual de orden 6, seis meses. Lo demás se rotula **provisional**.

### 2.4 Niveles Fibonacci (escala obligatoria)
```python
fib_retrocesos(100, 400, escala="lineal")[0.5]   # 250.0
fib_retrocesos(100, 400, escala="log")[0.5]      # 200.0 = exp((ln100+ln400)/2)
```
Convención: impulso alcista mínimo→máximo, nivel 0 = máximo y 1 = mínimo (bajista al revés). **No mezcles** niveles lineales y log en una tabla sin etiqueta. En gráficos con escala log (rangos amplios) usa `escala="log"`.

### 2.5 Perfil aproximado por precio típico (no es Volume Profile)
`perfil_aproximado_precio_tipico(df)` asigna **todo** el volumen de cada barra a su precio típico (H+L+C)/3, porque OHLCV no informa de a qué precios se negoció. Exige ≥ 20 barras y volumen positivo, y devuelve **bordes** de bins, no centros. Sus niveles **no** son volumen ejecutado a ese precio: no los presentes como POC/VAH/VAL ni como soporte preciso. Un Volume Profile real necesita operaciones precio-volumen o barras intradía finas, con fuente, granularidad, periodo, binning y método de Value Area documentados.

### 2.6 Pivotes
`pivotes_clasicos(h, l, c)`: P, R1–R3, S1–S3 (fórmula clásica).

### 2.7 R, stops, tamaño y riesgo abierto
```python
r_multiplo(entrada, stop, objetivo, lado)     # con signo; ValueError si el stop está en el lado equivocado
r_rango(a, b, stop, objetivo, lado)           # (R mínimo, R máximo) en todo el rango de entrada
r_ponderado(entrada, stop, objetivos, fracciones, lado)  # salida por partes; no es esperanza (no usa probabilidad)
stop_atr(referencia, atr, k, lado)            # largo: ref − k·ATR · corto: ref + k·ATR
tamano_posicion(capital, riesgo_pct, entrada, stop, lado, multiplicador=1, coste_ida_vuelta_por_unidad=0,
                exposicion_max_pct=1.0)
# unidades = mín(por riesgo al stop, por exposición); devuelve riesgo planificado, nocional, límite y aviso
tamano_posicion(10_000, 0.01, 100, 99.99)     # 100 unidades (límite: exposición), no 9.999
riesgo_abierto_bruto([100, 100])              # 200: la correlación NO descuenta
```
Riesgo planificado **no** es pérdida máxima: un *gap* puede ejecutar peor que el stop. En derivados declara multiplicador, nocional, margen, moneda y costes del contrato concreto.

### 2.8 Métricas
`sharpe(ret, periodos)` y `sortino(ret, periodos)` exigen `periodos`: 252 (bolsa EEUU diaria), 365 (cripto 24/7 diaria), 52 (semanal), 12 (mensual) — `PERIODOS_POR_ANIO`. `var_historico` y `es_historico` (ver §4). `ruina_paseo_simetrico` y `ruina_montecarlo` (ver §4). `black_scholes_call` devuelve `delta = N(d1)` y `prob_neutral_riesgo_itm = N(d2)` (ver §9).

### 2.9 Kelly y gráfico
```python
def kelly(p, b):
    """f* = p − (1−p)/b ; usar fracción (¼–½ Kelly). p y b estimados con error: el resultado también."""
    return p - (1 - p) / b

import mplfinance as mpf
def grafico(df, niveles=None, titulo=""):
    niveles = niveles or []
    mpf.plot(df.tail(250), type="candle", mav=(21, 50, 200), volume=True,
             hlines=dict(hlines=niveles, colors=["#888"] * len(niveles), linestyle="--"),
             title=titulo, style="yahoo", warn_too_much_data=10_000)
```
Estos dos fragmentos no tienen prueba automática.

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
| **Anualización** | $\sigma_{anual} = \sigma_{periodo}\sqrt{P}$, con $P$ = periodos por año del calendario del instrumento: 252 (bolsa EEUU, diario), 365 (cripto 24/7, diario), 52 (semanal), 12 (mensual) | Comparar; declara siempre $P$ |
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
| **VaR** (paramétrico normal) | $\mathrm{VaR}_{c} = -(\mu + z_{1-c}\, \sigma)\,V$, con confianza $c$ (p. ej. 95 %) y $z_{1-c}$ el cuantil de la cola (−1,645) | **Umbral** de pérdida en el horizonte de $\mu,\sigma$ que, bajo el modelo, se **supera** ~$(1-c)$ de las veces. **No es la pérdida máxima.** Declara horizonte, $c$ y supuesto |
| **VaR histórico** | Cuantil $1-c$ de los rendimientos de la muestra (`var_historico`) | Sin supuesto de normalidad; depende de la ventana |
| **CVaR / ES** | $E[L \mid L \ge \mathrm{VaR}]$ (`es_historico`) | Pérdida media **en la cola**; siempre ≥ VaR. Ni VaR ni ES acotan la pérdida máxima posible (gaps, liquidez, apalancamiento) |
| **Beta** | $\beta = \dfrac{\mathrm{Cov}(r_i, r_m)}{\mathrm{Var}(r_m)}$ | Sensibilidad al mercado |
| **Alfa (CAPM)** | $\alpha = r_i - [r_f + \beta(r_m-r_f)]$ | Valor añadido |
| **Profit factor** | $\dfrac{\sum \text{ganancias}}{\sum |\text{pérdidas}|}$ | >1,5 razonable |
| **Expectativa (E)** | $E = p\,\overline{W} - (1-p)\,\overline{L}$ | Valor por operación |
| **Expectativa en R** | $E_R = p\,R_{ganador} - (1-p)$ | Independiente del tamaño |
| **Win rate / payoff** | $p$; $b=\overline{W}/\overline{L}$ | Punto de equilibrio: $p_{BE} = 1/(1+b)$ |
| **Recuperación de drawdown** | $\dfrac{1}{1-DD} - 1$ | −50 % exige +100 % |
| **Riesgo de ruina** | Solo para operaciones independientes con resultado **+1/−1 unidad**, prob. $p>q$, capital $N$ unidades y horizonte infinito: $(q/p)^N = \left(\dfrac{1-E}{1+E}\right)^{N}$ con $E=p-q$ (`ruina_paseo_simetrico`). Con cualquier otro payoff, **Monte Carlo** sobre la distribución de resultados en R, tamaño y horizonte (`ruina_montecarlo`) | No hay una cifra de ruina universal a partir de $E$ y $N$ |
| **Racha de pérdidas** | $P(k\ \text{seguidas}) = (1-p)^k$ | Prepararte mentalmente |
| **Capture ratios** | Up/Down capture | Perfil vs benchmark |

**Tabla de recuperación:** −10 % → +11 %; −20 % → +25 %; −30 % → +43 %; −50 % → +100 %; −75 % → +300 %.

---

## 5. Tamaño de posición

| Método | Fórmula | Cuándo |
|---|---|---|
| **Riesgo fijo por operación** | $Q = \min\left(\left\lfloor\dfrac{C \cdot r}{|P_{ent}-P_{stop}|\cdot M + \text{costes}}\right\rfloor, \left\lfloor\dfrac{C \cdot e_{max}}{P_{ent}\cdot M}\right\rfloor\right)$ (con $r$ = 0,25–1 %, $M$ multiplicador, $e_{max}$ exposición máxima: ≤ 1 sin margen) | Estándar. Si $Q=0$, no hay operación viable |
| **ATR stop** | Largo: $\text{stop} = P - k\cdot ATR$ · Corto: $\text{stop} = P + k\cdot ATR$, $k \in [1.5, 3]$; $P$ = entrada o extremo estructural (decláralo) | Se adapta a la volatilidad. Riesgo por unidad en la moneda del instrumento (× multiplicador por contrato) |
| **Volatility targeting** | $w = \dfrac{\sigma_{obj}}{\sigma_{act}}$ | Estabilizar riesgo de cartera |
| **Kelly** | $f^* = p - \dfrac{1-p}{b}$ | Límite teórico: usa ¼–½ Kelly; muy sensible a errores en $p,b$ |
| **Kelly continuo** | $f^* = \dfrac{\mu - r_f}{\sigma^2}$ | Activo con retorno esperado estimado (muy ruidoso) |
| **Optimal f (Vince)** | Maximiza el crecimiento geométrico | Agresivo; drawdowns enormes |
| **Fixed ratio (Ryan Jones)** | Aumenta contratos por Δ beneficio | Futuros |
| **Pirámide** | Añade 50 % del tamaño anterior en cada nuevo pivote | Solo con ganancia y stop arriba |
| **Heat de cartera (riesgo bruto)** | $\sum$ riesgos nominales al stop de **todas** las posiciones ≤ 5–6 % (límite general). Si el régimen fija uno más estricto (p. ej. 2 %), **prevalece el más estricto** | Límite global |
| **Correlación** | Se informa **aparte** (concentración, coberturas demostrables). **Nunca descuenta** el riesgo bruto: dos posiciones del 1 % computan 2 %, estén correlacionadas o no | Evitar riesgo oculto |

**Ejemplo:** capital 50.000 €, riesgo 0,5 % = 250 €. Entrada 100, stop 94 → 6 por acción → 41 acciones (4.100 € de posición, 8,2 % del capital; límite: riesgo). **Contraejemplo corregido:** 10.000 €, 1 %, entrada 100, stop 99,99 → por riesgo saldrían 10.000 acciones (1.000.000 €), pero sin margen la exposición limita a **100 acciones**; riesgo planificado 1 €, no 100 €.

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
| **Volatilidad histórica** | $\sigma = \sqrt{\dfrac{P}{N-1}\sum (\ell_t-\bar\ell)^2}$ ($P$ = 252 bolsa EEUU, 365 cripto 24/7) | Estándar |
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
| **Delta** | $N(d_1)$ | Sensibilidad al precio. A veces se usa como aproximación operativa, pero **no es la probabilidad de acabar ITM**. En el modelo, la probabilidad **neutral al riesgo** de $S_T>K$ es $N(d_2)<N(d_1)$, y tampoco es una probabilidad real. No uses delta para asignar probabilidades a escenarios |
| **Gamma** | $\dfrac{\phi(d_1)}{S\sigma\sqrt T}$ | Cambio de delta |
| **Vega** | $S\phi(d_1)\sqrt T$ | Sensibilidad a la volatilidad |
| **Theta** | $-\dfrac{S\phi(d_1)\sigma}{2\sqrt T} - rKe^{-rT}N(d_2)$ | Decaimiento temporal |
| **Rho** | $KTe^{-rT}N(d_2)$ | Sensibilidad a tipos |

- **Paridad put-call:** $C - P = S - Ke^{-rT}$.
- **Binomial (CRR):** $u = e^{\sigma\sqrt{\Delta t}}$, $d=1/u$, $p=\dfrac{e^{r\Delta t}-d}{u-d}$ (americanas).
- **Movimiento esperado:** straddle ATM ≈ $0{,}8\,S\,\sigma\sqrt{T}$.
- **Interés abierto y GEX:** el OI por strike es participación observable; cada contrato tiene un largo y un corto, así que el OI **no** revela el signo de la posición de los *market makers* ni su gamma neta. Un GEX exige fuente, supuestos de quién está largo/corto, vencimientos y gamma por strike; sin eso, marca "no disponible". El OI alto **no** es por sí solo un imán ni una señal direccional.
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
| **RSI** | $100-\dfrac{100}{1+RS}$, $RS=\dfrac{\text{media subidas}}{\text{media bajadas}}$ (Wilder). Plano = 50; sin bajadas = 100; primeras $3n$ barras = sin señal |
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
| **Fibonacci** | Lineal: $nivel=H-x\,(H-L)$ · Log: $nivel=\exp\big(\ln H - x(\ln H-\ln L)\big)$. Declara la escala |
| **Z-score de precio** | $\dfrac{P-SMA_n}{\sigma_n}$ |
| **Regresión lineal canal** | $\hat y\pm k\,\sigma_{res}$ |

---

## 14. Tabla maestra

| Pregunta | Herramienta | Sección |
|---|---|---|
| ¿Cuánto comprar? | Riesgo fijo limitado por exposición, ATR, ¼ Kelly | 2.7, 5 |
| ¿Dónde pongo el stop? | Estructura + 1,5–3 ATR | 5, 7 |
| ¿Cuál es el rango esperado? | $\sigma\sqrt T$, IV, ATR | 7, 9 |
| ¿Hay tendencia o rango? | ADX, Hurst, Choppiness, HMM | 6, 13 |
| ¿Este edge es real? | t-stat, deflated Sharpe, walk-forward | 3, 12 |
| ¿Cuál es un umbral de pérdida bajo este modelo y cuál es su cola? | VaR (umbral), ES (cola), Monte Carlo, MaxDD. Ninguno es la pérdida máxima posible | 4, 6 |
| ¿Cómo combino activos? | Min-var, riesgo-paridad, HRP | 10 |
| ¿Dos activos se mueven juntos? | Cointegración, spread z-score | 6, 8 |
| ¿Qué probabilidad tiene un escenario? | Bayes, histórico condicionado; solo con muestra y definición de éxito. Sin datos para calibrar: escenarios sin porcentajes | 6 |
| ¿Está caro o barato respecto a su historia? | Z-score, percentil, valor intrínseco | 3 |
| ¿Qué espera el mercado de opciones? | IV, movimiento esperado; GEX solo con datos de posicionamiento | 9 |
| ¿Qué régimen es este? | HMM, volatilidad, tendencia, macro | 6, 7 |

> **Recordatorio:** las fórmulas **ordenan la incertidumbre**, no la eliminan. Si un resultado depende de un único parámetro afinado, desconfía.
