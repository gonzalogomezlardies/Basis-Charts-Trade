# 07 · Rutina del trader (todos los mercados)

> Procedimiento de trabajo paso a paso: qué marcar, qué esperar, qué alerta poner y qué hacer cuando salta. Se apoya en [01 §17](01-marcaciones-grafico.md#17-multi-temporalidad), [04 §0](04-escenarios.md#0-reglas-que-se-aplican-siempre) y [05](05-niveles-analisis.md). Es un método de trabajo, no consejo financiero ni una ventaja demostrada. **Sin porcentajes de probabilidad.**

## 0. Convenciones de esta rutina

- **Colores en OpenMarket (preferencia del usuario, anula la tabla de [01 §0](01-marcaciones-grafico.md#0-principios-y-convenciones)):** techo = **verde**, suelo = **rojo**, pivote/equilibrio = ámbar o amarillo, resistencia con rechazo = naranja, entrada = azul, SL = magenta, TP = turquesa.
- **Confirmación = cierre de vela.** Una mecha no rompe nada. Solo barras cerradas y swings confirmados ([01 §1.1](01-marcaciones-grafico.md#11-qué-es-un-swing)); lo demás es "provisional".
- **Niveles = zonas**, aunque en el gráfico se dibuje una línea por zona (se anota el rango en la etiqueta).
- **Jerarquía:** el marco mayor manda; el menor solo da el gatillo ([01 §17](01-marcaciones-grafico.md#17-multi-temporalidad)).
- **Datos:** fuente y fecha siempre; volumen "no disponible" si la fuente lo trae incompleto (Yahoo lo trae a 0 en muchas velas de 1 h).

## 1. Las 12 etapas de la rutina

| # | Etapa | Qué haces | Salida |
|---|---|---|---|
| 1 | **Elegir mercado** | Un solo mercado y un solo vehículo (ticker, exchange, moneda). Ver §3 para las diferencias por mercado | Activo y horario de trabajo |
| 2 | **Contexto y calendario** | Eventos en las próximas 24–48 h (macro, earnings, vencimientos, festivos); estado de volatilidad | Lista de eventos y "operar / reducir / no operar" |
| 3 | **Marco mayor (semanal y diario)** | Tendencia por estructura (HH/HL o LH/LL), posición frente a SMA 50/200, RSI. Decide el **sesgo**: alcista, bajista o neutro | Sesgo y qué lado va "con la tendencia" |
| 4 | **Niveles (4 h y 1 h)** | Swings confirmados de orden alto: 3–4 techos y 3–4 suelos por encima y por debajo del precio. Máximos y mínimos de 24 h, 7 d | Lista de techos y suelos con fecha y estado (confirmado/provisional) |
| 5 | **Los 3 números** | **Techo** inmediato, **pivote** (VWAP anclado en el último suelo o techo mayor, o equilibrio del rango) y **suelo** inmediato; más las **invalidaciones** | 3 números y 2 invalidaciones |
| 6 | **Escenarios y plan** | Una tabla "si pasa X, haz Y" con entrada, SL, TP1/TP2 y R:R ponderado con la **peor** entrada ([04 §0](04-escenarios.md#0-reglas-que-se-aplican-siempre)). Sin R:R ≥ 2, **sin operación** | Plan escrito ([04 §5](04-escenarios.md#5-plantilla-del-plan-de-operación)) |
| 7 | **Tamaño** | Tamaño = mínimo entre el permitido por riesgo al SL y por exposición. Contra la tendencia mayor, mitad de tamaño | Cantidad y riesgo en € y % |
| 8 | **Marcar en el gráfico** | Líneas con texto corto de acción ("cierre 1 h arriba: compra"), solo las necesarias (≤ 10 por marco) | Gráfico limpio con el plan |
| 9 | **Alertas** | Una alerta por nivel de la tabla (§2). La alerta **avisa**, no decide | Alertas activas |
| 10 | **Esperar** | No operar entre niveles. No cambiar el plan por impulso | Nada que hacer |
| 11 | **Cuando salta la alerta** | Protocolo de gatillo (§4): ir a 15 m, esperar el **cierre** de la vela, comprobar checklist y R:R | Entrar, esperar o descartar |
| 12 | **Gestionar y registrar** | +1 R: SL a break-even si la estructura lo permite; +2 R: parcial y SL bajo el último swing; sin SL movido a peor; registro de la operación y revisión semanal ([04 §2](04-escenarios.md#2-escenarios-sobre-tu-posición)) | Diario de operaciones |

## 2. Alertas: qué poner y qué hacer cuando saltan

Una alerta es un **aviso de precio**: el precio cruzó un nivel. La decisión se toma después, con el cierre de la vela del marco indicado.

| Alerta | Dónde | Cuando salta, haces… |
|---|---|---|
| **Aproximación** | 0,5 ATR antes del techo, del pivote o del suelo | Abrir el gráfico, preparar el plan y bajar a 15 m. No operar todavía |
| **Techo** | Máximo de 20 velas / techo confirmado | Esperar el **cierre de 1 h**: arriba con volumen creíble = plan de ruptura; rechazo y vuelta dentro = plan de rechazo |
| **Pivote** | VWAP anclado / equilibrio | Cierre de 1 h debajo = plan bajista; encima = se mantiene el sesgo |
| **Suelo** | Mínimo de 20 velas / suelo confirmado | Cierre de 1 h debajo = plan de pérdida del suelo; rebote con vela de 15 m cerrada y R:R ≥ 2 = plan de compra |
| **Invalidación** | 44.600 en el ejemplo (SL del largo) o la del plan activo | Sales o descartas el plan sin discutir |

**Ejecución automática de órdenes:** hoy no es posible desde estas herramientas. La cuenta de paper de OpenMarket no está disponible para agentes, y `order_place` envía a un exchange real (Hyperliquid, Binance, Bybit o Lighter). Alpaca paper devolvió 401 desde la sesión en la nube. Una alerta avisa; entrar y poner el SL en el broker lo haces tú, o un bot propio (no incluido en este proyecto).

## 3. Diferencias por mercado

Se aplican las mismas 12 etapas. Lo que cambia:

| Mercado | Qué cambia | Dónde mirar |
|---|---|---|
| **Cripto (perpetuos)** | Opera 24/7, no hay cierre diario único: define la hora de cierre de vela (UTC). Hay **funding** entre largos y cortos (periódico, p. ej. cada 8 h, según el exchange) y **liquidación** por margen: con apalancamiento, un movimiento contrario moderado puede liquidar toda la garantía. Volatilidad anualizada con 365 periodos ([05](05-niveles-analisis.md)) | Funding, open interest, liquidaciones, calendario macro |
| **Acciones y ETF de EE. UU.** | Sesión regular 9:30–16:00 ET; hay pre y post mercado con menos liquidez, y gaps de apertura. Earnings y festivos (p. ej. cierre anticipado a las 13:00 ET el 24-dic-2026). La regla del *pattern day trader* y su mínimo de 25.000 $ fue sustituida por un estándar de margen intradía con efecto desde junio de 2026 (con implantación escalonada hasta oct-2027): **confirma con tu broker** | Calendario de resultados, VIX, sector, horario del broker |
| **Forex** | Sesiones asiática, europea y americana; el solapamiento Londres–Nueva York concentra la mayor actividad (aprox. 12:00/13:00–16:00/17:00 UTC según horario de verano). Más actividad no implica más volatilidad ni menos spread: pesan más los datos macro programados | Calendario macro, tipos, DXY |
| **Índices y futuros** | Apertura, cierre y rango de apertura. Eventos macro (FOMC, CPI, NFP). Algunos datos (CME, OPRA, Cboe) son solo de visualización en OpenMarket y no se leen por herramienta | VIX, amplitud, calendario |
| **Materias primas** | Sesiones del mercado físico, inventarios y vencimientos de contrato | Calendario de informes, curva de futuros |

## 4. Protocolo de gatillo (cuando salta una alerta)

1. **No entrar a ciegas.** Abrir el marco de 1 h y localizar el nivel que saltó.
2. **Esperar el cierre de la vela de 1 h.** Si no ha cerrado, no hay decisión.
3. **Bajar a 15 m** y buscar el patrón del plan: rechazo con mecha y cierre de vuelta, ruptura con retest, o cambio de estructura confirmado.
4. **Comprobar:** volumen (si es fiable), RSI y MACD de 15 m a favor, no hay evento en los próximos 30 min.
5. **Fijar el SL** fuera de la zona del nivel, no pegado ([04 §0](04-escenarios.md#0-reglas-que-se-aplican-siempre)).
6. **Calcular R:R ponderado con la peor entrada.** Menos de 2: se descarta.
7. **Calcular el tamaño** por riesgo y exposición. Salida 0 = no hay operación.
8. **Responder la checklist** ([04 §4](04-escenarios.md#4-checklist-previo-a-cada-operación)). Si algún punto es "no", no se entra.

## 5. Preguntas que Claude te hará

Antes de proponer cualquier plan, Claude necesita estas respuestas. Si faltan, no inventa:

1. ¿Qué mercado y qué instrumento (ticker, exchange, moneda)?
2. ¿Cuánto capital y en qué moneda? ¿La cuenta es simulada o real?
3. ¿Qué riesgo por operación aceptas (0,25–1 %) y cuál es tu límite de pérdida diaria?
4. ¿Qué horizonte: intradía, varios días o semanas?
5. ¿Puedes usar apalancamiento y cuál es el máximo que toleras? (Calcula el peor caso con gap o liquidación; si no lo toleras, no.)
6. ¿Hay eventos tuyos en las próximas horas (no podrás mirar el gráfico) o del mercado?
7. ¿Estás tranquilo y descansado? (Es la regla 9 de [04 §0](04-escenarios.md#0-reglas-que-se-aplican-siempre).)

Cuando salta una alerta, Claude pregunta: ¿qué cerró la vela de 1 h?, ¿ya tienes posición abierta?, ¿cuál es tu tamaño actual?, ¿hay evento en 30 min?

## 6. Reparto de tareas

| Tarea | Claude | Tú |
|---|---|---|
| Descargar datos y calcular niveles, indicadores y R:R | ✓ (fuente y fecha declaradas) | Revisar |
| Dibujar líneas y textos en OpenMarket | ✓ | Ajustar si estorban |
| Crear alertas | ✓, **con tu confirmación** | Confirmar |
| Decidir entrar | Propone el plan | **Decides y ejecutas** |
| Poner SL y TP en el broker | ✗ (sin conexión de órdenes hoy) | ✓ |
| Vigilar 24/7 | ✗ (sesión en la nube, no persistente) | Alertas; o bot propio |
| Registro y revisión semanal | Ayuda a analizarlo | ✓ |

## 7. Ejemplo resuelto: BTC, 17-dic-2026 (Yahoo BTC-USD, hasta las 22:15 UTC)

- **Marco mayor:** semanal y diario bajistas (precio muy bajo SMA 50/200; RSI semanal 26 y diario 27, en sobreventa). Sobreventa no es señal de compra.
- **4 h:** máximos más bajos (51.015 → 48.665) y mínimos más bajos (hasta 42.485).
- **3 números en 1 h:** techo 46.483, pivote 45.423, suelo 44.738. Invalidaciones: 46.950 (ventas) y 44.600 (compras).

| Plan | Condición | Entrada | SL | TP1 / TP2 | R:R | Tamaño |
|---|---|---|---|---|---|---|
| Venta por rechazo | 46.440–46.750, confluencia SMA 50 de 4 h y SMA 200 de 1 h | hasta 46.400 | 46.950 | 45.450 / 44.700 | 2,41 | 1/1 |
| Venta por pérdida del pivote | Cierre de 1 h < 45.423 | hasta 45.350 | 45.800 | 44.738 / 43.900 | 2,29 | 1/1 |
| Compra por rebote | Rechazo de 15 m en ≤ 45.358 | ≤ 45.358 | 44.600 | 46.400 / 47.350 | 2,0 | 1/2 |
| Compra por ruptura | Cierre de 1 h > 46.483 con volumen creíble | hasta 46.550 | 45.900 | 47.271 / 48.665 | 2,18 | 1/2 |

"1/1" = tamaño que sale de arriesgar el porcentaje fijado; "1/2" = la mitad, porque va contra la tendencia mayor. Los SL son un supuesto de este ejemplo y se calculan con `tools/bct.py` (`r_ponderado`).

## 8. Limitaciones

- Yahoo Finance es una fuente no oficial, con límites de peticiones (HTTP 429) y volumen incompleto en velas de 1 h; las diferencias con Binance Futures son de decenas de puntos en BTC.
- Los marcos de 15 m y menores tienen más ruido y más peso de comisiones y deslizamiento: sin nivel de un marco mayor y sin gatillo, no hay operación.
- Las cifras de tamaño y de SL son puntos de partida a calibrar con tu historial. Sin registro, no hay forma de saber si el método funciona para ti.
- Las reglas sobre regulación y horarios cambian: confirma con tu broker y con el calendario oficial del mercado.

## Fuentes consultadas (17-dic-2026)

- [FINRA, Regulatory Notice 26-10: nuevos estándares de margen intradía](https://www.finra.org/rules-guidance/notices/26-10)
- [Schwab, SEC aprueba eliminar el mínimo de 25.000 $ del day trader](https://www.schwab.com/learn/story/sec-approves-scrapping-25000-day-trader-minimum)
- [NYSE, horarios y festivos de negociación](https://www.nyse.com/markets/hours-calendars)
- [OANDA, mejor hora para operar en forex y volumen por sesión](https://www.oanda.com/us-en/skills-and-insights/education/market-timing-and-volatility/when-to-trade/best-time-to-trade-forex-volume-insights/)
- [Deriv, sesiones de forex y solapamientos](https://deriv.com/academy/trading-guides/forex-session-times-and-overlaps)
- [CFTC, resumen sobre perpetuos](https://www.cftc.gov/sites/default/files/2026/05/Perps%20-%20One%20Pager%20(Final)_0.pdf)
- [Kalshi, cómo funciona el funding](https://help.kalshi.com/en/articles/15357613-how-funding-works)

> Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.
