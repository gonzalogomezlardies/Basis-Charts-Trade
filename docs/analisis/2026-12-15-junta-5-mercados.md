# Junta Directiva · Selección y análisis de 5 mercados base (nivel 3, temporalidades largas)

**Fecha de análisis:** 15-dic-2026 · **Datos hasta:** 14-dic-2026 (SPY, TLT, GLD) y 15-dic-2026 intradía (DXY, BTC) · **Marcos:** mensual, semanal, diario.
**Fuentes de datos:** Yahoo Finance vía `yfinance` (precios **ajustados por dividendos**: en SPY, TLT y XLE los niveles pasados difieren algo de los cotizados) · Basis MCP (BTC en Binance: velas, funding, OI, calendario) · contexto macro de prensa (ver fuentes al final; **no verificado**).
**Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.** Es una simulación de estilos ([06](../06-junta-directiva.md)), no son los individuos reales.

---

## 0. Qué falta y cómo afecta

No me dijiste capital, horizonte ni si usas apalancamiento. Por eso **no hay tamaños en euros**: solo riesgo en % y fórmula. Los niveles y los R:R sí son concretos. Si cambias horizonte o apalancamiento, el plan cambia.

---

## 1. Datos y supuestos

### 1.1 Régimen general (dato duro, yfinance)
Casi todo el universo de 18 candidatos está **bajo su media de 200 días y su media de 10 meses**. Excepciones: **dólar (DXY)** muy por encima y **bonos largos (TLT)** pegados a la 200d.

| Activo | Último | vs 200d | vs ATH | 3 meses | 12 meses |
|---|---|---|---|---|---|
| S&P 500 (SPY) | 697,43 | −4,9 % | −10,5 % | −7,7 % | +2,3 % |
| Nasdaq 100 (QQQ) | 631,80 | −7,8 % | −16,8 % | −10,2 % | +1,5 % |
| Oro (GLD) | 335,36 | −15,4 % | −32,4 % | −14,9 % | −14,7 % |
| Bonos 20a+ (TLT) | 82,34 | +0,5 % | −41,1 % | +3,3 % | −2,2 % |
| Dólar (DXY) | 106,04 | +5,4 % | −35,6 % | +5,7 % | +7,8 % |
| Bitcoin | ~45.700 | −34,1 % | −63,3 % | −45,0 % | −36,4 % |
| Petróleo WTI (CL=F) | 76,98 | −14,1 % | −47,0 % | −24,9 % | +34,0 % |
| Cobre | 5,28 | −14,7 % | −22,4 % | −17,9 % | 0,0 % |
| Plata | 37,75 | −35,4 % | −64,3 % | −34,4 % | −34,5 % |

### 1.2 Contexto macro (prensa, sin verificar)
La prensa de la semana del 10–11 dic apunta a: subida de tipos de la Fed de 25 pb con previsiones duras, IPC más alto de lo esperado, probabilidad alta de otra subida en enero, dudas de financiación de IA y dólar en máximos desde abril de 2025. **Cuadra con los datos**: SPY cayó 2,9 % el 10-dic (724,75 → 703,50) y DXY está en su máximo de 52 semanas. Los detalles (probabilidad de subida en enero, caídas exactas del oro y de Bitcoin) varían entre fuentes: tómalos como orientativos.

### 1.3 Calendario ([Basis](https://www.basischarts.com/terminal?symbol=BTCUSDT&exchange=binance&market=futures&tf=1d&src=mcp&via=market_derivatives), fechas oficiales)
Vencimiento trimestral de opciones **25-dic** · Nóminas EEUU **8-ene-2027** · IPC EEUU **13-ene** · FOMC **27-ene** (tentativa).

---

## 2. Cómo se eligieron los 5 mercados

**Universo:** 18 (S&P, Nasdaq, Russell, desarrollados ex-EEUU, emergentes, España, oro, plata, petróleo, cobre, bonos largos, dólar, EURUSD, Bitcoin, Ethereum, energía, tecnología, utilities).
**Criterios** (pesos de la junta): régimen en temporalidad larga (25 %), liquidez y operabilidad (20 %), diversificación frente a los demás (25 %), calidad de niveles y R:R disponible (20 %), relevancia macro hoy (10 %).

