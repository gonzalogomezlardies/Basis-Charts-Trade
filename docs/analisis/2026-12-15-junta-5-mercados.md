# Análisis de cinco mercados con elementos de nivel 3 · Junta directiva (simulación)

**Fecha de redacción:** 15-dic-2026 · **Corte de datos:** cierre diario del **14-dic-2026** (última semana cerrada: 11-dic-2026; último mes cerrado: nov-2026) · **Marcos:** mensual, semanal, diario.
**Versión:** corregida tras la [auditoría del 15-dic-2026](../auditoria/2026-12-15-cierre.md). La versión anterior (commit `8e9a3ac`) contenía errores demostrados en R:R, niveles, swings y `vs ATH`; sus cifras **no deben reutilizarse**. Ver §7 (conclusiones retiradas).

**Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.** La junta es una **simulación de estilos** ([06](../06-junta-directiva.md)), no los individuos reales; Buffett falleció el 1-dic-2026 y su voz aquí es una simulación histórica.

---

## 0. Alcance real y datos

**Por qué no es un "nivel 3" completo.** El nivel 3 de [05](../05-niveles-analisis.md) exige capas que este informe **no** tiene. No las invento:

| Capa obligatoria de nivel 3 | Estado en este informe |
|---|---|
| Marcos 4H y 1H | **No verificado** (solo hay datos diarios congelados). |
| Tabla maestra de niveles con antigüedad, toques y confluencias | **Parcial**: niveles con fecha y origen; sin conteo de toques. |
| 4–6 Fibonacci, AVWAP desde eventos | **Parcial**: un Fib macro en log por mercado; sin AVWAP. |
| Volume Profile real | **No disponible**: solo hay OHLCV diario; los POC/VAH/VAL de la versión anterior se retiran ([03 §3.4](../03-quant-formulas-herramientas.md)). |
| Conteos alternativos Elliott / Wyckoff | **No hechos**; las menciones de Wyckoff de §4 son lectura cualitativa. |
| ADX/DMI, RSI y MACD mensuales | **Retirados** de la versión anterior: no estaban en el script reproducible. Se conserva RSI(14) semanal. |
| Gamma/posicionamiento de opciones | **No disponible**. |

**Datos (reproducibles):**
- Copia congelada: [`data/snapshots/2026-12-14/`](../../data/snapshots/2026-12-14/METADATA.json) — Yahoo Finance vía `yfinance` 1.8.0, `interval=1d`, `start=1900-01-01`, `end=2026-12-15` (exclusivo), descargado en UTC según `METADATA.json`. Cada ticker en dos series: **cotizado** (`auto_adjust=False`: niveles, stops, entradas) y **ajustado** (`auto_adjust=True`: rendimientos, correlaciones, volatilidad).
- Script: `python tools/analisis_2026_12_14.py` → [`datos/2026-12-14/`](datos/2026-12-14/) (`regimen_18_activos.csv`, `correlaciones_3a.csv`, `planes_rr.csv`, `resumen.json` con niveles, swings y la validación OHLCV de cada serie).
- Swings: fractales **causales** (`tools/openmarket.py:swings_confirmados`): un extremo semanal de orden 13 solo cuenta como confirmado cuando han cerrado 13 semanas posteriores; mensual de orden 6, seis meses. Lo que no cumple eso se llama **mínimo/máximo provisional**.
- Semanas = viernes (`W-FRI`), meses naturales; la barra en curso se excluye.
- **No reproducible (fuera de la copia):** derivados de BTC en Basis (§3.5), contexto macro (§1.2).

No sé tu capital, horizonte ni apalancamiento: los tamaños son ejemplos con fórmula.

---

## 1. Datos y supuestos

### 1.1 Régimen (serie cotizada para niveles; ajustada para rendimientos)

`vs máx. cierre` compara el último cierre con el máximo **de cierre**; `vs máx. intradía` con el máximo **intradía (High)**. Las dos bases dan cifras distintas; la versión anterior las mezclaba.

