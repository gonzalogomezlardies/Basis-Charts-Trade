# 04 · Cómo actuar ante diferentes escenarios

> Guía de decisión, no consejo financiero personalizado. Cada escenario da: **cómo identificarlo → qué hacer → qué evitar → qué marcar en el gráfico**. Las cifras (%, ATR, múltiplos) son puntos de partida a calibrar con el activo y tu propio historial.

## 0. Reglas que se aplican siempre

1. **Riesgo por operación fijo y pequeño** (0,25–1 % del capital). **Riesgo bruto abierto** (suma nominal del riesgo hasta el stop de **todas** las posiciones, sin descontar correlaciones) ≤ 5–6 % como límite general. **Precedencia:** si un análisis o régimen fija un límite más estricto (p. ej. 2 % en un shock de tipos), **manda el más estricto**. La correlación, la concentración y las coberturas demostrables se informan aparte; nunca reducen el cómputo.
   - Tamaño = mínimo entre el que permite el riesgo al stop (incluidos costes) y el que permite la exposición máxima (≤ 100 % del capital sin margen); en derivados, con multiplicador y moneda del contrato ([03 §2.7](03-quant-formulas-herramientas.md#27-r-stops-tamaño-y-riesgo-abierto)). Si sale 0, no hay operación.
2. **Stop antes de entrar**, en un nivel que invalide la tesis (estructura), no en una cifra cómoda. En un **largo** va por debajo de la entrada; en un **corto**, por encima. El stop limita el riesgo **planificado**, no la pérdida máxima: un *gap* o falta de liquidez puede ejecutarlo peor.
3. **R:R ≥ 2** con esta definición única (vale para todo el proyecto, la junta y los análisis): se calcula el **R ponderado del plan de salida declarado** (fracciones iguales entre los objetivos, salvo que se declaren otras) usando la **peor entrada** del rango; además, el T1 debe estar por encima de toda entrada posible (largo) o por debajo (corto). Si el plan de entrada es un rango, se publican R mínimo y máximo. Si no llega a 2, **sin setup**. El R ponderado no es esperanza: no incluye la probabilidad de alcanzar cada objetivo.
4. **Con el marco mayor**; contra él, tamaño reducido y objetivo corto.
5. **Nunca promediar a la baja** una operación técnica perdedora. Sí se puede *añadir a ganadoras* con stop subido.
6. **Un plan escrito por operación:** tesis, entrada, stop, objetivos, qué la invalida, tamaño.
7. **Límites de pérdida:** diario (2–3 R), semanal (5–6 R), mensual (8–10 R). Si se alcanza, se para.
8. **Registro** de todas las operaciones y revisión semanal.
9. **Si no entiendes algo, no lo operes.** Si pierdes el sueño, el tamaño es excesivo.

## 1. Escenarios de mercado

| # | Escenario | Cómo reconocerlo | Qué hacer | Qué evitar | Marcar |
|---|---|---|---|---|---|
| 1 | **Tendencia alcista sana** | HH/HL, precio > 50/200, ADX > 25, volumen en alzas | Comprar pullbacks a 21 EMA/50, Fib 0,382–0,618, AVWAP; stop bajo el HL; salir parcial en extensiones | Perseguir velas extendidas (> 3–4 ATR de la 50) | HL, MAs, AVWAP, Fib, canal |
| 2 | **Tendencia bajista** | LH/LL, precio < 50/200 | Cortos o fuera de mercado; vender rebotes a resistencia/EMA 21; en largo plazo, caja | "Comprar porque está barato" sin giro estructural | LH, resistencias, MAs, Fib de rebote |
| 3 | **Rango lateral** | Techo y suelo repetidos, ADX < 20 | Comprar suelo/vender techo con stops estrechos; o esperar a la ruptura | Operar el centro del rango | Rectángulo; POC/VAH/VAL solo si hay Volume Profile real |
| 4 | **Ruptura (breakout)** | Cierre más allá del nivel, volumen ≥ 1,5× | Entrar en la ruptura o en el retest; stop bajo el nivel | Entrar con mecha sin cierre; sin volumen | Pivote, nivel, volumen |
| 5 | **Falsa ruptura** | Vuelve al interior en 1–3 velas | Salir ya; considerar la operación contraria hacia el otro extremo del rango | Aguantar "porque volverá" | Marca *FB*, siguiente nivel |
| 6 | **Retest tras ruptura** | Precio vuelve al nivel roto | Entrada de menor riesgo si el nivel aguanta (flip) | Entrar sin vela de confirmación | Zona flip |
| 7 | **Compresión de volatilidad (squeeze/VCP)** | Bollinger dentro de Keltner, NR7, volumen seco | Preparar orden de ruptura en ambos lados, tamaño reducido por posible falsa ruptura | Anticipar la dirección | Triángulo, pivote |
| 8 | **Expansión/clímax alcista** | Subida vertical, volumen récord, mecha larga | Tomar beneficios parciales, subir stops | Comprar por FOMO | Vela clímax, extensión Fib 1,618/2,618 |
| 9 | **Capitulación bajista** | Caída vertical, volumen extremo, cola larga | Esperar confirmación (suelo, test); posiciones pequeñas escalonadas | Comprar el primer día "a ciegas" | Cola, SC Wyckoff, VWAP anclado |
| 10 | **Rebote en V** | Recupera > 50 % de la caída | Entrar tras recuperar MA/AVWAP con stop corto | Perseguir a mitad | Fib 0,5–0,618 de la caída |
| 11 | **Gap alcista de ruptura** | Gap desde base con volumen | Comprar el primer pullback, stop bajo el gap | Vender por "relleno del gap" automático | Rectángulo gap |
| 12 | **Gap de agotamiento** | Gap al final de una subida larga | Reducir o cerrar | Aumentar | Gap + clímax |
| 13 | **Resultados (earnings)** | Fecha publicada | O fuera antes, o tamaño reducido y definido (el gap puede saltarse el stop) | Mantener posición grande "por si acaso" | Vertical de earnings |
| 14 | **Evento macro (FOMC, CPI, NFP)** | Calendario | Reducir tamaño o esperar a la reacción de los primeros 15–30 min | Operar el minuto del dato | Verticales + niveles previos |
| 15 | **Cisne negro / pánico** | VIX >35–40, gaps, correlaciones → 1 | Reducir exposición; las órdenes pueden ejecutarse con deslizamiento; usar caja; compras graduales solo con plan previo | Apalancarse en el hundimiento | Mínimos históricos, Fib macro |
| 16 | **Mercado de baja volatilidad** | VIX < 14, ATR bajo | Stops más ajustados con el mismo riesgo; vigilar ruptura de calma | Aumentar apalancamiento "porque no se mueve" | Bandas, ATR |
| 17 | **Mercado de alta volatilidad** | ATR alto, rangos amplios | Reducir tamaño (mismo riesgo en €, stop más ancho) | Mismos tamaños que en calma | ATR, rangos |
| 18 | **Divergencia en techo** | Precio HH, RSI/MACD LH | Reducir, subir stop, esperar ruptura de estructura | Vender en corto *solo* por la divergencia | Líneas de divergencia |
| 19 | **Pérdida de MA 200 con volumen** | Cierre bajo la 200 | Revisar tesis; reducir | Ignorarlo | MA 200 |
| 20 | **Cambio de régimen macro** | Giro de tipos, liquidez, DXY | Rebalancear exposición, reducir beta | Seguir con la estrategia del régimen anterior | Panel macro |
| 21 | **Mercado ilíquido / sin spread** | Spreads amplios, poco volumen | Órdenes límite, tamaño pequeño, o no operar | Órdenes a mercado | Volumen |
| 22 | **Corrección del 10–20 %** | Pierde 50/200, amplitud cae | Reducir; dejar cash para oportunidades | Comprar cada bajada | Fib del swing, 200 |
| 23 | **Mercado bajista prolongado** | Pierde 200 semanal, -20 % | Cash, cortos, defensivos, oro; compras escalonadas a largo plazo con horizonte ≥ 5–10 años | Intentar acertar el suelo exacto | Fib macro, suelos antiguos |
| 24 | **Nueva tendencia desde suelo largo** | Rango largo roto, 200 en alza | Compras escalonadas en retests; stop bajo el suelo | Esperar el precio "perfecto" | Wyckoff, suelos antiguos |

## 2. Escenarios sobre tu posición

| Situación | Acción |
|---|---|
| **Ganas 1R** | Mover el stop a *break-even* (si la estructura lo permite). |
| **Ganas 2R** | Tomar 1/3–1/2; stop bajo el último swing. |
| **Alcanza objetivo Fib 1,272/1,618** | Parciales; resto con *trailing* (21 EMA, Chandelier 3 ATR). |
| **Tocas el stop** | Salir; revisar sin recriminación. Reentrada solo con nuevo setup completo. |
| **Rompe el nivel de invalidación pero "crees" en la tesis** | Sales igualmente; si la tesis sigue, vuelves a entrar con nueva señal. |
| **Gap en contra pasa tu stop** | **Procedimiento de contingencia:** (1) Al abrir, comprueba si el stop se ejecutó, total o parcialmente, y a qué precio. (2) Si sigue abierta exposición, envía una orden para cerrarla. Una orden **límite** puede **no ejecutarse**; si usas límite, fija de antemano un tiempo máximo (p. ej. 5–15 min) y, si no se llena o se llena parcialmente, cancélala y cierra el resto **a mercado** asumiendo el deslizamiento. (3) Si el valor está suspendido o sin liquidez, la posición sigue abierta: anótalo, reduce el resto de la cartera si el riesgo bruto supera el límite y repite el paso 2 en cuanto haya negociación. (4) La posición **no está cerrada** hasta ver la ejecución confirmada. (5) Registra la pérdida real frente a la planificada y ajusta el tamaño futuro por riesgo de gap. Ningún stop garantiza la pérdida limitada ([SEC](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15)). |
| **Posición ganadora grande en cartera** | Revisa concentración; recorta si pasa del límite (p. ej. 20–25 %). |
| **Dos operaciones correlacionadas** | Suma el riesgo de las dos al riesgo bruto (1 % + 1 % = 2 %). Informa aparte de la correlación: no reduce el cómputo, y las coberturas "inversas" pueden fallar a la vez en un cambio de régimen. |

## 3. Escenarios psicológicos y operativos

| Situación | Qué hacer |
|---|---|
| **Racha de 3–5 pérdidas** | Reducir tamaño a la mitad, revisar si es mercado o ejecución; parar si alcanzas el límite. |
| **Racha de ganancias** | Mantener tamaño (el exceso de confianza fue la caída de Livermore y de muchos). |
| **FOMO** | Si no estaba en el plan, no entras. Anota el activo y espera un pullback. |
| **Venganza (revenge trading)** | Cierra la plataforma. Pausa mínima de 24 h tras superar límite. |
| **Aburrimiento** | Operar poco es normal. Menos operaciones, mejor calidad. |
| **Noticia que contradice la tesis** | Reevalúa: ¿invalida el stop o la tesis? Actúa sobre la regla, no sobre el miedo. |
| **Consejos externos / redes sociales** | Trátalos como hipótesis: verifica con tus niveles y tu riesgo. |
| **Apalancamiento tentador** | Calcula el peor caso con gap; si no lo toleras, no. |
| **Necesidad de dinero a corto plazo** | No lo inviertas en renta variable. |

## 4. Checklist previo a cada operación

- [ ] ¿Cuál es el contexto (mercado, sector, VIX, macro)?
- [ ] ¿Qué dice el marco mayor (mensual/semanal)?
- [ ] ¿Dónde estoy respecto a niveles (suelos/techos **confirmados o provisionales**, Fib con escala declarada, MAs, AVWAP; POC solo con Volume Profile real)? ¿Serie cotizada para niveles?
- [ ] ¿Cuántas confluencias marca la checklist del [§18 del catálogo](01-marcaciones-grafico.md#18-protocolo-del-gráfico-ultra-definido)? (≥ 7/10 es una **checklist editorial sin calibración**, no una probabilidad ni una ventaja demostrada).
- [ ] ¿Cuál es la entrada (o rango), el stop y los objetivos? ¿R ponderado ≥ 2 con la peor entrada y T1 al lado correcto de toda entrada?
- [ ] ¿Cuánto arriesgo en € y en %? ¿Cabe en el riesgo **bruto** abierto (límite más estricto vigente)? ¿Y en la exposición máxima?
- [ ] ¿Hay eventos próximos (earnings, FOMC)?
- [ ] ¿Liquidez y spread aceptables?
- [ ] ¿Qué invalida la tesis?
- [ ] ¿Estoy tranquilo, descansado y sin presión?

## 5. Plantilla del plan de operación

```
Activo / marco:
Sesgo (marco mayor):
Setup (nombre y confluencias):
Vehículo (ticker, mercado, moneda, multiplicador) y serie de los niveles (cotizada):
Entrada (precio o rango):     Stop (lado de protección):     R en € / %:
Objetivos:  T1 ___ (R peor/mejor=__)  T2 ___  T3 ___   Fracciones de salida:   R ponderado (peor entrada):
Tamaño (mín. por riesgo y por exposición):     Riesgo bruto abierto tras la operación:
Invalidación de la tesis:
Eventos próximos:
Gestión (BE, parciales, trailing):
Resultado (R) y nota de aprendizaje:
```

## 6. Principio rector

> Tu trabajo no es predecir, es **reaccionar con un plan** y **sobrevivir a los errores**. La mayoría de las pérdidas graves vienen de tamaño excesivo, no mover stops y no aceptar que se equivocan; no de falta de indicadores.