**Correlación a 3 años (diaria):** SPY–QQQ 0,95 (duplicado, fuera) · SPY–GLD 0,23 · SPY–TLT 0,12 · SPY–BTC 0,42 · GLD–TLT 0,08 · GLD–BTC 0,22 · TLT–BTC 0,00 · DXY–GLD −0,39 · DXY–SPY −0,01. Los cinco elegidos tienen correlación media baja.

**Seleccionados:**
1. **S&P 500 (SPY)** — el beta de acciones; todo se mide contra él.
2. **Dólar (DXY)** — el único con tendencia fuerte y alcista; condiciona oro, cripto y emergentes.
3. **Bonos largos (TLT)** — tipos; baja correlación y compresión de volatilidad.
4. **Oro (GLD)** — activo monetario en corrección profunda sobre un soporte estructural.
5. **Bitcoin** — liquidez y apetito de riesgo; datos reales de derivados vía Basis.

**Descartados y por qué:** Nasdaq (duplica S&P), plata (volatilidad del 64 %), petróleo (cayó 25 % en 3 meses tras un pico de 119 en marzo; contrato continuo con saltos de rollover; muy dependiente de eventos geopolíticos; **reserva n.º 6**), cobre (cíclico, duplica riesgo de ciclo), Ethereum (corr. 0,84 con BTC), energía (duplica petróleo).

---

## 3. Análisis por mercado

> Zonas, no líneas. Todas las cifras proceden de las series descargadas (swings con fractales: mensual n=6, semanal n=13). Probabilidades: **subjetivas, sin respaldo estadístico**.

### 3.1 S&P 500 (SPY)

| | |
|---|---|
| **Estructura mensual** | Tendencia secular alcista intacta: mínimos crecientes 473,9 (abr-25) → 626,1 (mar-26) → 686,8 (nov-26). Máximo histórico **781,62 (6-oct-26)**. Mensual RSI 57, MACD mensual negativo. |
| **Estructura semanal** | Corrección desde el máximo: −10,5 %. RSI semanal 40, ADX 22 con −DI (34) ≫ +DI (12): vendedores en control. |
| **Soportes (suelos)** | **686,75** (suelo nuevo, 20-nov-26) · **674** (POC de 2 años) · **626,1** (suelo del 30-mar-26, el que separa corrección de cambio de tendencia) · 583,95 / 473,9 (suelos antiguos 2025) · 330,5 (2022). |
| **Resistencias (techos)** | 711–725 (máximos de la última semana, EMA21 725,2) · **731–735: clúster** (SMA200 733,3 + SMA40 semanal 734,3 + SMA10 mensual 731,9 + Fib 0,5 del rebote 734,2) · 745–747 (Fib 0,618 + SMA50) · 781,6 (ATH). |
| **Volume Profile (2 años)** | POC 674,2 · VAL 611,6 · VAH 771,0. El precio está por encima del POC: sin aceptación de precios bajos aún. |
| **Fibonacci** | Macro (log, mín. 2016 → ATH): 0,236 = 551 · 0,382 = 444. Corrección actual: rebote 0,382 = 723 · 0,5 = 734 · 0,618 = 745. |
| **Volatilidad** | ATR diario 13,05 (1,9 %); ATR semanal 23,3. |
| **Setups con R:R ≥ 2** | **Largo:** ninguno (entrada 735, stop 686, objetivo 781,6 = **0,95 R**). **Corto táctico:** entrada en cierre semanal < 686,75 (~684), stop 712, objetivos 626,1 (**2,07 R**) y 584 (3,6 R); riesgo 4,1 % por unidad. |
| **Escenarios (subjetivos)** | Rango 686–735: 40 % · Pérdida de 686 → 626: 40 % · Cierre semanal > 735: 20 %. |
| **Invalida el sesgo bajista** | Cierre semanal > 735 con volumen. **Invalida el alcista secular** | Cierre mensual < 626. |

