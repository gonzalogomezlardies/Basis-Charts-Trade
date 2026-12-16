# 05 · Niveles de análisis de gráficos (1, 2, 3)

Cuando pidas un análisis, indica el nivel. **Si no lo indicas, se aplica el Nivel 2** y se avisa.

| Nivel | Nombre | Cuándo usarlo | Tiempo/volumen |
|---|---|---|---|
| **1** | **Simple** | Vistazo rápido, filtrar candidatos, decidir si merece la pena mirarlo más | ~1 página |
| **2** | **Medio** | Plan de operación normal: sesgo, niveles, entrada, stop, objetivos | ~2–3 páginas |
| **3** | **Completo** | Operaciones grandes, inversión a medio/largo plazo, revisión profunda; "gráfico ultra definido" | Extensa, con todas las capas |

Cada nivel **incluye** el anterior.

**Regla de precedencia de escenarios (única para todo el proyecto):** todo análisis incluye **escenario alternativo e invalidación**. En **N1** basta **una línea** de escenario alternativo con su invalidación, sin R:R preciso si no hay plan. **N2**: escenario principal y alternativo con niveles y R:R si hay plan. **N3**: tres escenarios desarrollados. En los tres casos, si hay más de un escenario: mismo horizonte, evento de resolución (p. ej. primer cierre semanal más allá de X antes de una fecha) y condiciones **mutuamente excluyentes**. **Sin porcentajes** salvo que haya datos para calibrarlos; si se da un juicio subjetivo, se rotula como tal.

