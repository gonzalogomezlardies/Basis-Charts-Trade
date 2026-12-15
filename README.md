# Basis Charts Trade — README de apoyo al proyecto

Este README es la **guía de apoyo y referencia** de todo el proyecto: qué marcar en un gráfico, quién y cómo lo hacía mejor, qué fórmulas y herramientas usar y cómo actuar en cada escenario. Cualquier análisis de gráficos del proyecto debe apoyarse en estos documentos.

## Aviso de riesgo

> **Léelo antes de usar nada de esto.**
>
> - Este material es **educativo y de referencia**. **No es asesoramiento financiero**, ni una recomendación de compra o venta.
> - **Invertir y operar conlleva riesgo de pérdida, incluida la totalidad del capital** y, con apalancamiento, más que el capital. Los resultados pasados (de los inversores aquí descritos o de cualquier backtest) **no garantizan resultados futuros**.
> - **Ninguna marca, indicador o fórmula predice el mercado.** Dan probabilidades, niveles y control del riesgo, no certezas.
> - Muchas cifras históricas de los inversores son autoreportadas o no auditadas y sufren **sesgo de supervivencia**.
> - **Siempre se debe contar con asesoramiento** profesional independiente adecuado a tu situación (objetivos, horizonte, fiscalidad, tolerancia al riesgo), y operar solo con dinero que puedas permitirte perder.
> - Todo análisis que genere este proyecto **debe incluir los riesgos**, la **invalidación** de la tesis y el **aviso** anterior.

## Contenido

| Doc | Qué contiene |
|---|---|
| [docs/01-marcaciones-grafico.md](docs/01-marcaciones-grafico.md) | **Catálogo completo de marcas**: suelos (históricos, antiguos, nuevos, dobles…), techos, líneas, todas las medias móviles, volumen, VWAP/Volume Profile, **Fibonacci completo (cuántos, dónde, cuándo)**, Gann, pitchfork, Elliott, Wyckoff, todas las velas, patrones, indicadores, pivotes, SMC, contexto, eventos, multi-temporalidad, protocolo del "gráfico ultra definido" y **qué marca cada uno de los 10 inversores** |
| [docs/02-inversores.md](docs/02-inversores.md) | **Los 10 inversores**: historial, grandezas, fracasos, estilo, decisiones, lecciones |
| [docs/03-quant-formulas-herramientas.md](docs/03-quant-formulas-herramientas.md) | **Quant finance aplicada**: conexión a Yahoo Finance y otras fuentes, código Python probado, fórmulas (rendimientos, riesgo, tamaño, series temporales, volatilidad, opciones, carteras, ML) y **cuándo usar cada una** |
| [docs/04-escenarios.md](docs/04-escenarios.md) | **Cómo actuar** ante 24 escenarios de mercado, de posición y psicológicos; checklist y plantilla del plan |
| [docs/05-niveles-analisis.md](docs/05-niveles-analisis.md) | **Niveles de análisis 1 / 2 / 3** y qué incluye cada uno |
| [docs/06-junta-directiva.md](docs/06-junta-directiva.md) | **La Junta Directiva**: los 10 inversores como consejo de consulta. Repite fichas y marcaciones y añade por cada uno **cómo decide** (entrada, tamaño, stop, salida, cuándo no operar), **su carácter y cómo te habla**, qué te preguntaría y qué te reprocharía; roles, voto, mapas de acuerdos/desacuerdos y protocolo de comité de riesgo |
| [docs/analisis/2026-12-15-junta-5-mercados.md](docs/analisis/2026-12-15-junta-5-mercados.md) | **Primer análisis real de la junta**: selección de 5 mercados base (SPY, DXY, TLT, oro, Bitcoin) con análisis nivel 3 en temporalidades largas, datos de Yahoo Finance y Basis, y plan condicional |
| [CLAUDE.md](CLAUDE.md) | Instrucciones para que Claude aplique estos niveles y reglas en este repositorio |