### 3.2 Dólar (DXY)

| | |
|---|---|
| **Estructura** | Fase alcista fuerte: mínimo 95,55 (27-ene-26) → 98,56 (ago-26) → 106,11 (máx. 52 semanas, 15-dic). RSI semanal 77,6 (sobrecompra), ADX semanal 32 con +DI 36 vs −DI 9. Mensual RSI 61. |
| **Resistencias** | **106,52** (máx. abr-24) · **110,18** (máx. ene-25). Extensiones del último swing: 1,272 = **108,98** · 1,618 = **112,64**. |
| **Soportes** | 104,6 (EMA21) · **103,1** (SMA50) · 101,1 (SMA10 mensual) · **100,6** (SMA200) · 98,56 · 95,55. Retrocesos del último tramo: 0,382 = 102,1 · 0,5 = 100,8. |
| **Volumen** | Índice sin volumen: no hay Volume Profile (usar futuros o UUP si quieres). |
| **Setup con R:R ≥ 2** | **Largo en pullback:** entrada ~104, stop 100,4 (debajo de la 200d), T1 108,98 (**1,4 R**), T2 112,64 (**2,4 R**), T3 110,18 (1,7 R). Riesgo medio por unidad ≈ 3,5 %. |
| **Vehículos** | No cotiza directamente: ETF UUP, futuros DX, o **EURUSD corto** (~57 % del índice). |
| **Escenarios** | Continuación alcista: 45 % · Pausa/corrección a 101–104: 40 % · Giro bajista (cierre semanal < 100,6): 15 %. |
| **Riesgo propio** | Sobrecompra semanal extrema: entrar tras la ruptura, no perseguir. Giro de la Fed o intervención. |

### 3.3 Bonos largos (TLT)

| | |
|---|---|
| **Estructura** | Rango de 2 años: **75,81** (31-oct-26 mín.) a **87,41** (27-feb-26). Precio 82,34, justo en la SMA200 (81,92). ATR diario 0,76 (0,9 %): compresión. ADX semanal 19: sin tendencia. Mensual: MACD plano. |
| **Soportes** | **80,0–80,3** (SMA50 80,04 + SMA100 80,26 + VAL 2 años 80,18) · 77,5–77,9 (mínimos 2024-25) · **75,81** · 71,9 (oct-23, mínimo del ciclo). |
| **Resistencias** | 82,5 (máx. semanal nov-26) · 85,7 (jun-26) · **87,4** (feb-26) · 88,6 (dic-23) · 92–93,4 (2023-24). |
| **Volume Profile (2 años)** | POC 84,1 · VAL 80,2 · VAH 84,8. |
| **Setup con R:R ≥ 2** | **Largo en retroceso:** entrada 80,0–80,5, stop 77,3, T1 85,7 (**1,8 R**), T2 87,4 (**2,4 R**). Riesgo ≈ 3,7 % por unidad. En el centro del rango (hoy) no hay ventaja. |
| **Ruptura** | Cierre semanal > 87,4 → objetivo ~92–93,4. Cierre semanal < 75,8 → 71,9. |
| **Escenarios** | Rango 76–87: 55 % · Ruptura alcista: 20 % · Ruptura bajista: 25 % (la Fed subiendo es viento en contra). |
| **Nota** | Sorprende que TLT suba un 3,3 % en 3 meses con la Fed subiendo tipos: el mercado compra refugio. Confianza baja; si el IPC de enero sorprende al alza, el soporte de 80 cae rápido. |

### 3.4 Oro (GLD)