| Activo | Último (14-dic) | Máx. cierre | vs máx. cierre | Máx. intradía | vs máx. intradía | vs SMA200 (cotizado) | 63 sesiones (ajust.) | 252 sesiones (ajust.) |
|---|---|---|---|---|---|---|---|---|
| S&P 500 (SPY) | 697,43 | 779,09 | −10,48 % | 781,62 | −10,77 % | −5,16 % | −7,69 % | +2,29 % |
| Nasdaq 100 (QQQ) | 631,80 | — | −16,83 % | — | −17,18 % | −7,93 % | −10,23 % | +1,47 % |
| Oro (GLD) | 335,36 | 495,90 | −32,37 % | 509,70 | −34,20 % | −15,36 % | −14,92 % | −14,72 % |
| Bonos 20a+ (TLT) | 82,34 | 171,57 | −52,01 % | 179,70 | −54,18 % | **−1,40 %** | +3,27 % | −2,20 % |
| Dólar (DXY, índice) | 105,92 | 164,72 (1985) | −35,70 % | 164,72 | −35,70 % | +5,33 % | +6,29 % | +7,70 % |
| Bitcoin (BTC-USD) | 45.696,64 | 124.752,53 | −63,37 % | 126.198,07 | −63,79 % | −34,31 % | −44,11 % | −33,64 % |
| Petróleo WTI (CL=F, continuo) | 77,52 | — | −46,64 % | — | −47,36 % | −13,49 % | −26,75 % | +34,58 % |
| Cobre (HG=F, continuo) | 5,24 | — | −23,05 % | — | −23,35 % | −15,51 % | −17,80 % | −3,54 % |
| Plata (SLV) | 37,75 | — | −64,25 % | — | −65,63 % | −35,39 % | −34,38 % | −34,48 % |

Los 18 activos, con fecha del máximo y volatilidad anual (√252 en bolsa EEUU, √365 en cripto), están en `regimen_18_activos.csv`. En "252 sesiones" de BTC se usan 252 **barras diarias** (unos 8,3 meses naturales, porque cotiza 7 días); la volatilidad de BTC sí se anualiza con 365.

**Lectura:** 17 de 18 están bajo su SMA200 diaria cotizada; la excepción es el dólar. **Corrección:** la versión anterior decía que TLT estaba "por encima/pegado a la 200d" (+0,5 %): eso era la serie ajustada; en cotización TLT está un **1,4 % por debajo** (SMA200 = 83,51).

### 1.2 Contexto macro (observación ≠ consenso ≠ causa)