## Los 10 inversores de referencia

| Clásicos | Modernos (más gráfico) |
|---|---|
| Jesse Livermore | Paul Tudor Jones |
| Richard Wyckoff | Stanley Druckenmiller |
| W.D. Gann | William O'Neil |
| Warren Buffett | Mark Minervini |
| George Soros | Linda Raschke |

Nota: Buffett y Soros no son "de gráfico"; se incluyen por resultados y como contrapeso fundamental/macro. Gann y varias cifras del grupo no están verificadas de forma independiente: ver [02](docs/02-inversores.md).

## La Junta Directiva (consulta)

Los 10 inversores funcionan como **consejo al que se le hacen preguntas**: [docs/06-junta-directiva.md](docs/06-junta-directiva.md). Presidente de riesgo: Paul Tudor Jones (con veto); Gann es consultivo, sin voto; Soros hace de abogado del diablo.

| Invocación | Qué hace |
|---|---|
| `junta: [pregunta]` | Responden los miembros relevantes, con síntesis y desacuerdos |
| `junta completa: [pregunta]` | Los 10 |
| `pregunta a Minervini: [pregunta]` | Solo ese miembro |
| `junta en modo comité de riesgo: [operación]` | Jones, Druckenmiller, Buffett, Wyckoff y Raschke evalúan la operación |
| `junta sobre [activo] nivel [1/2/3]` | Análisis del nivel indicado con la lectura de cada miembro |

**Es una simulación de estilos inspirada en su trayectoria pública; no son ellos ni hay citas literales.** Sirve para forzar preguntas incómodas, no como autoridad. La unanimidad no es evidencia.

## Niveles de análisis (resumen)

Al pedir un análisis, indica el nivel (por defecto, nivel 2):

| Nivel | Nombre | Resumen |
|---|---|---|
| **1** | Simple | Tendencia, 2–3 S/R, MA 50/200, volumen, RSI, sesgo e invalidación |
| **2** | Medio | + contexto, estructura completa, S/R 4–6, 2–3 Fibonacci, AVWAP, patrones, RSI + MACD/ADX, escenarios y plan con R:R |
| **3** | Completo | + mensual/histórico, todos los suelos y techos, Fib completo en clusters, todas las MAs, Volume Profile, Gann/Elliott/Wyckoff, velas y patrones, cuantitativo, eventos/opciones, 3 escenarios con probabilidades |

Detalle y matriz: [docs/05-niveles-analisis.md](docs/05-niveles-analisis.md).

Ejemplos: `análisis nivel 1 de AAPL` · `análisis medio de BTC-USD` · `análisis completo de TSLA`.

## Reglas del proyecto

1. **Riesgo primero:** riesgo por operación fijo (0,25–1 %), stop antes de entrar, R:R ≥ 2:1.
2. **Con el marco mayor**; confluencia ≥ 7/10 para setups de calidad.
3. **Zonas, no líneas**; escala logarítmica en rangos amplios.
4. **Cuantos más datos, mejor**, pero cada marca debe responder una pregunta (entrada, stop, objetivo, fase).
5. **Siempre** indicar fuente y fecha de los datos, escenarios alternativos e invalidación.
6. **Nunca** presentar una predicción como certeza ni omitir los riesgos.

## Inicio rápido (datos)

```bash
pip install yfinance pandas numpy scipy statsmodels matplotlib mplfinance
```

```python
import yfinance as yf
df = yf.download("AAPL", start="2015-01-01", auto_adjust=True, progress=False)
```

Funciones de indicadores, swings, dobles suelos, Fibonacci, Volume Profile, pivotes y métricas de riesgo en [docs/03](docs/03-quant-formulas-herramientas.md#2-código-base). `yfinance` es **no oficial**: valida los datos críticos con otra fuente.

## Estado

Documentación v1. Pendiente: implementación de herramientas de código en el repo y pruebas con datos reales.
