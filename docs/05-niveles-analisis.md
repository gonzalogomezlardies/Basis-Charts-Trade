# 05 · Niveles de análisis de gráficos (1, 2, 3)

Cuando pidas un análisis, indica el nivel. **Si no lo indicas, se aplica el Nivel 2** y se avisa.

| Nivel | Nombre | Cuándo usarlo | Tiempo/volumen |
|---|---|---|---|
| **1** | **Simple** | Vistazo rápido, filtrar candidatos, decidir si merece la pena mirarlo más | ~1 página |
| **2** | **Medio** | Plan de operación normal: sesgo, niveles, entrada, stop, objetivos | ~2–3 páginas |
| **3** | **Completo** | Operaciones grandes, inversión a medio/largo plazo, revisión profunda; "gráfico ultra definido" | Extensa, con todas las capas |

Cada nivel **incluye** el anterior.

**Invocaciones válidas:** `análisis nivel 1 de AAPL`, `análisis simple de ...`, `análisis nivel 2 de BTC`, `análisis medio de ...`, `análisis nivel 3 de TSLA`, `análisis completo de ...`.

---

## Nivel 1 — Simple

**Marcos:** diario (+ semanal solo para el sesgo).

| Capa | Qué incluye |
|---|---|
| Tendencia | Alcista / bajista / lateral (HH-HL / LH-LL) |
| Niveles | Los 2–3 soportes y resistencias más cercanos (zonas) y el último suelo/techo |
| Medias | 50 y 200 SMA (posición del precio y pendiente) |
| Volumen | Barras + media; ¿volumen creciente o decreciente en el último movimiento? |
| Momentum | RSI(14) (zona y divergencia evidente) |
| Velas | Última vela relevante (si hay) |
| Fibonacci | 0–1 (solo el swing principal si es evidente) |
| Resultado | **Sesgo** (alcista/neutro/bajista), **nivel de invalidación**, **siguiente zona clave** |
| Riesgo | Aviso estándar de riesgo |

**Formato de salida:**
```
Activo | Marco | Sesgo
Tendencia: ...
Soportes: ... Resistencias: ...
MAs / Volumen / RSI: ...
Invalidación: ...
Conclusión en 2 líneas
```

---

## Nivel 2 — Medio

**Marcos:** semanal (contexto) + diario (trabajo) + 4H/1H opcional (entrada).

Todo lo del Nivel 1, más:

| Capa | Qué incluye |
|---|---|
| Contexto | Índice de referencia, sector, VIX/tipos si relevante; fuerza relativa básica |
| Estructura | Todos los swings relevantes con etiquetas (HH/HL/LH/LL); suelos nuevos y antiguos relevantes; dobles suelos/techos |
| S/R | 4–6 zonas con nº de toques y marco; niveles flip; gaps abiertos |
| Medias | 21 EMA, 50/200 SMA, 10/40 semanal |
| Volumen | + OBV o CMF; VWAP anclado (1–2: último swing y último evento) |
| Fibonacci | 2–3: retroceso del swing actual + extensiones de objetivo + Fib del swing mayor |
| Patrones | Patrón de gráfico principal (triángulo, base, cuña, HCH…) y velas en zonas clave |
| Indicadores | RSI + MACD o ADX; divergencias |
| Volatilidad | ATR (para stop y tamaño), Bollinger |
| Eventos | Próximos earnings/eventos macro |
| Plan | **Escenario principal y alternativo** con entrada, stop, objetivos 1–2, R:R y tamaño sugerido por riesgo |
| Confluencia | Puntuación 0–10 |

**Formato de salida:** informe con secciones (contexto, estructura, niveles, indicadores, escenarios, plan, riesgos) y tabla de niveles.

---

## Nivel 3 — Completo ("ultra definido")

**Marcos:** mensual, semanal, diario, 4H, 1H (y 15m solo para el gatillo).

Todo lo del Nivel 2, más:

| Capa | Qué incluye |
|---|---|
| **Mensual / histórico** | ATH/ATL, suelos y techos históricos, suelos antiguos con año, ciclos, tendencia secular, **Fib macro en escala log** |
| **Estructura completa** | Todos los suelos (histórico, antiguo, nuevo, HL/LL, dobles, triples, redondeados, V, capitulación, de gap, de volumen, dinámicos) y techos equivalentes |
| **Líneas** | Tendencia mayor/menor, canales (paralelo y regresión), abanicos, cuñas, triángulos, banderas |
| **Medias** | Todas las relevantes: SMA/EMA/WMA/HMA/KAMA/VWMA, cinta, Ichimoku |
| **Volumen** | VPVR (POC/VAH/VAL/HVN/LVN), AVWAPs múltiples (ciclo, swing, earnings, año), RVOL, OBV/A-D/CMF/MFI, climax/dry-up, VSA |
| **Fibonacci completo** | 4–6 con clusters: macro, swing mayor, swing actual, pullback, proyección ABC, time zones/fan si aportan; armónicos solo si cumplen ratios |
| **Gann / Pitchfork** | Abanico 1×1, 50 %, pitchfork como capas secundarias |
| **Elliott / Wyckoff** | Conteo principal y alternativo con invalidación; fases y eventos |
| **Velas y patrones** | Todas las velas relevantes por zona y los patrones en curso (con medidas) |
| **Indicadores** | 3 (tendencia, momentum, volumen/volatilidad) con divergencias regulares y ocultas en 2 marcos |
| **Pivotes e intradía** | Pivotes, PDH/PDL, PWH/PML, ORB, VWAP + bandas (si hay trade intradía) |
| **SMC (opcional)** | BOS/CHoCH, FVG, OB, liquidez |
| **Contexto** | RS Line, sector, amplitud, VIX, tipos, DXY, COT, sentimiento, estacionalidad |
| **Eventos y fundamentales** | Earnings, dividendos, insiders/13F, short interest, opciones (OI, max pain, gamma), valor intrínseco |
| **Cuantitativo** | Volatilidad (ATR, HV vs IV), rango esperado, z-score, drawdowns históricos del activo, correlaciones, régimen |
| **Escenarios** | Alcista / neutro / bajista con **probabilidades razonadas** (no certezas), niveles de activación, invalidación, objetivos T1–T3, R:R, tamaño, gestión |
| **Revisión** | Qué haría cada uno de los 10 inversores (síntesis, [02](02-inversores.md)) y qué cambiaría el escenario |
| **Riesgos** | Eventos, liquidez, concentración, gaps, límites de pérdida y plan de salida |

**Formato de salida:** informe completo con **tabla maestra de niveles** (precio, tipo, marco, antigüedad, nº toques, confluencias, importancia), **mapa de capas por marco**, escenarios, plan y registro de supuestos/datos usados.

---

## Matriz resumen (qué se activa en cada nivel)

| Capa | N1 | N2 | N3 |
|---|:-:|:-:|:-:|
| Tendencia y estructura básica | ✓ | ✓ | ✓ |
| S/R cercanos (2–3) | ✓ | | |
| S/R completo (4–6 / todos) | | ✓ | ✓ |
| Suelos/techos históricos y antiguos | | parcial | ✓ |
| Dobles/triples suelos | | ✓ | ✓ |
| MAs 50/200 | ✓ | ✓ | ✓ |
| Otras MAs / cinta / Ichimoku | | EMA 21 | ✓ |
| Volumen básico | ✓ | ✓ | ✓ |
| OBV/CMF | | ✓ | ✓ |
| AVWAP | | 1–2 | 3–4 |
| Volume Profile | | opcional | ✓ |
| Fibonacci | 0–1 | 2–3 | 4–6 + clusters |
| Gann / Pitchfork | | | ✓ |
| Elliott / Wyckoff | | | ✓ |
| Velas | última | zonas clave | todas relevantes |
| Patrones de gráfico | | principal | todos |
| Indicadores | RSI | RSI + MACD/ADX | 3 con divergencias |
| Marcos | D (+W) | W + D (+4H/1H) | M + W + D + 4H + 1H |
| Contexto de mercado/sector | | ✓ | ✓ + macro |
| Eventos / earnings | | próximos | todos + opciones |
| Cuantitativo (z-score, vol., régimen) | | ATR | completo |
| Escenarios y plan | sesgo + invalidación | 2 escenarios + R:R | 3 escenarios + prob. + gestión |
| Puntuación de confluencia | | ✓ | ✓ |

> **Siempre** (cualquier nivel): fuente y fecha de los datos, invalidación explícita y aviso de riesgo.