| Observación | Fuente | Consenso previo | Interpretación (hipótesis, no demostrada) |
|---|---|---|---|
| La Fed subió el rango objetivo 25 pb hasta 4,00–4,25 % el 9-dic-2026 (votación 12-0). | [Comunicado de la Reserva Federal](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) (verificado) | No consta fuente trazable de consenso | Endurecimiento monetario, compatible con dólar fuerte. |
| IPC general de noviembre: −0,1 % mensual, según cita de la auditoría. | [BLS](https://www.bls.gov/news.release/cpi.htm) — **pendiente por evidencia**: la página devolvió 403 a mi descarga | No consta | La versión anterior decía "IPC más alto de lo esperado": **retirado** (sin consenso trazable y posiblemente contradictorio). |
| SPY bajó de 724,75 a 703,50 al cierre del 10-dic (−2,93 %), cotizado. | Copia congelada | — | Que la caída sea **por** la Fed, la IA o la financiación es hipótesis de prensa, no probada. |
| TLT +3,27 % en 63 sesiones (ajustado) con la Fed subiendo. | Copia congelada | — | "El mercado compra refugio" es **una posibilidad**, no un hecho: no hay estudio de flujos. |

Prensa consultada (sin verificar, solo contexto): ver pie del documento.

### 1.3 Calendario (eventos con fuente)

| Evento | Fecha | Fuente |
|---|---|---|
| Empleo EEUU (nóminas) | 8-ene-2027 | [BLS, calendario ene-2027](https://www.bls.gov/schedule/2027/01_sched_list.htm) |
| IPC EEUU | 13-ene-2027 | ídem |
| FOMC | 26–27-ene-2027 | [Reserva Federal](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261112a.htm) |

**Retirado:** "vencimiento trimestral de opciones 25-dic". No identificaba producto ni mercado; el 25-dic es festivo en las bolsas de EEUU, y un vencimiento de opciones cripto no se traslada a SPY/TLT/DXY. Ningún plan de este informe depende de vencimientos de opciones.

---

## 2. Cómo se eligieron los 5 mercados

**Universo:** 18 tickers (lista exacta en `METADATA.json`). **La selección es discrecional.** La versión anterior publicaba pesos (25/20/25/20/10 %) pero nunca calculó notas por candidato: los pesos se retiran porque daban apariencia de ranking calculado.

**Criterios cualitativos usados:** régimen de largo plazo, liquidez, diversificación frente al resto, claridad de niveles y relevancia macro.

**Correlaciones** (Pearson de rendimientos diarios simples de la serie **ajustada**, 3 años hasta el 14-dic-2026, alineadas a los días de bolsa de EEUU de SPY; BTC/ETH/divisas toman el último cierre disponible ese día; matriz 18×18 completa en `correlaciones_3a.csv`):

| | SPY | DXY | TLT | GLD | BTC |
|---|---|---|---|---|---|
| SPY | 1 | −0,03 | 0,09 | 0,23 | 0,40 |
| DXY | −0,03 | 1 | −0,30 | −0,39 | −0,07 |
| TLT | 0,09 | −0,30 | 1 | 0,12 | −0,04 |
| GLD | 0,23 | −0,39 | 0,12 | 1 | 0,18 |
| BTC | 0,40 | −0,07 | −0,04 | 0,18 | 1 |

Correlación media fuera de la diagonal: **0,02**. Descartes por duplicidad: QQQ (0,95 con SPY), ETH (0,83 con BTC), SLV (0,80 con GLD), XLE (0,57 con CL=F). Petróleo: contrato continuo con saltos de *rollover*; queda como reserva.

**Seleccionados:** SPY · DXY (como **señal**; vehículo operable: UUP) · TLT · GLD · BTC-USD.

---

## 3. Análisis por mercado

> Zonas, no líneas. Cifras en **precio cotizado** salvo indicación. Medias diarias: SMA50/100/200 y EMA21 del cierre cotizado al 14-dic. Escenarios **sin porcentajes**: no hay datos para calibrarlos. Cada terna se resuelve por el **primer** evento que ocurra con **cierre semanal** (viernes) hasta el **29-ene-2027**; si ninguno ocurre, gana C. Así son mutuamente excluyentes.

### 3.1 S&P 500 (SPY)

| | |
|---|---|
| **Estructura (swings confirmados)** | Mínimos semanales confirmados (orden 13): 481,80 (sem. 11-abr-2025, conf. 11-jul-2025) → **629,28** (sem. 3-abr-2026; conf. 3-jul-2026). Máximo intradía histórico **781,62 (6-oct-2026)**, aún **provisional** como swing semanal. Mínimo de la semana del 20-nov-2026, **686,75**: **provisional** (no puede confirmarse hasta 13 semanas después). La versión anterior lo llamaba "suelo"; era un error. |
| **Medias (cotizado)** | EMA21 725,25 · SMA200 735,39 · SMA40 semanal 735,21 · SMA50 747,48 · SMA100 755,59. Precio bajo todas. RSI(14) semanal 41,4. |
| **Soportes** | 686,75 (provisional) · 683,6 (Fib log 0,618) · **629,28** (confirmado; su pérdida en cierre semanal cambiaría la estructura de mínimos crecientes) · 510,27 / 481,80 (confirmados 2024–25). |
| **Resistencias** | 719,5 (Fib log 0,382) · 725 (EMA21) · **735 (SMA200 diaria ≈ SMA40 semanal)** · 742,6 (Fib log 0,236) · 747–756 (SMA50/100) · 781,62. |
| **Fibonacci** | Escala **log**, del mínimo confirmado 629,28 (mar-2026, mensual orden 6) al máximo 781,62: 0,236 = 742,6 · 0,382 = 719,5 · 0,5 = 701,3 · 0,618 = 683,6 · 0,786 = 659,2. La versión anterior mezclaba un "macro log" calculado con fórmula lineal: retirado. |
| **Volatilidad** | ATR(14) diario 13,06 (1,9 %) · semanal 24,01. |
| **Planes (regla §5)** | **Largo** 735,39–745, stop 685, objetivo 781,62: R = 0,61 (peor entrada) a 0,92 → **sin setup**. **Corto** tras cierre semanal < 686,75, entrada 675–686,75, stop 712, objetivo 629,28: R = 1,24 (peor, 675) a 2,28 (686,75) → **sin setup** con la regla de la peor entrada; solo superaría 2 R con ejecución ≥ ~684,4, algo que no se puede garantizar tras un cierre. |
| **Escenarios (hasta 29-ene-2027)** | A: cierre semanal > 735 · B: cierre semanal < 686,75 · C: ninguno de los dos. |
| **Invalidación** | Del sesgo bajista: cierre semanal > 735. De la estructura alcista de largo plazo: cierre semanal < 629,28. |

### 3.2 Dólar (DXY como señal; UUP como vehículo)

**DXY es un índice:** no se negocia directamente; UUP (ETF), futuros DX y EURUSD tienen precio, unidad y riesgo distintos. El euro pesa ~57,6 % del índice ([ICE](https://www.ice.com/publicdocs/futures_us/ICE_Dollar_Index_FAQ.pdf)), pero un corto de EURUSD no replica los otros cinco componentes. **Ninguna orden copia un nivel del índice** a otro vehículo: el plan se calcula sobre la cotización de UUP.

| | |
|---|---|
| **DXY (señal)** | Cierre 105,92 (14-dic). Máximos semanales confirmados 106,52 (abr-2024), 110,18 (ene-2025). Mínimos confirmados 100,16 (sep-2024), 96,22 (sep-2025), 95,55 (ene-2026), 98,56 (ago-2026). Máximo provisional 105,76 (sem. 11-dic). SMA50 103,06 · SMA200 100,56 · RSI semanal 75,9. |
| **UUP (vehículo)** | Cierre 30,30. Máximo intradía histórico 30,76 (27-sep-2022); máximo confirmado 30,69 (dic-2024). EMA21 29,83 · SMA50 29,37 · SMA200 28,32. Mínimo provisional 28,14 (sem. 18-sep-2026). RSI semanal 79,8. |
| **Plan UUP** | Largo en retroceso 29,37–29,83, stop 28,10 (bajo el mínimo provisional), objetivo 30,76: R = 0,54 (peor) a 1,09 → **sin setup**. El precio está a 1,5 % del máximo histórico: no hay recorrido para 2 R con un stop estructural. |
| **Escenarios (hasta 29-ene-2027)** | Sobre DXY: A: cierre semanal > 106,52 · B: cierre semanal < 103,06 · C: ninguno. |
| **Invalidación del sesgo alcista** | DXY: cierre semanal < 100,56 (SMA200). |
| **Retirado** | El ejemplo "14 unidades de un derivado que mueva 1 € por punto": no identificaba contrato. |

### 3.3 Bonos largos (TLT)

| | |
|---|---|
| **Estructura** | Cierre 82,34, **bajo** la SMA200 cotizada (83,51) y la SMA40 semanal (83,36). Máximos semanales confirmados 90,86 (feb-2026) y 87,79 (jun-2026); mínimo provisional 76,43 (sem. 9-oct-2026, sin confirmar). Último mínimo confirmado: 83,30 (may-2025), ya perforado. ATR diario 0,78 · semanal 1,92. RSI semanal 48,8. |
| **Corrección de la versión anterior** | El "rango 75,81–87,41" y el VAL 80,18 procedían de la serie **ajustada** y de un perfil de volumen no válido. Retirados. |
| **Soportes / resistencias** | Soporte: 80,4–81,0 (SMA50 80,43 · EMA21 80,99) · 76,43 (provisional). Resistencia: 83,4–83,5 (SMA40 sem./SMA200) · 87,79 · 90,86. |
| **Plan** | Largo 80,43–80,99, stop 76,00, objetivos 87,79 / 90,86 (mitad en cada uno): R ponderado 1,67 (peor) a 2,01 → **sin setup**; además, por debajo de la SMA200 → veto de régimen (Jones). |
| **Escenarios (hasta 29-ene-2027)** | A: cierre semanal > 83,51 · B: cierre semanal < 80,43 · C: ninguno. |
| **Invalidación** | Del sesgo de rango: cierre semanal < 76,43. |
| **Faltan** | Rendimiento a vencimiento, duración y valoración: sin ellos no hay juicio de valor (ver Buffett, §4). |

### 3.4 Oro (GLD)

| | |
|---|---|
| **Estructura** | Máximo intradía **509,70 (29-ene-2026)**, confirmado. Máximo confirmado posterior 429,42 (ago-2026). Mínimo confirmado 363,32 (jun-2026), **perforado**. Mínimo provisional **313,96** (sem. 27-nov-2026). Cierre 335,36 bajo EMA21 343,92 · SMA50 359,04 · SMA100 377,67 · SMA200 396,20. RSI semanal 38,6. |
| **Fibonacci** | Escala **log**, del mínimo mensual confirmado 168,30 (oct-2023) a 509,70: 0,236 = 392,4 · 0,382 = 333,8 · 0,5 = 292,9 · 0,618 = 257,0. El precio está sobre el 0,382. |
| **Soportes / resistencias** | Soporte: 333,8 (Fib 0,382) · 313,96 (provisional) · 292,9 (Fib 0,5). Resistencia: 343,9 · 359,0 · 392–396 · 429,42. |
| **Plan (contra tendencia)** | *Spring*: barrido bajo 313,96 y cierre semanal de vuelta encima; entrada 313,96–318, stop 294,23 (313,96 − 1 ATR semanal), objetivos 359,04 / 396,20 / 429,42 (un tercio cada uno): R ponderado 3,23 (peor) a 4,10; riesgo por unidad 7,5 %. **Pasa la regla de R:R, pero queda vetado** por régimen: precio bajo la SMA200 (veto de Jones). Solo alerta. |
| **Escenarios (hasta 29-ene-2027)** | A: cierre semanal > 359,04 · B: cierre semanal < 313,96 · C: ninguno. |
| **Invalidación** | Del escenario de suelo: cierre semanal < 292,9. |

### 3.5 Bitcoin (BTC-USD de Yahoo para niveles; Binance BTCUSDT perpetuo para derivados)

BTC cotiza 24/7: no hay "gap de fin de semana" como en una bolsa con cierre. El riesgo de fin de semana aquí es **movimiento brusco con liquidez baja, slippage y riesgo operativo/exchange**. Las barras semanales de Yahoo cierran en domingo UTC aunque aquí se agrupan por viernes (`W-FRI`) para alinearlas con el resto; un análisis solo-cripto puede usar semana natural.

| | |
|---|---|
| **Estructura** | Máximo intradía **126.198,07 (6-oct-2025)**, confirmado. Mínimos semanales confirmados posteriores 60.074 (feb-2026) y 57.748 (jul-2026), **ambos perforados**. Mínimo provisional **40.863,93** (sem. 11-dic-2026). Cierre 45.696,64 bajo EMA21 52.231 · SMA50 63.643 · SMA200 69.563 · SMA100 72.724. RSI semanal 27,5. |
| **Fibonacci** | Escala **log**, del mínimo mensual confirmado 15.599 (nov-2022) a 126.198: 0,382 = 56.782 · 0,5 = 44.369 · 0,618 = 34.669. El precio está entre 0,382 y 0,5. |
| **Soportes / resistencias** | Soporte: 44.369 (Fib 0,5) · 40.864 (provisional) · 34.669 (Fib 0,618). Resistencia: 52.231 (EMA21) · 56.782 · 63.643 · 69.563 · 73.750 (máx. confirmado mar-2024). |
| **Volatilidad** | ATR diario 3.229 (7,1 %) · semanal 7.799. Volatilidad anual (365) 48,9 %. |
| **Plan A** | Entrada 44.000–46.000 con vela de rechazo, stop 39.500, objetivos 52.231 / 63.643 / 73.750 (un tercio cada uno): T1 = 0,96 R (peor) a 1,83 R; R ponderado 2,65 (peor) a 4,27. Riesgo por unidad 14,1 %. **Pasa la regla de R:R, pero queda vetado** por régimen (precio 34 % bajo la SMA200). Solo alerta. |
| **Plan B** | Tras cierre semanal > EMA21 (52.231), entrada 52.231–54.000, stop 44.432 (EMA21 − 1 ATR semanal), objetivos 63.643 / 73.750: R ponderado 1,54 (peor) a 2,11 → **sin setup**. |
| **Corrección** | La versión anterior aplicaba el stop 39.500 y T1 51.600 también a la entrada ">52k": con entrada 52.000, T1 da **−0,03 R**. Ahora cada gatillo tiene su propio plan. |
| **Derivados (no reproducible)** | Basis, Binance BTCUSDT perpetuo, 15-dic-2026 13:36 UTC: funding +0,002782 %/8h · interés abierto 4.864 M$ · ratio largos/cortos 2,58 · base −0,023 %. Instantánea sin copia en el repositorio; no se usa en los cálculos. |
| **Escenarios (hasta 29-ene-2027)** | A: cierre semanal > 52.231 · B: cierre semanal < 40.864 · C: ninguno. |
| **Invalidación** | Del escenario de suelo: cierre semanal < 40.864. |
| **Retirado** | Análogo de ciclo (n=2) y POC/VAL/VAH de 5 años: sin base reproducible. |
| **Enlace** | [Gráfico en Basis](https://www.basischarts.com/terminal?symbol=BTCUSDT&exchange=binance&market=futures&tf=1d&src=mcp&via=market_candles) |

---

## 4. La Junta opina (simulación de estilos; paráfrasis, sin citas reales)

Protocolo de [06](../06-junta-directiva.md): el abogado del diablo habla **antes** del voto y del veto.

**Abogado del diablo (Soros, sin voto):** la junta coincide en "no hacer nada", y eso es cómodo. Con el precio lejos de las medias, la mejor relación R:R está justo donde nadie quiere comprar: oro y Bitcoin. ¿Qué haría falta para que estéis equivocados? Que el empleo de enero se rompa y la Fed gire.
**Respuesta registrada (Jones):** el R:R no es probabilidad. Con el precio bajo la SMA200, la regla de régimen prevalece; esos planes quedan como alertas, no como posiciones.

| Miembro | Veredicto |
|---|---|
| **Jones** (presidente de riesgo) | 17 de 18 activos bajo la SMA200 cotizada. **Veto** a largos en oro y Bitcoin aunque su R ponderado pase. TLT también está bajo la 200d. Riesgo bruto abierto máximo 2 % mientras dure este régimen. |
| **Druckenmiller** | La única tendencia limpia es el dólar, pero en UUP no hay recorrido para 2 R con stop estructural. Concentrar en una idea mediocre no es concentrar en la mejor. Esperar. |
| **Buffett** (simulación histórica) | SPY solo como termómetro. Oro y Bitcoin no generan flujo de caja que valorar. Bonos largos: **sin veredicto**, faltan rendimiento, duración y valoración. |
| **O'Neil** | Mercado en corrección: efectivo. Revisar largos solo con cierre semanal sobre 735 con volumen. |
| **Minervini** | Ningún activo cumple la plantilla de tendencia. Sin setups. |
| **Wyckoff** | Oro y Bitcoin: candidatos a buscar una *spring* o un test del mínimo, pero 313,96 y 40.864 siguen siendo **provisionales**. Falta el test. |
| **Livermore** | No luchar contra la cinta: todo baja salvo el dólar. Prueba pequeña solo si el mercado confirma. |
| **Raschke** | Rebote táctico en SPY o TLT solo con su propio plan y R calculado a la peor entrada; hoy ninguno pasa. No operar Bitcoin con un ATR del 7 % diario y tamaño normal. |
| **Gann** (consultivo, sin voto) | Lectura de tiempo y precio como heurística sin poder predictivo demostrado; no aporta nivel operativo. |

### Mapa de acuerdos y desacuerdos

| Tema | A favor | En contra o sin veredicto |
|---|---|---|
| Largos en acciones ahora | — | Jones, O'Neil, Minervini, Druckenmiller |
| Dólar largo (UUP) | Livermore (tendencia) | Druckenmiller y Jones (sin recorrido: 1,09 R como máximo) |
| Oro *spring* | Wyckoff (candidato) | Jones (veto de régimen) |
| Bitcoin plan A | Wyckoff, Soros (contrarian) | Jones (veto), Raschke (volatilidad) |
| TLT | — | Jones (bajo la 200d; R 1,67) · Buffett: **sin veredicto** |

---

## 5. Síntesis: qué haría la junta

**Regla de R:R del proyecto** ([04 §0](../04-escenarios.md)): se calcula el **R ponderado** del plan de salida declarado (fracciones iguales entre objetivos, salvo que se declaren otras) con la **peor entrada** del rango. Debe ser **≥ 2**, y el T1 tiene que quedar por encima (largo) o por debajo (corto) de toda entrada posible. Además, el **veto de régimen** de Jones prevalece.

| Plan | Vehículo | Entrada | Stop | Objetivos | R ponderado (peor → mejor) | Resultado |
|---|---|---|---|---|---|---|
| SPY-L | SPY | 735,39–745 | 685 | 781,62 | 0,61 → 0,92 | **Sin setup** |
| SPY-C | SPY (corto tras cierre sem. < 686,75) | 675–686,75 | 712 | 629,28 | 1,24 → 2,28 | **Sin setup** (peor entrada < 2 R) |
| UUP-L | UUP | 29,37–29,83 | 28,10 | 30,76 | 0,54 → 1,09 | **Sin setup** |
| TLT-L | TLT | 80,43–80,99 | 76,00 | 87,79 · 90,86 | 1,67 → 2,01 | **Sin setup** + veto de régimen |
| GLD-L | GLD (*spring*) | 313,96–318 | 294,23 | 359,04 · 396,20 · 429,42 | 3,23 → 4,10 | Pasa el R:R · **vetado** (bajo la SMA200) → alerta |
| BTC-A | BTC | 44.000–46.000 | 39.500 | 52.231 · 63.643 · 73.750 | 2,65 → 4,27 | Pasa el R:R · **vetado** (bajo la SMA200) → alerta |
| BTC-B | BTC (tras cierre sem. > 52.231) | 52.231–54.000 | 44.432 | 63.643 · 73.750 | 1,54 → 2,11 | **Sin setup** |

R por objetivo, riesgo por unidad y comprobación de T1 en `planes_rr.csv`.

**Decisión de la junta:** **ninguna posición**. Dos alertas (GLD *spring* y BTC A) que solo pasarían a plan si el régimen cambia (cierre sobre la SMA200) o si aceptas explícitamente operar contra el veto, con el tamaño mínimo.

**Reglas de riesgo del conjunto:**
- **Riesgo bruto abierto** = suma del riesgo nominal hasta el stop de todas las posiciones, **sin descontar correlaciones**. Dos posiciones del 1 % cuentan como 2 %. La correlación y las coberturas se informan aparte. En este régimen el máximo es **2 %**; prevalece sobre el límite general de [04](../04-escenarios.md) (5–6 %) porque **el límite más estricto siempre manda**.
- **Tamaño** (`tools/openmarket.py:tamano_posicion`): unidades = mínimo entre (capital × riesgo %) / (riesgo por unidad + costes) y (capital × exposición máxima) / (precio × multiplicador). Ejemplo GLD con 10.000 € y 0,25 %: 25 € / 23,77 por unidad → **1 participación** (318 € de exposición). Ejemplo BTC A: 25 € / 6.500 por BTC → 0 unidades enteras; con fracciones serían 0,0038 BTC. La función avisa cuando el tamaño viable es cero.
- **Riesgo planificado ≠ pérdida máxima:** un stop no garantiza el precio de ejecución ([SEC](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15)). Ver el procedimiento de *gap* en [04](../04-escenarios.md).
- **Eventos:** nóminas 8-ene, IPC 13-ene y FOMC 26–27-ene-2027: reducir el tamaño a la mitad antes de cada uno.

**Qué cambiaría la decisión:** SPY con cierre semanal > 735 (revisar largos con nuevo plan) · GLD o BTC con cierre semanal sobre su SMA200 (se levanta el veto; recalcular) · DXY con cierre semanal < 100,56 (fin del sesgo dólar) · BTC con cierre semanal < 40.864 o GLD < 313,96 (se cancela la alerta).

---

## 6. Riesgos y limitaciones

1. **Datos:** `yfinance` es no oficial. Copia congelada y validada (sin filas eliminadas; ver `resumen.json`), pero **sin segunda fuente** para los niveles: verifica en tu plataforma antes de operar. CL=F y HG=F son contratos continuos con saltos de *rollover*.
2. **Régimen:** con la Fed subiendo y el dólar fuerte, las correlaciones pueden cambiar; la matriz de 3 años no garantiza la del próximo trimestre.
3. **Escenarios sin probabilidades:** no hay muestra para calibrarlas.
4. **Ejecución:** *gaps* en SPY/TLT/GLD/UUP (mercados con cierre); en BTC 24/7, movimientos bruscos de fin de semana, slippage y riesgo de exchange.
5. **Capas no verificadas:** ver §0.
6. **Sesgo de la junta:** es una simulación; que coincida con tu intuición no la valida.

> **Pregunta incómoda final (Livermore, simulado):** si todos los planes que pasan el R:R están vetados por régimen, ¿quieres operar porque ves un nivel o porque te incomoda estar en efectivo?

---

## 7. Conclusiones retiradas de la versión anterior (changelog)

| Retirado | Motivo |
|---|---|
| Prioridad 1 "largo dólar" (DXY 104,6/100,4/112,64; "1,4 → 2,4 R") | R real 1,91 a la entrada citada; niveles del índice copiados a vehículos; en UUP no hay setup. |
| Prioridad 2 "largo TLT" (80,0–80,5/77,3/85,7/87,4) | Niveles de la serie ajustada; en cotización está bajo la 200d y el R ponderado da 1,67. |
| BTC "1,2 → 5,2 R" con entrada > 52k | Mezclaba gatillos; T1 negativo. |
| `vs ATH` (−10,5 %, −32,4 %, −63,3 %, −41,1 %) | Mezcla de bases; recalculado con las dos bases. |
| Suelos de nov-2026 como "confirmados" | Imposible con fractales semanales de orden 13 o mensuales de orden 6. |
| POC/VAH/VAL de SPY, TLT, GLD y BTC | No eran volumen negociado a ese precio. |
| Probabilidades 40/40/20, etc. | Sin horizonte ni exclusión mutua, y sin calibrar. |
| Pesos de selección 25/20/25/20/10 | Nunca se calcularon notas. |
| ADX/DI, RSI y MACD mensuales, análogo de ciclo BTC | No reproducibles con el script. |
| "IPC más alto de lo esperado", "el mercado compra refugio", "vencimiento 25-dic" | Sin consenso trazable, causalidad no probada, producto no identificado. |
| Buffett "a favor de TLT por cupón" | Contradecía su propia intervención. |

---

**Prensa de contexto (no verificada, no usada en cálculos):** [Saxo – Market Quick Take 11-dic-2026](https://www.home.saxo/content/articles/macro/market-quick-take---nosedive-in-global-risk-sentiment-continues---11-december-2026-11122026) · [investingLive – rout en bolsa](https://investinglive.com/news/investinglive-americas-market-news-wrap-a-rout-in-stock-markets/) · [Yahoo Finance – sentimiento cripto](https://finance.yahoo.com/news/crypto-sentiment-hits-extreme-fear-044559245.html)

*Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.*