| | |
|---|---|
| **Estructura** | Parabólico en 2025 (+63,7 %), máximo **509,70 (29-ene-26)** y corrección de −38 % hasta **313,96 (25-nov-26)**. Hoy 335,36, bajo todas sus medias: SMA50 359 · SMA100 378 · SMA200 396. RSI semanal 37, ADX 24 con −DI dominante. |
| **Zona clave (suelo)** | **300–314**: mínimo de nov-26 (313,96) + base de jun-25 (299,9) + POC 2 años (307,5). Perderlo con cierre semanal abre 233–195 (Fib macro 0,5–0,618: 234 y 194). |
| **Suelos antiguos** | 168,3 (oct-23) · 150–157 (2021-22) · 114 (2013). |
| **Resistencias** | **352,6–360** (Fib macro 0,236 + Fib rebote 0,236 + SMA50) · 388,7 (Fib 0,382) · 396 (SMA200) · 411,8 (0,5) · 429,4 (ago-26) · 509,7. |
| **Setups** | **A (contra-tendencia, estilo Wyckoff *spring*):** entrada ~312 tras barrido de 314 y recuperación, stop 292, T1 359 (**2,35 R**), T2 389 (**3,85 R**); riesgo 6,4 % por unidad. **B (confirmación):** cierre semanal > 361, stop 330, T1 389 (0,9 R) / T3 435 (2,4 R): R:R pobre hasta que se acerque. |
| **Escenarios** | Rango 300–360: 45 % · Pérdida de 300 (cae a 230): 30 % · Recuperación sobre 360: 25 %. |
| **Contexto** | Dólar fuerte + Fed subiendo = viento en contra; fue el activo del "refugio" en 2025 y ahora cae con el riesgo: su correlación con el dólar es −0,39. |

### 3.5 Bitcoin

