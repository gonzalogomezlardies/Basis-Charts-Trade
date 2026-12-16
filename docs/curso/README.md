# Curso aplicado: analizar un gráfico completo y aprender haciéndolo

> Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.

## Objetivo

Aprender a analizar un gráfico de punta a punta (contexto, estructura, niveles, indicadores, escenarios, invalidación, riesgo) **haciéndolo sobre activos reales**, con cada lección terminada en un informe comprobable. Operar queda para más adelante, cuando el análisis sea repetible.

## Activos del curso

| Activo | Fuente de datos (estado a 16-dic-2026) | Limitación |
|---|---|---|
| **Bitcoin (BTC-USD)** | Snapshot del repo `data/snapshots/2026-12-14` (Yahoo, diario, cotizado y ajustado) | Cotiza 24/7: medias y ATR con 365 días de anualización |
| **S&P 500 (SPY)** | Snapshot del repo (ETF como proxy del índice) | El índice (SPX) no está disponible sin Basis Founders |
| **Nasdaq 100 (QQQ)** | Snapshot del repo (proxy) | Correlación ~0,95 con SPY: sirve para comparar, no como segunda idea |
| **Oro (GLD)** | Snapshot del repo (ETF como proxy) | XAU/USD spot no está disponible sin Founders |
| **Microsoft (MSFT)** | Solo perpetuo MSFTUSDT en Bybit (Basis), **233 velas** | No es la acción en bolsa; historia insuficiente para estadística |

**Regla de honestidad del curso:** cada lección indica la fuente y la fecha del último cierre. Si un activo no tiene datos suficientes, la lección lo dice y no rellena la capa con suposiciones.

## Progresión (de simple a completo)

El método sigue los niveles de [docs/05-niveles-analisis.md](../05-niveles-analisis.md):

| Módulo | Nivel | Qué aprendes | Activo de práctica |
|---|---|---|---|
| 1 | Nivel 1 (simple) | Tendencia, medias, RSI, volumen, invalidación | BTC |
| 2 | Nivel 1 (simple) | Swings confirmados vs provisionales | SPY |
| 3 | Nivel 2 (medio) | Zonas de soporte/resistencia, Fibonacci en escala log, ATR para stop | GLD |
| 4 | Nivel 2 (medio) | Escenarios condicionales con evento de resolución | QQQ |
| 5 | Nivel 2 (medio) | Contexto: correlaciones y régimen entre activos | MSFT (solo perpetuo) |
| 6 | Nivel 3 (completo) | Multi-marco (semanal + diario), tabla maestra de niveles, revisión | BTC y SPY |

Cada módulo se hace en este orden: **1) datos y fecha · 2) estructura · 3) niveles · 4) indicadores · 5) escenarios · 6) invalidación y riesgos.** Luego se compara la predicción con lo que pasó en las siguientes velas, sin rehacer el análisis para que encaje.

## Cómo se trabaja cada lección

1. Se escribe el análisis **antes** de mirar lo que pasó después.
2. Se usa solo la serie cotizada para niveles y stops; la ajustada solo para rendimientos y volatilidad.
3. Solo se cuentan swings **confirmados** (orden N con N barras posteriores cerradas). Lo demás es "provisional".
4. Se da un escenario principal y uno alternativo, cada uno con horizonte y condición de resolución.
5. Sin porcentajes de probabilidad: no hay muestra para calibrarlos. Un juicio subjetivo se rotula como tal.
6. Al final, un registro de lo que acertó y lo que no, y por qué.

## Herramientas

- `tools/bct.py`: medias, RSI, ATR, MACD, swings confirmados, Fibonacci, R:R y tamaño de posición. Probado con `pytest tests/`.
- `data/snapshots/2026-12-14/`: datos congelados para reproducir las lecciones.

## Lecciones

- [Lección 1 · Bitcoin, análisis simple y primer escenario](01-btc-nivel-1.md)