**Datos (todos los niveles):** niveles, stops y entradas con la serie **cotizada**; rendimientos y volatilidad con la **ajustada** ([03 §1.3](03-quant-formulas-herramientas.md#13-precauciones-de-datos)). Swings **confirmados** solo si han cerrado las barras posteriores que exige su regla; si no, "provisional". Si una capa no se puede hacer con los datos disponibles, se escribe "no disponible" y **no se rellena**; si faltan capas de N3, el informe se titula "análisis con elementos de nivel 3" y las enumera.

**Invocaciones válidas:** `análisis nivel 1 de AAPL`, `análisis simple de ...`, `análisis nivel 2 de BTC`, `análisis medio de ...`, `análisis nivel 3 de TSLA`, `análisis completo de ...`.

---

## Nivel 1 — Simple (una SMA 200 + estructura de precio)

**Marcos:** diario (+ semanal solo para el sesgo).

**Un solo indicador: la SMA 200 diaria** (filtro de régimen). Necesita ≥ 200 barras; si no hay, se escribe "no disponible" y se sigue solo con la estructura. Sin RSI, sin otras medias y sin indicadores de volumen calculados (las barras de volumen nativas del gráfico pueden estar visibles, pero no se interpretan en N1).

| Capa | Qué incluye |
|---|---|
| Indicador | SMA 200: valor, pendiente y distancia del precio (%) |
| Tendencia | Alcista / bajista / lateral (HH-HL / LH-LL) |
| Suelos y techos | Los **relevantes y confirmados** (históricos, antiguos, nuevos, HL/LL); los no confirmados, rotulados "provisional" |
| Línea de tendencia | La principal (1), solo si la respetan ≥ 2 toques |
| Cajas y flips | Zonas (no líneas) de S/R, incluidos soportes rotos que pasan a resistencia (y viceversa) |
| Fibonacci | 1: swing principal evidente, en la misma escala que el gráfico. Da **zonas de reacción**, no precios objetivo |
| Velas | Última vela relevante (si hay) |
| Resultado | **Sesgo** (alcista/neutro/bajista), **nivel de invalidación**, **escenario alternativo** (una línea), **siguiente zona clave** |
| Riesgo | Aviso estándar de riesgo |

**Reglas de legibilidad (N1):** máximo **12–15 elementos** visibles (cajas, flechas de swing, línea, Fibonacci); sin texto superpuesto; swings provisionales en gris. Los swings se marcan con las reglas de confirmación de [03](03-quant-formulas-herramientas.md) y se conserva la versión con fecha, para no caer en sesgo de retrospectiva ([01 §20](01-marcaciones-grafico.md#20-errores-típicos)).

**Aprobación de la junta (16-dic-2026, simulación de estilos, no asesoramiento):** 5 a favor y 1 en contra (Raschke, que prefiere la EMA 21 para swing). Condiciones: ≤ 15 elementos, un solo Fibonacci y "no disponible" si la SMA 200 no tiene historia. Advertencia de Soros (abogado del diablo): marcar todos los swings con el gráfico ya hecho favorece el sesgo de retrospectiva.

**Formato de salida:**
```
Activo | Marco | Sesgo
SMA 200: valor, pendiente, distancia del precio
Techos: ... Suelos: ... (confirmados / provisionales)
Línea de tendencia: ...
Cajas y flips: ...
Fibonacci (swing X→Y, escala): zonas de reacción ...
Invalidación: ...
Escenario alternativo (una línea, con su nivel): ...
Siguiente zona clave: ...
Fuente y fecha de los datos (y retraso si se conoce): ...
Conclusión en 2 líneas
```

---

## Nivel 2 — Medio

**Marcos:** semanal (contexto) + diario (trabajo) + 4H/1H opcional (entrada).

Todo lo del Nivel 1, más:

| Capa | Qué incluye |
|---|---|
| Medias y volumen | 50 SMA y 21 EMA (la SMA 200 ya viene de N1); barras de volumen + media (¿creciente o decreciente en el último movimiento?) |
| Momentum | RSI(14) de Wilder (zona y divergencia evidente). Primeras 42 barras = sin señal; serie plana = 50 ([03 §2.2](03-quant-formulas-herramientas.md#22-indicadores-básicos)) |
| Contexto | Índice de referencia, sector, VIX/tipos si relevante; fuerza relativa básica |
| Estructura | Todos los swings relevantes con etiquetas (HH/HL/LH/LL); suelos nuevos y antiguos relevantes; dobles suelos/techos |
| S/R | 4–6 zonas con nº de toques y marco; niveles flip; gaps abiertos |
| Medias | 10/40 semanal (40 semanas ≈ 200 días; no confundir con 200 semanas) |
| Volumen | + OBV o CMF; VWAP anclado (1–2: último swing y último evento) |
| Fibonacci | 2–3: retroceso del swing actual + extensiones de objetivo + Fib del swing mayor |
| Patrones | Patrón de gráfico principal (triángulo, base, cuña, HCH…) y velas en zonas clave |
| Indicadores | RSI + MACD o ADX; divergencias |
| Volatilidad | ATR (para stop y tamaño), Bollinger |
| Eventos | Próximos earnings/eventos macro |
| Plan | **Escenario principal y alternativo** con entrada (o rango), stop, objetivos 1–2, R:R según [04 §0](04-escenarios.md) (R ponderado con la peor entrada) y tamaño limitado por riesgo y exposición |
| Confluencia | Checklist 0–10 (editorial, sin calibración) |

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
| **Volumen** | VPVR (POC/VAH/VAL/HVN/LVN) **solo con datos precio-volumen reales** (si no, "no disponible"), AVWAPs múltiples (ciclo, swing, earnings, año), RVOL, OBV/A-D/CMF/MFI, climax/dry-up, VSA |
| **Fibonacci completo** | 4–6 con clusters: macro, swing mayor, swing actual, pullback, proyección ABC, time zones/fan si aportan; armónicos solo si cumplen ratios |
| **Gann / Pitchfork** | Abanico 1×1 (con unidades de precio/tiempo declaradas), 50 %, pitchfork como capas secundarias y heurísticas |
| **Elliott / Wyckoff** | Conteo principal y alternativo con invalidación; fases y eventos |
| **Velas y patrones** | Todas las velas relevantes por zona y los patrones en curso (con medidas) |
| **Indicadores** | 3 (tendencia, momentum, volumen/volatilidad) con divergencias regulares y ocultas en 2 marcos |
| **Pivotes e intradía** | Pivotes, PDH/PDL, PWH/PML, ORB, VWAP + bandas (si hay trade intradía) |
| **SMC (opcional)** | BOS/CHoCH, FVG, OB, liquidez |
| **Contexto** | RS Line, sector, amplitud, VIX, tipos, DXY, COT, sentimiento, estacionalidad |
| **Eventos y fundamentales** | Earnings, dividendos, insiders/13F, short interest, opciones (OI por strike como participación observable; gamma/GEX solo con datos de posicionamiento y supuestos declarados, si no "no disponible"; vencimientos con producto, mercado, fecha y fuente), valor intrínseco |
| **Cuantitativo** | Volatilidad (ATR, HV vs IV; anualizada con los periodos del calendario del instrumento: 252 bolsa EEUU, 365 cripto), rango esperado, z-score, drawdowns históricos del activo (declarando base: máximo de cierre o intradía), correlaciones (método y ventana), régimen |
| **Escenarios** | Alcista / neutro / bajista con horizonte, evento de resolución y condiciones mutuamente excluyentes; **sin porcentajes** salvo calibración; niveles de activación, invalidación, objetivos T1–T3, R:R ([04 §0](04-escenarios.md)), tamaño, gestión |
| **Revisión** | Qué haría cada uno de los 10 inversores (síntesis, [02](02-inversores.md)) y qué cambiaría el escenario |
| **Riesgos** | Eventos, liquidez, concentración, gaps, límites de pérdida y plan de salida |

**Formato de salida:** informe completo con **tabla maestra de niveles** (precio, tipo, marco, antigüedad, nº toques, confluencias, importancia), **mapa de capas por marco**, escenarios, plan y registro de supuestos/datos usados.

---

## Matriz resumen (qué se activa en cada nivel)

| Capa | N1 | N2 | N3 |
|---|:-:|:-:|:-:|
| Tendencia y estructura básica | ✓ | ✓ | ✓ |
| Cajas y flips (S/R en zonas, ≤ 5) | ✓ | | |
| S/R completo (4–6 / todos, con nº de toques) | | ✓ | ✓ |
| Suelos/techos relevantes y confirmados | ✓ | ✓ | ✓ |
| Suelos/techos históricos y antiguos (todos) | | parcial | ✓ |
| Línea de tendencia principal | ✓ | ✓ | ✓ |
| Dobles/triples suelos | | ✓ | ✓ |
| SMA 200 (único indicador de N1) | ✓ | ✓ | ✓ |
| SMA 50 / EMA 21 | | ✓ | ✓ |
| Otras MAs / cinta / Ichimoku | | | ✓ |
| Volumen básico (barras + media) | | ✓ | ✓ |
| OBV/CMF | | ✓ | ✓ |
| AVWAP | | 1–2 | 3–4 |
| Volume Profile (solo con datos reales) | | opcional | ✓ o "no disponible" |
| Fibonacci | 0–1 | 2–3 | 4–6 + clusters |
| Gann / Pitchfork | | | ✓ |
| Elliott / Wyckoff | | | ✓ |
| Velas | última | zonas clave | todas relevantes |
| Patrones de gráfico | | principal | todos |
| Indicadores | solo SMA 200 | + RSI + MACD/ADX | 3 con divergencias |
| Marcos | D (+W) | W + D (+4H/1H) | M + W + D + 4H + 1H |
| Contexto de mercado/sector | | ✓ | ✓ + macro |
| Eventos / earnings | | próximos | todos + opciones |
| Cuantitativo (z-score, vol., régimen) | | ATR | completo |
| Escenarios y plan | sesgo + invalidación + 1 línea alternativa | 2 escenarios + R:R | 3 escenarios (sin % salvo calibración) + gestión |
| Checklist de confluencia (sin calibración) | | ✓ | ✓ |

> **Siempre** (cualquier nivel): fuente y fecha de los datos (serie cotizada/ajustada), invalidación explícita, escenario alternativo, riesgos y aviso de riesgo.