| | |
|---|---|
| **Estructura** | Máximo **126.198 (6-oct-25)** → mínimo **40.864 (5-dic-26)**: −67,6 %. Rebote hasta ~47.600 (cierre semanal). RSI semanal 27–28, mensual 38. Bajo SMA200 (69,4k), EMA50 semanal 74,3k. Mensual MACD −4.574. |
| **Soportes** | **40.864** (mínimo de ciclo hasta hoy) · 28.800 (Fib macro 0,236, débil) · 15.600 (nov-22) · 4.100 (mar-20). |
| **Resistencias** | **51.600** (EMA21) · **63.000** (SMA50) · 69.400 (SMA200) · **73.750** (máx. mar-24, flip) · 87.364 (máx. sep-26) · 126.198. |
| **Volume Profile** | 5 años: POC 64.088 · VAL 58.124 · VAH 105.831: el precio salió por debajo del valor aceptado. |
| **Derivados (Binance, 15-dic)** | Funding **+0,003 %/8h** (neutro, 3 % anual) · Interés abierto **4.864 M$**, el mínimo del último mes (media 5.653 M$): **desapalancamiento**, no exceso · Base −0,02 % · Ratio largos/cortos 2,58 (minoristas aún sesgados a largo, señal contraria débil). |
| **Análogo de ciclo (n=2, poco fiable)** | Cierre de ciclo 2017-18: −84,1 % en 11,9 meses. 2021-22: −77,3 % en 12,4 meses. Ahora: −67,6 % en 14 meses. Sugiere que el suelo puede estar cerca **o** que puede faltar más caída; con dos casos no hay evidencia. |
| **Setup con R:R ≥ 2** | **Largo escalonado:** entrada ~45.000, stop 39.500 (bajo el mínimo), T1 51,6k (**1,2 R**), T2 63k (**3,3 R**), T3 73,75k (**5,2 R**). **Riesgo por unidad ≈ 12 %** y ATR diario ≈ 7 %: tamaño mínimo. |
| **Escenarios** | Rango 40,9k–52k: 45 % · Pérdida de 40,9k (hacia 28–30k): 30 % · Recuperación sobre 63k: 25 %. |
| **Riesgos propios** | Liquidez Fed restrictiva, caídas de acciones tecnológicas, gaps de fin de semana, riesgo de exchange. |
| **Enlace** | [Gráfico en Basis](https://www.basischarts.com/terminal?symbol=BTCUSDT&exchange=binance&market=futures&tf=1d&src=mcp&via=market_candles) |

---

## 4. La Junta opina (voz de cada miembro, estilo simulado)

| Miembro | Veredicto de 2–4 líneas |
|---|---|
| **Jones** (presidente de riesgo) | Casi todo está bajo la 200 días: **no hay largos de acciones, oro ni cripto**. Solo el dólar cumple la regla con claridad; los bonos largos, justo en el límite (+0,5 % sobre la 200d). Riesgo total abierto, máximo 2 % del capital mientras el régimen sea este. |
| **Druckenmiller** | La liquidez se endurece: la Fed sube, el dólar se fortalece. Eso es un viento en contra para oro, cripto y emergentes. Solo concentraría en la idea mejor: **largo dólar**. No diversificar con ideas mediocres. |
| **Buffett** | Mira SPY solo como indicador. Una corrección del 10 % no es una oportunidad si no entiendes qué compras; para oro y Bitcoin no hay flujo de caja que valorar. Bonos largos: no los he valorado con rendimientos reales (no los he consultado), y su duración es un riesgo. Esperar. |
| **Soros** (abogado del diablo) | La narrativa dominante (la Fed seguirá subiendo y el dólar seguirá fuerte) es la que ya recoge el precio. Pregunta: ¿qué pasa si el empleo se rompe en enero? DXY sobrecomprado y Bitcoin en pánico son ideas reflexivas en los dos extremos. |
| **O'Neil** | El mercado está en corrección: **efectivo**. Sin líderes con base ni ruptura. No comprar nada de acciones hasta que el índice recupere la 200d con volumen. |
| **Minervini** | Sin Trend Template cumplido en ningún activo de renta variable. No hay setups; quien opere ahora lo hace con riesgo alto. Esperar la ruptura de 735. |
| **Wyckoff** | SPY está en fase de distribución → declive probable, con zona de causa 686–735. Oro es el candidato a **acumulación** (300–314): vigilar *spring* y su test con volumen bajo. Bitcoin: ¿selling climax el 5-dic con vela larga? Falta el *secondary test*. |
| **Livermore** | No pelees con el precio: dólar arriba, el resto abajo. Compra la fuerza (dólar) o no compres. Con las pirámides: prueba pequeña y añade solo si va a favor. |
| **Raschke** | Para el swing de corto: rebotes en rango (TLT en 80, SPY en 686) con stops ajustados; **no operes Bitcoin con ese tamaño de ATR**. Un plan por activo y un diario. |
| **Gann** (consultivo) | El 50 % del último gran rango de SPY (734) coincide con las medias: nivel de tiempo-precio clave. En BTC, doce meses desde el máximo caen en oct–dic 2026: fecha de giro posible. Sin voto. |

### Mapa de acuerdos y desacuerdos

| Tema | Coinciden | Discrepan |
|---|---|---|
| Acciones largas ahora | Jones, O'Neil, Minervini, Druckenmiller (no) | Raschke (rebotes tácticos) |
| Dólar largo | Jones, Livermore, Druckenmiller | Soros (riesgo de giro) |
| Oro | Wyckoff (acumulación posible) | Jones/Druckenmiller (viento en contra) |
| Bitcoin | Wyckoff/Gann (zona de giro posible) | Jones, Druckenmiller, Raschke (volatilidad y régimen) |
| TLT | Raschke, Buffett (cupón) | Jones (sin tendencia), Soros (Fed) |

**Alerta de la junta:** coinciden en "poco riesgo". Eso suele ser lo cómodo y a veces lo erróneo: Soros señala que en pánico el mejor R:R se concentra justo donde nadie quiere comprar (BTC, oro, SPY bajo 686). La respuesta del presidente de riesgo es que **R:R no es probabilidad**: sin confirmación, el precio puede seguir cayendo.

---

## 5. Síntesis: qué pondría la junta

**Decisión de cartera (condicional, no es una orden):**

| Prioridad | Mercado | Acción | Condición de entrada | Stop | Objetivos | R:R | Tamaño |
|---|---|---|---|---|---|---|---|
| **1** | **Dólar (DXY / UUP / EURUSD corto)** | Largo en retroceso | Compra en 103–104,6 (EMA21–SMA50) con vela de rechazo | 100,4 | 108,98 · 112,64 | 1,4 → 2,4 | 0,5 % de riesgo |
| **2** | **Bonos largos (TLT)** | Largo en el extremo del rango | 80,0–80,5 con rechazo | 77,3 | 85,7 · 87,4 | 1,8 → 2,4 | 0,25–0,5 % |
| **3** | **Oro (GLD)** | **Alerta, sin posición** | *Spring*: barrido de 314 y cierre semanal sobre 314 | 292 | 359 · 389 | 2,35 → 3,85 | 0,25 % (solo con la señal) |
| **4** | **Bitcoin** | **Alerta, sin posición base** | Cierre semanal > 52k **o** *test* del mínimo con volumen menor | 39,5k | 51,6k · 63k · 73,75k | 1,2 → 5,2 | 0,25 % máx. |
| **5** | **S&P 500** | **Sin largos**; corto táctico solo con ruptura | Cierre semanal < 686,75 (corto) · cierre semanal > 735 (revisar largo) | 712 | 626 · 584 | 2,07 → 3,6 | 0,25–0,5 % |

**Reglas de conjunto:**
- **Riesgo total abierto ≤ 2 %** del capital (régimen de shock de tipos). Máximo 3 posiciones. Posiciones inversamente correlacionadas (dólar vs oro/cripto) no suman riesgo igual, pero **no cuentes con la cobertura en un cisne negro**.
- **Hoy, lo que haría:** 100 % de lo comprometido a **esperar**; entradas solo en niveles. Prioridad 1 (dólar) es la única que va **a favor** de tendencia y régimen; la 2 (TLT) es la mejor relación con riesgo definido, con confianza baja.
- **Fórmula de tamaño:** `Unidades = (Capital × riesgo%) / |entrada − stop|`. Ejemplo para 10.000 € y 0,5 % = 50 € de riesgo: con 3,6 puntos de stop en DXY, 14 unidades de un derivado que mueva 1 € por punto, etc. Con apalancamiento, el stop sigue mandando: calcula el peor caso con un gap.
- **Eventos que cambian todo:** NFP 8-ene, IPC 13-ene, FOMC 27-ene. **Reduce a la mitad el tamaño antes de cada uno.**

**Qué haría falta ver para cambiar de opinión:**
- SPY: cierre semanal > 735 con volumen (giro al alza) o < 626 mensual (fin de la corrección y comienzo de mercado bajista).
- DXY: cierre semanal < 100,6 (fin de la tendencia).
- BTC: cierre semanal < 40.864 (próximo soporte relevante 28,8k).
- Oro: cierre semanal < 300 (cae a la zona de 230).

---

## 6. Riesgos y limitaciones

1. **Datos:** `yfinance` es no oficial; precios ajustados por dividendos (SPY/TLT) y contratos continuos (CL=F) tienen artefactos. DXY y BTC incluyen la barra de hoy sin cerrar. Verifica niveles clave en tu plataforma antes de operar.
2. **Régimen:** una Fed subiendo + dólar fuerte + IA bajo presión es un entorno donde las correlaciones suben y la diversificación "de papel" falla.
3. **Probabilidades subjetivas:** no son estadísticas.
4. **Apalancamiento:** no lo incluyas hasta que el plan funcione en papel (Alpaca *paper*).
5. **Cripto:** riesgo de exchange, gaps de fin de semana, regulación.
6. **No sé tu capital, horizonte ni apalancamiento:** el plan de tamaño es genérico.
7. **Sesgo de la junta:** es una simulación; que coincida con tu intuición no la valida.

> **Pregunta incómoda final (Livermore):** *"¿Quieres estar dentro porque ves un nivel, o porque te da miedo perderte el rebote?"*

---

**Fuentes de contexto macro (sin verificar):** [Saxo – Market Quick Take 11-dic-2026](https://www.home.saxo/content/articles/macro/market-quick-take---nosedive-in-global-risk-sentiment-continues---11-december-2026-11122026) · [investingLive – rout en bolsa](https://investinglive.com/news/investinglive-americas-market-news-wrap-a-rout-in-stock-markets/) · [Yahoo Finance – sentimiento cripto](https://finance.yahoo.com/news/crypto-sentiment-hits-extreme-fear-044559245.html)
