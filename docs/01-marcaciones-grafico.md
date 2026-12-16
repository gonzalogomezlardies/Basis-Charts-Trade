# 01 · Catálogo completo de marcaciones en un gráfico

> Guía de referencia. Qué es cada marca, cómo ponerla, qué dato aporta y cuántas poner.
> **Aviso:** ninguna marca predice el futuro. Cada una describe *dónde hay interés de compra/venta*, *qué fase tiene el precio* o *cuánto riesgo asumes*. Lee primero el [aviso de riesgo del README](../README.md#aviso-de-riesgo).

## Índice

0. [Principios y convenciones](#0-principios-y-convenciones)
1. [Estructura de mercado: suelos, techos y niveles](#1-estructura-de-mercado-suelos-techos-y-niveles)
2. [Líneas: tendencia, canales y figuras](#2-líneas-de-tendencia-canales-y-geometría)
3. [Medias móviles (todos los tipos)](#3-medias-móviles)
4. [Volumen, VWAP y Volume/Market Profile](#4-volumen-vwap-y-profiles)
5. [Fibonacci completo](#5-fibonacci-completo)
6. [Gann](#6-gann)
7. [Pitchforks (horquillas)](#7-pitchforks)
8. [Elliott](#8-ondas-de-elliott)
9. [Wyckoff](#9-wyckoff)
10. [Velas japonesas](#10-velas-japonesas)
11. [Patrones de gráfico](#11-patrones-de-gráfico)
12. [Indicadores y osciladores](#12-indicadores-y-osciladores)
13. [Pivotes y niveles intradía](#13-pivotes-y-niveles-intradía)
14. [Smart Money Concepts (SMC/ICT)](#14-smart-money-concepts-smcict)
15. [Contexto: fuerza relativa, amplitud, macro, sentimiento](#15-contexto-de-mercado)
16. [Capas de eventos y fundamentales](#16-capas-de-eventos-y-fundamentales)
17. [Multi-temporalidad: qué marcar en cada marco](#17-multi-temporalidad)
18. [Protocolo: cómo montar el "gráfico ultra definido"](#18-protocolo-del-gráfico-ultra-definido)
19. [Qué marca cada uno de los 10 inversores](#19-qué-marca-cada-uno-de-los-10-inversores)
20. [Errores típicos de marcación](#20-errores-típicos)

---

## 0. Principios y convenciones

**Regla de oro:** más marcas ≠ más información. Cada marca debe responder a una pregunta: *¿dónde entro? ¿dónde me equivoco? ¿dónde salgo? ¿en qué fase estoy?* Si dos marcas dicen lo mismo, es **confluencia** (bien); si hay 40 líneas a menos de 1 ATR entre sí, es **ruido** (mal). Por eso el protocolo de la sección 18 ordena por prioridad y los niveles de análisis ([05](05-niveles-analisis.md)) deciden cuántas capas se activan.

**Escala:** usa **logarítmica** en cualquier activo que haya variado >30–40 % en el rango visible (acciones growth, cripto, índices a largo plazo). Aritmética para intradía y rangos cortos. Fibonacci, líneas de tendencia y canales **deben dibujarse en la misma escala** en que se interpretan.

**Zonas, no líneas:** un nivel real es una *banda*. Grosor sugerido = 0,25–0,5 × ATR(14) del marco en que lo dibujas. Los "mechones" (wicks) marcan el extremo; los cuerpos de cierre marcan el centro de la zona.

**Convención de color y grosor (propuesta, mantenla fija en todo el proyecto):**

| Elemento | Color | Grosor / estilo |
|---|---|---|
| Soporte (suelo) | Verde | Zona sólida; más grueso = marco mayor |
| Resistencia (techo) | Rojo | Zona sólida |
| Nivel que cambió de rol (flip) | Naranja | Zona con borde punteado |
| Tendencia / canal | Azul | Línea continua (ruptura = punteada) |
| Medias móviles | Escala de grises-azul (rápida clara → lenta oscura) | 1–2 px |
| Fibonacci | Dorado/amarillo (0,618 y 0,5 más gruesos) | Fino, etiquetas con precio |
| VWAP / AVWAP | Morado | Continua |
| Volume Profile (POC/VAH/VAL) | Cian | POC grueso; VAH/VAL finos |
| Pivotes / niveles diarios | Gris | Punteado |
| Stop / objetivo de la operación | Rojo / Verde con etiqueta R | Horizontales cortas |
| Eventos (earnings, FOMC) | Vertical gris con etiqueta | Fina |

**Jerarquía de marcos (peso de una marca):** Mensual > Semanal > Diario > 4H > 1H > 15m > 5m > 1m. Un nivel semanal pesa más que diez niveles de 5m. Una marca de un marco menor que contradice una del mayor se trata como *ruido* salvo que sea la entrada deliberada de un trade de plazo corto.

---

## 1. Estructura de mercado: suelos, techos y niveles

La estructura es la base de todo lo demás. Se construye a partir de **swings (pivotes)**.

### 1.1 Qué es un swing
- **Swing high (techo local):** vela cuyo máximo es mayor que los de *n* velas a cada lado (fractal de *n* = 2, 3, 5…).
- **Swing low (suelo local):** simétrico.
- **Confirmación causal (obligatoria):** como el fractal necesita *n* velas **posteriores**, un swing solo está confirmado cuando han **cerrado** esas *n* velas. Antes es un **mínimo/máximo provisional** y se etiqueta así. Ejemplo: en un análisis del 15-dic-2026, un mínimo semanal del 20-nov-2026 no puede ser fractal confirmado de orden 13 (harían falta 13 semanas posteriores), ni uno mensual de noviembre de orden 6. Anota la **fecha de confirmación** de cada swing ([03 §2.3](03-quant-formulas-herramientas.md#23-swings-causales-y-doble-suelo)). La barra semanal o mensual en curso no cuenta.
- **Significancia:** un swing es "mayor" si su reacción posterior supera ~2–3 ATR o rompe el swing anterior. Marca primero los mayores (marco mensual/semanal), luego baja de marco.

### 1.2 Tendencia por estructura (Dow)
| Estructura | Lectura |
|---|---|
| Máximos y mínimos crecientes (HH/HL) | Tendencia alcista |
| Máximos y mínimos decrecientes (LH/LL) | Tendencia bajista |
| Rango (máximos y mínimos similares) | Lateral / acumulación o distribución |
| Pierde el último HL (alcista) o supera el último LH (bajista) | **Cambio de carácter** (aviso; confirmación = rompe el swing contrario) |

Marca con etiquetas **HH, HL, LH, LL** en cada swing. Dato que aporta: dirección dominante, y *dónde* se invalida (el último HL en tendencia alcista = nivel de invalidación natural).

### 1.3 Soportes y resistencias (S/R) — cómo marcarlos
1. Empieza en **mensual/semanal**: máximos y mínimos históricos, máximos/mínimos de 52 semanas, mínimos de cada ciclo.
2. Busca **zonas de reacción repetida**: ≥2 toques con reacción >1 ATR. (Heurística de lectura, sin muestra que la calibre: más toques dan más visibilidad al nivel, pero también se dice que cada toque lo debilita al consumir órdenes; ninguna de las dos afirmaciones está demostrada aquí).
3. Dibuja una banda desde el cierre-cuerpo más cercano hasta el wick extremo.
4. Registra en la etiqueta: fecha del primer toque, nº de toques, marco.
5. **Cuántos:** 3–6 niveles visibles por encima y por debajo del precio actual. Si hay más, deja los de marcos mayores.

**Qué datos aporta:** zona donde históricamente hubo desequilibrio oferta/demanda; objetivos probables; ubicación del stop (más allá del nivel, no en él).

### 1.4 Suelos (soportes) – taxonomía completa

| Tipo | Definición | Cómo marcarlo | Qué indica |
|---|---|---|---|
| **Suelo histórico / mínimo absoluto** | Mínimo más bajo de toda la serie o del ciclo | Línea/zona en el wick más bajo; etiqueta con fecha | Base de ciclo; romperlo = cambio de régimen |
| **Suelo antiguo** | Mínimo de un ciclo/tendencia anterior, lejano en el tiempo | Zona gris-verde, etiqueta "antiguo + año" | Memoria de mercado: tenedores atrapados, órdenes institucionales; relevancia decae con la edad pero no desaparece, sobre todo si hubo mucho volumen |
| **Suelo nuevo / reciente** | Último swing low **confirmado** (si aún no lo está: "mínimo provisional") | Zona verde sólida; etiqueta con fecha de confirmación | Soporte táctico; su ruptura invalida la tendencia actual (HL) |
| **Suelo intermedio / HL** | Mínimo más alto dentro de tendencia alcista | Etiqueta HL | Zona de compra en pullback |
| **Doble suelo (W)** | Dos mínimos **confirmados** en zona (±1 ATR) separados ≥ 10–20 velas, con rebote medible entre ellos (p. ej. ≥ 2 ATR) | Marca ambos mínimos, línea de cuello en el máximo intermedio; objetivo de proyección (heurístico) = cuello + (cuello − suelo) | **Candidato** hasta un cierre por encima del cuello; entonces **confirmado**, con fecha de señal = ese cierre, nunca la del mínimo |
| **Doble suelo ascendente / descendente** | Segundo mínimo más alto (alcista, más fuerte) o más bajo (spring/trampa) | Igual; anota si el 2.º suelo tuvo menos volumen | Alto: demanda entra antes. Más bajo con recuperación rápida = *spring* tipo Wyckoff |
| **Triple suelo** | Tres mínimos en la misma zona | Igual con cuello | Mismo método que el doble; no hay aquí muestra que demuestre que sea más fiable |
| **Suelo redondeado (cuenco)** | Transición gradual de bajista a alcista | Curva (usa línea de tendencia curva o varias) | Acumulación lenta |
| **Suelo en V** | Reversión brusca sin base | Solo el extremo; confirmación = recuperación del 50 % de la caída | Capitulación (suele traer volumen climático) |
| **Suelo de capitulación** | Mínimo con volumen extremo y mecha larga | Marca vela y volumen (≥2–3× medio) | Fin potencial de pánico; no es entrada automática |
| **Suelo de rango** | Base de un rango lateral | Zona + rango completo | Compra en rango/ruptura |
| **Suelo de gap** | Zona del gap alcista sin rellenar | Rectángulo del gap | Soporte si el gap es de ruptura |
| **Suelo de volumen (HVN/POC)** | Nivel con gran volumen negociado | Solo de un Volume Profile **real** (operaciones o intradía fino); no de OHLCV diario | Zona de aceptación de precio |
| **Suelo dinámico** | MA, VWAP, línea de tendencia, banda | Ver secciones 2–4 | Soporte que se mueve con el tiempo |
| **Suelo de flip (ex-resistencia)** | Resistencia rota que ahora soporta | Naranja | Confirmación de ruptura válida si aguanta el retest |

**Techos:** misma taxonomía invertida (techo histórico/ATH, doble/triple techo, techo redondeado, techo en pico, ex-soporte convertido en resistencia, etc.).

### 1.5 Ruptura, retest, falsa ruptura
- **Ruptura válida:** cierre (no solo wick) más allá de la zona ≥ 0,5–1 ATR, preferiblemente con volumen ≥ 1,5× el medio.
- **Retest:** vuelta al nivel roto desde el otro lado; si mantiene = *flip*, mejor entrada (riesgo menor).
- **Falsa ruptura (fakeout / trampa / UT/spring):** pasa el nivel y cierra de vuelta dentro en 1–3 velas. Marca con "×" y la etiqueta *"FB"*. Dato: señal contraria fuerte, el stop de quienes entraron alimenta el movimiento opuesto.
- **Gaps:** marca origen y relleno. Tipos: *común* (en rango, se rellena), *ruptura* (sale de base con volumen), *continuación/medido* (a mitad de movimiento), *agotamiento* (final de tendencia), *isla* (reversión rodeada de gaps).

### 1.6 Números redondos y niveles psicológicos
Marca cada 1/5/10/50/100 según precio del activo (ej.: BTC cada 5 000/10 000; acción de 50 $ cada 5 $). Aportan: concentración de órdenes límite y de opciones.

---

## 2. Líneas de tendencia, canales y geometría

| Marca | Cómo ponerla | Qué dato aporta |
|---|---|---|
| **Línea de tendencia alcista** | Une ≥2 mínimos crecientes; 3.º toque confirma | Pendiente = ritmo; ruptura = pérdida de ritmo (no necesariamente de tendencia) |
| **Línea de tendencia bajista** | Une ≥2 máximos decrecientes | Idem |
| **Tendencia principal vs. secundaria** | Principal en semanal/mensual; secundaria en diario | La pendiente se mide en **precio por unidad de tiempo** (o % por periodo en log), no en grados de pantalla: el ángulo visible cambia con el zoom, la altura del gráfico y la escala |
| **Canal paralelo** | Paralela a la línea de tendencia por el extremo opuesto | Rango dinámico; extremos = zonas de toma de beneficio / compra |
| **Canal de regresión lineal** | Regresión de los cierres ± 1–2 desv. típicas | Desviación estadística respecto a la tendencia (reversión a la media) |
| **Canal ascendente roto al alza** | Cierre sobre el techo del canal | Aceleración |
| **Abanico de tendencia (fan)** | 3 líneas desde el mismo origen: 3 pendientes decrecientes | Ruptura de la 3.ª = fin del movimiento |
| **Líneas de cuello** | Horizontal en el punto de ruptura de un patrón | Confirmación y objetivo |
| **Cuñas (wedges)** | Dos líneas convergentes con misma dirección | Ascendente (bajista a menudo), descendente (alcista a menudo); agotamiento |
| **Triángulos** | Convergentes simétrico/ascendente/descendente | Compresión de volatilidad → expansión |
| **Banderas / gallardetes** | Canal pequeño contra la tendencia tras impulso | Continuación; objetivo = asta |
| **Rectángulo** | Rango horizontal | Acumulación/distribución |
| **Líneas de ángulo** | 1:1, 1:2 en unidades declaradas de precio por barra (ver Gann) | Referencia geométrica heurística; sin unidades fijadas no tiene significado |
| **Línea de tendencia en oscilador** | Sobre RSI/MACD | Anticipa ruptura del precio |

**Cuántas:** 1 tendencia mayor + 1 menor por marco; elimina las que ya no se respetan.
**Nota práctica:** no fuerces la línea para que toque; si necesitas "ajustarla" 3 veces, no es una línea válida.

---

## 3. Medias móviles

### 3.1 Tipos y cuándo usarlos
| Tipo | Fórmula/idea | Característica | Uso típico |
|---|---|---|---|
| **SMA** | Media simple de n cierres | Suave, retrasada | Niveles institucionales (50/100/200) |
| **EMA** | Pondera más lo reciente (α = 2/(n+1)) | Más rápida | Tendencia y pullbacks (9, 12, 20, 21, 26, 50) |
| **WMA** | Pesos lineales | Entre SMA y EMA | Suavizado |
| **HMA (Hull)** | WMA de 2·WMA(n/2) − WMA(n), suavizado √n | Muy poca latencia | Giros tempranos (más falsas señales) |
| **DEMA / TEMA** | 2·EMA − EMA(EMA); 3·EMA − 3·EMA² + EMA³ | Reduce lag | Señales rápidas |
| **KAMA (Kaufman)** | Se adapta con el ratio de eficiencia | Rápida en tendencia, lenta en rango | Filtrar ruido |
| **VWMA** | Ponderada por volumen | Refleja dónde hubo participación | Confirmación de tendencia |
| **ALMA** | Ventana gaussiana desplazada | Suave y poco lag | Tendencia limpia |
| **SMMA / RMA (Wilder)** | α = 1/n | Base de RSI/ATR/ADX | Contexto |
| **LSMA / regresión** | Valor de regresión lineal | Predice un paso | Pendiente |
| **FRAMA, T3, ZLEMA, McGinley, Jurik** | Variantes adaptativas / de baja latencia | Menos lag | Optimización |
| **Ribbon (cinta)** | 6–12 EMAs (8…55 o 10…100) | Abanico = tendencia; entrelazadas = rango | Fuerza y compresión |
| **MAs de Ichimoku** | Tenkan (9) y Kijun (26) como medios de máx/mín | Equilibrio | Ver §12 |
| **MA envelope** | MA ± % | Canal fijo | Sobreextensión |
| **Media del precio de Anclaje (AVWAP)** | Ver §4 | Coste medio de un grupo | Soporte/resistencia dinámico |

### 3.2 Periodos que más miran los participantes
- **Corto plazo:** 8, 9, 10, 20 EMA. **Swing:** 21 EMA, 50 SMA. **Tendencia:** 100, 150, 200 SMA. **Largo:** 200 **días** ≈ 40 semanas ≈ 10 meses (Faber): son aproximaciones de la misma ventana de unos 9–10 meses y no dan valores idénticos. La **200 semanas** es otra cosa: unas 1.000 sesiones (~4 años), filtro plurianual. También 50 semanal.
- **Cruces:** *Golden cross* (50 sobre 200) y *death cross* (50 bajo 200): lentos, confirman más que anticipan; tras ellos los resultados históricos varían mucho entre activos y épocas.
- **Cinta de Minervini (trend template):** precio > 150 y 200; 150 > 200; 200 en alza ≥ 1 mes; 50 > 150 > 200; precio > 50; precio ≥ 30 % sobre mínimo de 52 semanas y a ≤ 25 % del máximo.

### 3.3 Datos que aportan
- **Pendiente** = fuerza de tendencia. **Distancia precio-MA** (en ATR) = sobreextensión (>3–4 ATR de la 50 en acciones growth suele ser zona de toma parcial).
- **Orden de las MAs** (cinta) = fase. **Pullback a la MA** = zona de entrada en tendencia.
- **Cuántas:** 3–5 por marco. Diario: 10/21 EMA, 50 SMA, 200 SMA. Semanal: 10/40 SMA y 200 SMA.

---

## 4. Volumen, VWAP y profiles

### 4.1 Volumen básico
- **Barras de volumen + MA de volumen (20/50):** relativiza.
- **Volumen relativo (RVOL):** volumen actual / volumen medio a esa hora. >1,5–2 = interés anormal.
- **Climax:** volumen extremo con mecha larga = capitulación o *blow-off* (techo o suelo).
- **Dry-up (sequía):** volumen mínimo en una consolidación = oferta agotada (típico del VCP).
- **VSA (Volume Spread Analysis):** relaciona rango de vela, cierre y volumen. *Esfuerzo vs. resultado:* mucho volumen sin avance = absorción.
- **Up/Down volume ratio, volumen de acumulación/distribución:** semanas con cierre alto y volumen alto = acumulación.

### 4.2 Indicadores de volumen
| Indicador | Qué mide | Señal |
|---|---|---|
| **OBV** | Suma/resta volumen según el cierre | Divergencias; ruptura de OBV antes que el precio |
| **A/D line (Acumulación/Distribución)** | Volumen × posición del cierre en el rango | Presión compradora/vendedora |
| **CMF (Chaikin Money Flow, 20/21)** | A/D normalizado | >0 compra, <0 venta |
| **MFI** | RSI ponderado por volumen | Sobrecompra/sobreventa con volumen |
| **Force Index (Elder)** | Δprecio × volumen | Impulso |
| **Volume Oscillator, VROC** | Variación del volumen | Expansión/contracción |
| **Ease of Movement** | Precio vs volumen | Facilidad de avance |
| **CVD / Delta (footprint)** | Volumen agresivo comprador − vendedor | Requiere datos *tick/order flow* |
| **Volumen de opciones, put/call** | Posicionamiento derivado | Ver §15 |

### 4.3 VWAP y VWAP anclado
- **VWAP de sesión:** Σ(precio típico × volumen) / Σ volumen, reinicia cada día. Referencia institucional intradía. Bandas ±1/±2/±3 desviaciones.
- **VWAP anclado (AVWAP):** ancla en un evento: *mínimo mayor, máximo mayor, gap de earnings, ruptura, IPO, inicio de año, fecha de noticia, mínimo de Covid, etc.* Representa el **coste medio de quienes entraron desde ese evento**.
- **Cuántos:** 2–4 AVWAPs: (1) mínimo de ciclo mayor, (2) último swing low significativo, (3) último earnings/gap, (4) inicio de año/trimestre. Si el precio los respeta, hay soporte dinámico.
- **Uso:** precio > AVWAP anclado en mínimo = compradores en beneficio; pérdida con volumen = pierden control.

### 4.4 Volume Profile (VPVR, Session, Fixed Range)
Histograma horizontal: *volumen negociado a cada precio*. **Requisito de datos:** operaciones precio-volumen o barras intradía finas; documenta fuente, granularidad, periodo, binning y método de Value Area. Con OHLCV diario solo se obtiene un **perfil aproximado por precio típico** ([03 §2.5](03-quant-formulas-herramientas.md#25-perfil-aproximado-por-precio-típico-no-es-volume-profile)), que **no** produce POC/VAH/VAL válidos.
| Marca | Qué es | Qué aporta |
|---|---|---|
| **POC (Point of Control)** | Precio con más volumen | Referencia de "valor"; zona de posible reacción (heurística, sin probabilidad demostrada) |
| **Value Area (70 %)** | Rango que contiene el 70 % del volumen | "Valor aceptado" |
| **VAH / VAL** | Techo y suelo del Value Area | **Ruptura y aceptación** por encima de VAH (cierres/tiempo fuera del área) = continuación: la referencia siguiente está **arriba**, no en VAL. **Fallo de la ruptura**: si el precio vuelve a entrar en el área y es **aceptado dentro** (p. ej. dos periodos de 30 min de Market Profile, o el cierre de la sesión dentro), la heurística llamada "regla del 80 %" apunta al **extremo opuesto** (VAL tras fallo arriba, VAH tras fallo abajo). Es una regla de tradición de Market Profile para futuros intradía; aquí **no hay muestra** que respalde el 80 %, y no se usa como probabilidad |
| **HVN (High Volume Node)** | Picos del perfil | Aceptación → frena, soporte/resistencia |
| **LVN (Low Volume Node)** | Valles | Rechazo → precio lo atraviesa rápido; buenos stops/objetivos |
| **Naked POC** | POC de una sesión previa no revisitado | Referencia de posible revisita (heurística) |
| **Perfil en D / P / b / forma de "doble distribución"** | Formas de perfil (equilibrado, cola compradora, vendedora) | Día de tendencia vs equilibrio |
| **Single prints / poor highs-lows** | Excesos sin negociación | Rechazo; los máximos "pobres" suelen revisitarse |

**Qué perfiles dibujar:** (a) Fixed Range del último gran rango/base, (b) Visible Range del marco actual, (c) sesión previa y actual (intradía), (d) perfil semanal/mensual (swing).

### 4.5 Market Profile (TPO)
Letras por periodo de 30 min. Aporta: **Initial Balance (IB)** = rango de la 1.ª hora, *Open types* (open-drive, open-test-drive, open-rejection-reverse, open-auction), *excess*, *poor structure*. Lo usan traders de futuros; es un complemento, no obligatorio.

---

## 5. Fibonacci completo

> Fibonacci es **heurística**: el valor está en la *confluencia* con estructura, volumen y MAs. Por sí solo no tiene ventaja estadística demostrada. Pero mucha gente los mira, y eso crea zonas de reacción (profecía autocumplida parcial).

### 5.1 Razones y de dónde salen
Serie: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89…
- 0,618 = F(n)/F(n+1) ("proporción áurea"); 0,382 = F(n)/F(n+2); 0,236 = F(n)/F(n+3); 1,618 = inverso de 0,618; 2,618 = 1,618². 0,786 = √0,618; 0,5 y 0,707 (√0,5) **no** son Fibonacci pero se usan.

### 5.2 Retrocesos (retracements)
Niveles estándar: **0 – 0,236 – 0,382 – 0,5 – 0,618 – 0,705 (OTE) – 0,786 – 1**.
| Nivel | Qué indica |
|---|---|
| 0,236 | Pullback muy superficial: tendencia muy fuerte |
| 0,382 | Pullback sano en tendencia fuerte |
| **0,5** | Mitad (Dow/Gann); zona de equilibrio |
| **0,618** | "Golden pocket" (0,618–0,65 en SMC se amplía a 0,618–0,786) |
| 0,705–0,786 | Pullback profundo; si se pierde 0,786 el patrón suele fallar (hasta ABCD/armónicos usan 0,786) |
| 1,0 | Invalida el swing |

**Cómo poner uno:** desde el *swing low significativo* al *swing high significativo* (alcista) —de wick a wick o de cierre a cierre; sé coherente—. Se lee el retroceso del último impulso.

### 5.3 Extensiones y proyecciones
- **Extensiones (sobre el mismo swing):** 1,0 – 1,272 – 1,414 – **1,618** – 2,0 – 2,236 – **2,618** – 3,618 – 4,236. Objetivos de beneficios tras romper el máximo previo.
- **Proyección AB=CD (trend-based extension):** puntos A (inicio), B (fin del impulso), C (fin del retroceso). Objetivos: C + 0,618·AB, C + 1,0·AB, C + 1,272·AB, C + 1,618·AB.
- **Retroceso del impulso en Elliott:** Onda 2 → 0,5–0,618 de la onda 1; Onda 4 → 0,382 de la 3; Onda 3 → 1,618 de la 1; Onda 5 → 0,618–1,0 de la 1 o 0,382–0,618 de 0→3.
- **Retroceso externo (external retracement):** tras ruptura del swing, mide 1,272/1,618 del retroceso.

### 5.4 Herramientas Fibonacci (todos los tipos)
| Herramienta | Qué hace | Cuándo |
|---|---|---|
| **Retracement** | Retrocesos de un swing | Pullbacks |
| **Extension (trend-based)** | 3 puntos A-B-C proyectados | Objetivos |
| **Channel** | Canal con paralelas a ratios Fib | Tendencia con estructura Fib |
| **Time Zones** | Líneas verticales en 1,2,3,5,8,13,21… velas | Ciclos de tiempo (heurístico) |
| **Trend-based Time** | Tiempos proyectados desde A-B-C | Cuándo puede acabar un movimiento |
| **Fib Speed Resistance Fan** | Abanico a 0,382/0,5/0,618 de la altura | Pendientes de soporte/resistencia |
| **Fib Arcs** | Arcos circulares | Precio+tiempo (poco usado) |
| **Fib Circles / Spiral** | Círculos/espiral áurea | Visual, bajo valor práctico |
| **Fib Wedge** | Cuña con pendientes Fib | Rara |
| **Pitchfan** | Abanico desde pitchfork | Ver §7 |
| **Fib-based Channel / Speed Fan** | — | Complemento |
| **Retroceso en indicadores** | Fibonacci sobre RSI/MACD | Menos fiable |
| **Patrones armónicos** | Gartley (0,618 / 0,786 XA), Bat (0,886), Butterfly (1,27), Crab (1,618), Shark, Cypher, ABCD, 3-Drives | Reversión a partir de ratios exactos; **alto riesgo de ajuste a posteriori** |

**Ratios armónicos** (referencia): *Gartley*: B 0,618 XA, D 0,786 XA; *Bat*: B 0,382–0,5, D 0,886; *Butterfly*: D 1,27 XA; *Crab*: D 1,618 XA; *Cypher*: C 1,13–1,414 XA, D 0,786 XC.

### 5.5 Cuántos, dónde y con qué frecuencia
1. **Macro (obligatorio, 1 por activo):** retroceso/extensión desde el mínimo del ciclo mayor al máximo histórico (mensual o semanal, **escala log**: los niveles se calculan con logaritmos, no con la fórmula lineal; de 100 a 400 el 50 % es **200 en log** y 250 en lineal). Declara la escala de cada Fib y no mezcles ambas en una tabla. Da los grandes niveles de corrección y objetivos.
2. **Swing mayor del marco superior (1–2):** el último gran impulso del semanal/diario.
3. **Swing actual del marco de trabajo (1):** último impulso significativo del diario/4H, y **otro** del último pullback si se está en corrección.
4. **Marco de entrada (1):** 1H o 15m para afinar entrada, solo si hay trade planificado.
5. **Total:** nivel 1 = 0–1 Fib; nivel 2 = 2–3 Fib; nivel 3 = 4–6 Fib agrupados en **clusters**.
6. **Cluster/confluencia:** busca zonas donde coinciden ≥2–3 niveles de distintos swings (±0,5 ATR). Puntúa: 1 punto por cada coincidencia con soporte/resistencia, MA, VWAP anclado, POC (solo con perfil real), número redondo.
7. **Cuándo redibujar:** cuando el swing de referencia se supera (nuevo máximo/mínimo significativo) o se invalida (cierre más allá del 100 %). **No** muevas el Fib para que "encaje": define la regla *antes* (p. ej. "máximo y mínimo por cierres semanales").
8. **Regla de lectura (no estadística):** se suele leer un retroceso de 0,382–0,618 como pullback normal y un cierre más allá de 0,786 como tendencia dañada. No hay aquí muestra que demuestre que esos retrocesos sean "los más comunes"; para afirmarlo haría falta activo, periodo, regla causal de swings y validación fuera de muestra.

### 5.6 Lectura práctica
- **Retroceso + volumen decreciente + soporte estructural + MA** = setup de mayor calidad.
- **Extensión 1,272 / 1,618** = objetivos parciales; 2,618 solo en tendencias extremas.
- Si un nivel Fib no coincide con ninguna otra marca, no le des peso.

---

## 6. Gann

> Mucho de Gann es difícil de verificar; trata sus técnicas como **geometría heurística sin poder predictivo demostrado**. **Ángulos:** un "45°" en pantalla no significa nada, porque cambia con el zoom, la altura del gráfico y la escala (lineal o log). Una pendiente 1×1 solo es reproducible si fijas **unidad de precio por unidad de tiempo** (p. ej. 1 $ por barra diaria, o 1 % por semana en log) y tipo de escala. Sin eso, no clasifiques una tendencia por su ángulo.

| Marca | Cómo | Qué aporta |
|---|---|---|
| **Gann Fan** | Líneas desde un mínimo/máximo con pendientes 1×8, 1×4, 1×3, 1×2, **1×1**, 2×1, 3×1, 4×1, 8×1, definidas en **unidades declaradas** (precio por barra) | En la tradición de Gann, la 1×1 es la referencia "ideal" (estar sobre ella = fuerza). Solo tiene sentido con la unidad fijada; no es 45° de pantalla. Sin evidencia de poder predictivo |
| **Ángulos Gann** | Rectas a esas pendientes | Soportes/resistencias dinámicos |
| **Retrocesos Gann** | 12,5 %, 25 %, 33 %, 37,5 %, 50 %, 62,5 %, 66 %, 75 %, 87,5 % | Divisiones del rango en octavos y tercios; **50 %** es clave |
| **Square of 9 / Square of 12 / Hexagon** | Tabla en espiral de números; el precio en raíz cuadrada ±180° y ±360° | Niveles de precio y fechas; muy controvertido |
| **Ciclos de tiempo** | Aniversarios, 90/180/360 días, 7, 14, 21 | Fechas de giro potenciales |
| **Gann Box / Cuadrado** | Rectángulo de tiempo × precio | Equilibrio tiempo-precio |
| **Gann Swing Chart** | Swings sin ruido (con filtros de 2–3 barras) | Estructura limpia |

---

## 7. Pitchforks

| Tipo | Construcción | Uso |
|---|---|---|
| **Andrews (original)** | Mediana desde el primer pivote al punto medio entre 2.º y 3.º; paralelas por 2.º y 3.º | La tradición dice que el precio tiende a volver a la mediana (sin muestra verificable: no se usa ningún porcentaje); ruptura de la línea superior/inferior = aceleración o debilidad |
| **Schiff / Schiff modificada** | Inicio desplazado | Tendencias empinadas |
| **Inside Pitchfork** | Variantes que pivotan | Canal más ajustado |
| **Pitchfan** | Abanico de la horquilla | Soporte/resistencia adicionales |

**Cuántas:** 1–2 por marco, siempre con pivotes significativos.

---

## 8. Ondas de Elliott

**Idea:** el precio avanza en 5 ondas de impulso (1-2-3-4-5) y 3 correctivas (A-B-C), fractalmente.
**Reglas inquebrantables:** (1) Onda 2 no retrocede más del 100 % de la 1. (2) Onda 3 nunca es la más corta de las impulsivas (1, 3, 5). (3) Onda 4 no entra en el territorio de la 1 (excepto diagonales).
**Directrices:** alternancia (2 brusca ⇒ 4 plana y viceversa), la 3 suele ser la más larga (1,618 × 1), canal 1-3 y 2-4, extensión de una onda.
**Correcciones:** *zigzag* (5-3-5), *plana* (3-3-5), *irregular/expandida*, *triángulo* (3-3-3-3-3), *doble/triple zigzag (W-X-Y)*.
**Cómo marcarlo:** etiquetas ①②③④⑤ y ⒶⒷⒸ en cada grado (Supermillennium → Minuette), guardando un **conteo alternativo** y la **invalidación** exacta (precio que anula el conteo).
**Qué aporta:** escenarios con objetivos Fib. **Advertencia:** muy subjetivo; dos analistas rara vez coinciden. Úsalo solo con invalidación clara.

---

## 9. Wyckoff

### 9.1 Leyes
Oferta y demanda; Causa y efecto (el rango = causa, el movimiento posterior = efecto); Esfuerzo vs. resultado.

### 9.2 Fases y eventos
| Evento | Significado | Dónde marcarlo |
|---|---|---|
| **PS** Preliminary Support | Primera pausa de la caída | Volumen alto |
| **SC** Selling Climax | Capitulación | Vela de rango amplio + volumen máximo |
| **AR** Automatic Rally | Rebote automático | Define techo del rango |
| **ST** Secondary Test | Prueba del SC con menos volumen | Cerca/en el suelo |
| **Spring (Shakeout)** | Perforación falsa del suelo | Suelo roto y recuperado rápido |
| **Test del Spring** | Re-test con volumen bajo | Punto de entrada |
| **SOS** Sign of Strength | Ruptura alcista con volumen | Tras el spring |
| **LPS** Last Point of Support | Pullback final antes de subir | Zona de compra |
| **BU/JAC** Back-up / Jump across the Creek | Salto el "arroyo" (resistencia) | Ruptura del rango |
| **BC** Buying Climax | Techo con volumen extremo | Distribución |
| **UT / UTAD** Upthrust (after distribution) | Rotura falsa del techo | Señal de distribución |
| **SOW / LPSY** Sign of Weakness / Last Point of Supply | Debilidad / último rebote | Venta/aviso |
| **Creek / Ice** | Resistencia/soporte del rango | Líneas horizontales |

**Fases:** Acumulación A–E; Distribución A–E. **Marcas:** rectángulo del rango, *Creek* / *Ice*, etiquetas de eventos, objetivo por **conteo Point & Figure** (columnas en el rango × box × reversión).

---

## 10. Velas japonesas

> Las velas son **contexto + confirmación**: una vela sin ubicación (en un soporte/resistencia, con volumen) no vale casi nada.

### 10.1 Anatomía
Cuerpo = |cierre − apertura|; mechas = rechazo; cierre vs rango = quién ganó la sesión.

### 10.2 Velas simples
| Vela | Aspecto | Significado / dónde |
|---|---|---|
| **Marubozu** | Cuerpo sin mechas | Fuerza total (alcista/bajista) |
| **Doji estándar** | Apertura ≈ cierre | Indecisión; importante en extremos |
| **Doji de pata larga** | Mechas largas | Gran indecisión |
| **Libélula (dragonfly)** | Mecha inferior larga | Rechazo bajista; alcista en suelo |
| **Lápida (gravestone)** | Mecha superior larga | Rechazo; bajista en techo |
| **Martillo (hammer)** | Cuerpo pequeño arriba, mecha inferior ≥ 2× cuerpo | Reversión alcista en suelo |
| **Martillo invertido** | Mecha superior larga tras caída | Posible reversión; exige confirmación |
| **Hombre colgado (hanging man)** | Martillo en techo | Reversión bajista (confirmar) |
| **Estrella fugaz (shooting star)** | Mecha superior larga en techo | Rechazo bajista |
| **Peonza (spinning top)** | Cuerpo pequeño, mechas similares | Duda |
| **Belt hold (yorikiri)** | Marubozu de apertura en extremo | Fuerte giro |
| **Pin bar** | Cola larga + cuerpo pequeño | Rechazo de precio |
| **Inside bar / outside bar** | Contenida / engloba la anterior | Compresión / expansión |

### 10.3 Dos velas
**Envolvente (engulfing)** alcista/bajista; **harami** y **harami cross**; **piercing line**; **dark cloud cover**; **tweezer tops/bottoms**; **kicker (gap + inversión)**; **counterattack lines**; **meeting lines**; **on-neck / in-neck / thrusting**; **separating lines**; **matching low/high**.

### 10.4 Tres o más velas
**Morning star / Evening star**; **morning/evening doji star**; **abandoned baby**; **three white soldiers / three black crows**; **three inside up/down**; **three outside up/down**; **three-line strike**; **tri-star**; **rising / falling three methods**; **upside/downside Tasuki gap**; **stick sandwich**; **homing pigeon**; **ladder bottom**; **unique three river**; **concealing baby swallow**; **breakaway**; **mat hold**; **advance block / deliberation**.

### 10.5 Otros tipos de gráfico
| Gráfico | Qué hace | Para qué |
|---|---|---|
| **Heikin-Ashi** | Velas suavizadas | Filtrar tendencia |
| **Renko** | Ladrillos de tamaño fijo, sin tiempo | Tendencia limpia |
| **Kagi** | Líneas gruesas/finas por reversión | Cambios de tendencia |
| **Point & Figure** | X/O por cuadros y reversión | Objetivos por conteo |
| **Range/Tick/Volume bars** | Barras por tick, volumen o rango | Intradía más homogéneo |
| **Line/área** | Solo cierres | Estructura macro |

### 10.6 Reglas de lectura
1. **Ubicación:** en soporte/resistencia, nivel Fib, AVWAP o MA.
2. **Contexto:** tendencia previa (los patrones de reversión necesitan algo que revertir).
3. **Volumen:** ≥1,5× medio refuerza.
4. **Confirmación:** cierre de la vela siguiente más allá del patrón.
5. **Stop:** al otro lado del extremo de la vela/patrón.

---

## 11. Patrones de gráfico

| Patrón | Estructura | Confirmación | Objetivo medido |
|---|---|---|---|
| **Hombro-cabeza-hombro (HCH) / invertido** | 3 picos, el central más alto; línea de cuello | Ruptura cuello con volumen | Cabeza→cuello proyectada |
| **Doble/triple techo-suelo** | Ver §1.4 | Ruptura cuello | Altura del patrón |
| **Taza con asa (cup & handle)** | Base en U de 7–65 semanas, profundidad 12–33 % (más en mercados bajistas) + asa corta | Ruptura del pivote del asa (+volumen ≥ 40–50 %) | Altura de la taza |
| **Base plana (flat base)** | Consolidación ≤ 10–15 % durante ≥5 semanas | Ruptura del máximo | Continuación |
| **VCP (Minervini)** | 2–6 contracciones cada vez más pequeñas, volumen seco | Ruptura del pivote con volumen | Variable; stop corto |
| **High tight flag** | Impulso ≥ 100 % en ≤ 8 semanas y bandera <25 % | Ruptura | Segundo tramo |
| **Triángulos** | Ver §2 | Ruptura con volumen | Altura en el punto más ancho |
| **Rectángulo** | Rango | Ruptura | Altura |
| **Cuña** | Ver §2 | Ruptura contraria | Inicio de la cuña |
| **Diamante, broadening (megáfono)** | Expansión/contracción | Ruptura | Altura |
| **Isla de reversión** | Gap-aislamiento-gap | Segundo gap | Reversión |
| **Rounding top/bottom** | Curva | Ruptura | Altura |
| **Three drives** | 3 impulsos con extensiones Fib | Agotamiento | Retroceso 0,618 del patrón |
| **Doble fondo con spring** | W con barrido | Wyckoff | Rango |

**Regla de medición:** objetivo = altura del patrón proyectada desde la ruptura. Es una proyección heurística; valida el plan con R:R ≥ 2 según [04 §0](04-escenarios.md).

---

## 12. Indicadores y osciladores

### 12.1 Momentum / sobrecompra-sobreventa
| Indicador | Parámetros | Cómo marcarlo y leerlo |
|---|---|---|
| **RSI** | 14 (9/21 variantes) | Niveles 30/70 (rango), 40–80 (tendencia alcista), 20–60 (bajista). **Divergencias** y rupturas de línea de tendencia |
| **StochRSI** | 14,14,3,3 | Señales muy rápidas; mejor en rango |
| **Stochastic** | 14,3,3 | 20/80; cruces %K/%D |
| **MACD** | 12,26,9 | Cruce, histograma, divergencias, línea cero |
| **PPO** | MACD en % | Comparable entre activos |
| **CCI** | 20 | ±100 / ±200 |
| **Williams %R** | 14 | −20/−80 |
| **ROC / Momentum** | 10–12 | Aceleración |
| **TSI** | 25,13 | Momentum suavizado |
| **Awesome Oscillator** | 5/34 mediana | Cruce cero, platillo (saucer) |
| **Ultimate Oscillator** | 7/14/28 | Multi-marco |
| **Coppock, KST, Know Sure Thing** | Largo plazo | Suelos de mercado |
| **Connors RSI, RSI(2)** | RSI de 2 periodos | Reversión a la media a corto plazo |

### 12.2 Fuerza de tendencia
| Indicador | Lectura |
|---|---|
| **ADX (14) con +DI/−DI** | ADX >25 tendencia; <20 rango; DI cruces |
| **Aroon** | Tiempo desde máx/mín |
| **Vortex** | Dirección |
| **Elder-Ray (Bull/Bear Power)** | Fuerza compradora/vendedora vs EMA |
| **Supertrend (10,3)** | Sigue-tendencia con ATR |
| **Parabolic SAR** | Stop y reversión |
| **Chandelier Exit** | Stop por ATR desde máximo |
| **Ichimoku** | Ver abajo |
| **Linear regression slope / R²** | Calidad de la tendencia |
| **Choppiness Index** | >61 rango, <38 tendencia |
| **Hurst exponent** | >0,5 persistente, <0,5 reversión |

### 12.3 Volatilidad
| Indicador | Uso |
|---|---|
| **ATR (14)** | Tamaño de stop, stop = 1,5–3 ATR; dimensionar posición |
| **Bollinger (20,2)** | %B, ancho (bandwidth), squeeze, "walks the band" |
| **Keltner (20 EMA, 2 ATR)** | Canal por ATR; con Bollinger = *TTM Squeeze* |
| **Donchian (20/55)** | Máximo/mínimo n días; base del sistema Turtle |
| **Desviación típica / volatilidad histórica** | Régimen |
| **VIX, VVIX, MOVE, SKEW** | Volatilidad implícita de mercado |
| **Rango medio diario (ADR), ATR%** | Calibra stops y objetivos |
| **NR4 / NR7** | Rango más estrecho de 4/7 velas → expansión |

### 12.4 Ichimoku Kinko Hyo
Tenkan (9), Kijun (26), Senkou A/B (26 adelantadas, B de 52), Chikou (26 atrás), **nube** (kumo). Lecturas: precio sobre la nube = alcista; cruce Tenkan/Kijun; Chikou libre de precio; grosor de la nube = fuerza de S/R; *twist* de la nube = cambio.

### 12.5 Divergencias
| Tipo | Condición | Mensaje |
|---|---|---|
| **Regular alcista** | Precio LL, oscilador HL | Posible suelo |
| **Regular bajista** | Precio HH, oscilador LH | Posible techo |
| **Oculta alcista** | Precio HL, oscilador LL | Continuación alcista |
| **Oculta bajista** | Precio LH, oscilador HH | Continuación bajista |
| **Triple/Exagerada** | Tres picos o igualdad | Variantes |
Marca con líneas que unan los picos **en el precio y el oscilador**. Solo vale si el segundo extremo está en zona clave y hay confirmación.

### 12.6 Cuántos indicadores
Máximo **3** (uno de tendencia, uno de momentum, uno de volumen/volatilidad). Evita redundancia (RSI + Stoch + CCI = lo mismo).

---

## 13. Pivotes y niveles intradía

| Marca | Fórmula / definición | Aporta |
|---|---|---|
| **Pivote clásico** | P = (H+L+C)/3; R1 = 2P−L; S1 = 2P−H; R2 = P+(H−L); S2 = P−(H−L) | Referencia de día/semana |
| **Fibonacci pivots** | P ± 0,382, 0,618, 1,0 × (H−L) | Idem |
| **Camarilla** | Niveles ~ C ± (H−L)×1,1/12, /6, /4, /2 | Reversión (H3/L3) y ruptura (H4/L4) |
| **Woodie, DeMark** | Variantes con apertura | — |
| **PDH/PDL/PDC** | Máx/mín/cierre del día anterior | Niveles clave diarios |
| **PWH/PWL, PMH/PML** | Semana y mes anterior | Idem en marcos mayores |
| **Apertura diaria/semanal/mensual** | Open de cada marco | Sesgo (sobre/ bajo apertura) |
| **Overnight H/L (ONH/ONL)** | Extremos de la sesión extendida | Zonas de liquidez |
| **Opening Range (ORB)** | Rango de los primeros 5/15/30/60 min | Ruptura de rango |
| **Initial Balance** | Primera hora | Marca el día |
| **Gap de apertura** | Cierre previo vs apertura | Gap fill |
| **VWAP + bandas** | Ver §4 | Sesgo intradía |

---

## 14. Smart Money Concepts (SMC/ICT)

> Terminología popular entre traders retail; **la evidencia estadística es limitada**. Se incluye por completitud y porque marca zonas de liquidez que coinciden con S/R clásicos.

| Concepto | Definición | Marca |
|---|---|---|
| **BOS** Break of Structure | Cierre más allá del último swing a favor de la tendencia | Línea + etiqueta |
| **CHoCH / MSS** | Primera ruptura contra la tendencia previa | Línea + etiqueta |
| **Liquidity pools** | Máximos/mínimos iguales (*EQH/EQL*), PDH/PDL | Línea punteada |
| **Liquidity sweep / stop hunt** | Barrido de esos niveles con cierre de vuelta | Flecha |
| **Order Block (OB)** | Última vela contraria antes de un impulso fuerte | Rectángulo |
| **Breaker / Mitigation block** | OB fallido que cambia de rol | Rectángulo |
| **Fair Value Gap (FVG)/Imbalance** | Hueco entre mecha de vela 1 y mecha de vela 3 | Rectángulo |
| **Premium / Discount** | Mitad superior / inferior del rango (50 %) | Equilibrio 50 % |
| **OTE (Optimal Trade Entry)** | 0,62–0,79 de retroceso | Zona |
| **Killzones** | Ventanas horarias (Londres, NY apertura) | Sombreado horario |

---

## 15. Contexto de mercado

| Capa | Qué mirar | Aporta |
|---|---|---|
| **Fuerza relativa (RS Line)** | Precio activo / índice (o sector) | RS en máximos antes que el precio = líder |
| **Rank RS (IBD) / RSL** | Percentil de rendimiento 3–12 meses | Selección de líderes |
| **Sector / industria** | ETF sectorial vs SPX | Rotación |
| **Amplitud (breadth)** | % de valores sobre 50/200 DMA, A/D line, nuevos máximos/mínimos, McClellan, Zweig | Salud del mercado |
| **Índices** | SPX, NDX, Russell, DAX, IBEX, MSCI | Dirección global |
| **VIX / MOVE** | Volatilidad implícita | Riesgo (VIX >30 estrés) |
| **Tipos / curva** | US10Y, 2Y, curva 2s10s, TIPS | Liquidez/valoración |
| **Dólar (DXY)** | Fortaleza | Presión sobre activos de riesgo/materias primas |
| **Materias primas** | Petróleo, oro, cobre | Ciclo |
| **Crédito** | HYG/LQD, spreads HY | Estrés |
| **Sentimiento** | AAII, CNN Fear & Greed, put/call, posicionamiento COT | Extremos contrarios |
| **Estacionalidad** | Mes/día de semana/ciclo presidencial | Sesgo débil |
| **Liquidez** | Balance Fed, TGA, RRP | Marco macro (Druckenmiller) |

---

## 16. Capas de eventos y fundamentales

- **Earnings:** fecha futura y pasada, gap post-resultados, AVWAP desde el gap.
- **Dividendos, splits, recompras.**
- **Eventos macro:** FOMC, CPI, NFP, BCE, PIB; verticales con etiqueta.
- **Insiders y 13F:** compras/ventas relevantes.
- **Short interest, days-to-cover.**
- **Opciones:** *max pain*, OI por strike, vencimientos (opex) con producto, mercado, fecha y hora. El OI por strike es participación observable: **no** revela quién está largo o corto, así que no permite deducir la gamma de los *market makers* ni convierte un strike en "imán". Las **gamma walls/GEX** solo se marcan con datos de posicionamiento y supuestos declarados; si no los hay, "no disponible".
- **Valor intrínseco:** línea de DCF o múltiplos (PER objetivo) como referencia.
- **Rango de 52 semanas, ATH.**
- **Targets de analistas** (informativo; poco predictivo).

---

## 17. Multi-temporalidad

Metodología **top-down**: el marco mayor define el sesgo; el medio, la zona; el menor, el gatillo.

| Marco | Qué marcar | Cuántas marcas aprox. |
|---|---|---|
| **Mensual** | ATH/ATL, ciclos, Fib macro (log), suelos/techos históricos, MA 10/20, tendencia mayor | 4–8 |
| **Semanal** | Estructura, S/R mayores, 10/40 SMA (40 semanas ≈ 200 días), 200 SMA **semanal** (≈ 4 años, filtro plurianual), canal, VPVR de rango (solo con datos reales), Fib del swing mayor, patrones de base | 8–12 |
| **Diario** | Estructura, S/R, 10/21 EMA, 50/200 SMA, AVWAPs, Fib del swing actual, VPVR, patrones, gaps, earnings, RS | 12–20 |
| **4H** | Swings intermedios, FVG/OB si usas SMC, Fib de pullback | 6–12 |
| **1H** | Estructura de entrada, VWAP, niveles diarios, trendline | 6–10 |
| **15m / 5m** | Gatillo: ORB, VWAP, PDH/PDL, velas de entrada | 4–8 |
| **1m** | Solo ejecución (scalping); evita para análisis | 2–4 |

**Reglas multi-marco:**
1. Misma dirección en 3 marcos consecutivos = **alineación**. Es una regla de filtrado del proyecto; no hay aquí muestra que cuantifique una "mayor probabilidad".
2. Entrada en el marco menor **a favor** del mayor; en contra del mayor = *contratrend*, reducir tamaño.
3. Un nivel que aparece en 2+ marcos = **confluencia**; márcalo más grueso.
4. Etiqueta cada marca con su marco (`W`, `D`, `4H`).

---

## 18. Protocolo del gráfico ultra definido

Orden recomendado (de lo general a lo particular). Cada paso indica el nivel de análisis en que se aplica (N1/N2/N3 — ver [05](05-niveles-analisis.md)).

1. **Contexto** (N2, N3): índice, sector, VIX, RS.
2. **Marco mensual** (N3): ATH/ATL, ciclos, Fib macro, suelos y techos históricos.
3. **Marco semanal** (N2, N3): tendencia, S/R mayores, MAs semanales, patrones.
4. **Marco diario** (N1, N2, N3): estructura HH/HL, S/R, SMA 200 (N1) y resto de MAs/volumen (N2+), tendencia, velas de la última semana.
5. **Suelos:** históricos → antiguos → nuevos → HL/LL → dobles/triples. (N1: los relevantes y confirmados, máx. 12–15 elementos en total; N2: 4–6 zonas con toques; N3: todos los relevantes).
6. **Techos:** igual.
7. **Medias móviles** (N1: solo SMA 200; N2: + 50 SMA, 21 EMA y 10/40 semanal; N3: cinta y variantes).
8. **Volumen** (N1: sin interpretar; N2: barras + MA y OBV/CMF; N3: + AVWAP, RVOL y VPVR/POC/VAH/VAL **solo con datos precio-volumen reales**; si no, "no disponible").
9. **Fibonacci** (N1: 0 o 1; N2: 2–3; N3: 4–6 con clusters).
10. **Patrones y velas** (N2: patrones principales y velas de las zonas clave; N3: todos).
11. **Indicadores** (N1: ninguno aparte de la SMA 200; N2: RSI + MACD o ADX; N3: 3 con divergencias).
12. **Marcos menores de entrada** (N3).
13. **Eventos y fundamentales** (N2: próximos earnings/eventos; N3: todo).
14. **Escenarios y plan** (siempre, con la regla de precedencia de [05](05-niveles-analisis.md)): **N1** = una línea de escenario alternativo + invalidación (sin R:R preciso si no hay plan); **N2** = escenario principal y alternativo con niveles; **N3** = tres escenarios desarrollados. Cuando haya varios escenarios: mismo horizonte, evento de resolución (p. ej. primer cierre semanal más allá de X antes de una fecha) y condiciones mutuamente excluyentes; sin porcentajes salvo calibración. Si hay plan, R:R según [04 §0](04-escenarios.md).
15. **Limpieza:** elimina marcas que no respondan a una pregunta. Reglas de legibilidad: ≤ 25–30 elementos visibles por marco.

**Checklist de confluencia (0–10, checklist editorial sin calibración):** nivel estructural (+2), Fib (+1), MA/AVWAP (+1), POC/HVN real (+1), volumen (+1), vela de confirmación (+1), marco superior alineado (+1), divergencia (+1), ratio R:R ≥ 2 (+1). Sirve para no olvidar capas; **no** es una probabilidad ni una ventaja demostrada (suma señales correlacionadas y premia el R:R sin tasa de acierto). Umbral orientativo del proyecto: ≥ 7 para estudiar el setup; ≤ 4, descartarlo.

---

## 19. Qué marca cada uno de los 10 inversores

> Basado en su método publicado/atribuido (ver bio en [02](02-inversores.md)). Útil para saber *qué capas activar* cuando quieras ver el gráfico "con los ojos de" cada uno.
> **Trazabilidad (auditoría 15-dic-2026, hallazgo 32):** ninguna cifra de esta sección tiene todavía ficha de evidencia con fuente primaria y página. Por eso **todo parámetro numérico** (porcentajes de stop, descuentos, ratios, tamaños) se lee como **heurística de este proyecto inspirada en el estilo de esa persona**, no como su política auténtica, y queda **pendiente por evidencia**. No hay citas literales: todo es paráfrasis.

### 19.1 Jesse Livermore — Puntos pivotales y línea de menor resistencia
- **Puntos pivotales** (swing highs/lows en zonas de congestión): marca el **precio exacto de ruptura** y exige confirmación con volumen.
- **Línea de menor resistencia:** dirección de la tendencia; HH/HL o LH/LL.
- **Pirámide:** marca los niveles de añadir (cada ruptura mayor) y el stop subiendo.
- **Máximos de 52 semanas / ATH:** compra en rupturas de máximos, no en mínimos.
- **Zonas de congestión (bases):** rectángulos en los que "se acumula" la causa.
- **Volumen de ruptura** y **cinta (tape)**: velocidad de las operaciones; en gráficos modernos = volumen relativo y velas de impulso.
- **Stop mental** debajo del pivote (el "≈10 %" de versiones anteriores se retira por falta de fuente); **objetivo:** continuar mientras dure la tendencia.
- **Qué dibujar:** pivotes, bases, línea de tendencia principal, niveles de pirámide (1.ª entrada, 2.ª, 3.ª).

### 19.2 Richard Wyckoff — Fases y esfuerzo/resultado
- Rango de acumulación/distribución con **PS, SC, AR, ST, Spring, SOS, LPS, UT, UTAD, SOW** (ver §9).
- **Creek / Ice**, canales de tendencia (líneas de oferta y demanda).
- **Volumen** y **esfuerzo vs resultado**; **Point & Figure** para conteo de objetivos.
- **Fuerza relativa** del valor frente al mercado y a su sector (*Wave Chart*).
- **Qué dibujar:** rectángulo de rango + eventos etiquetados + objetivo de conteo + RS.

### 19.3 W.D. Gann — Tiempo y precio
- **Gann Fan** (1×1 como eje), **Square of 9**, retrocesos 50 %, 37,5 %, 62,5 %.
- **Ciclos temporales** (30/60/90/120/180/270/360 días o velas) y aniversarios de pivotes.
- **Swing chart** (3 velas) y reglas de reversión.
- **Cuadros de tiempo-precio** (Gann Box).
- **Qué dibujar:** ángulos desde mínimos/máximos importantes, divisiones del rango en octavos, líneas verticales de ciclos. Úsalo como capa secundaria.

### 19.4 Warren Buffett — Fundamental; el gráfico como contexto
- Casi **no usa gráfico técnico** para decidir. Marcas útiles al "estilo Buffett":
  - **Valor intrínseco** (línea de valor estimado) y **margen de seguridad** (heurística del proyecto: descuento ≥ 25–30 %; la cifra no es de Buffett).
  - **Mínimos de 52 semanas / caídas > 30 %** como oportunidades de revisar el negocio.
  - **Eventos:** earnings, recompra, dividendos, insiders.
  - **Largo plazo (mensual/semanal):** MA 200 semanal y tendencia de largo plazo para evitar comprar en sobrevaloración extrema.
  - **Rentabilidad de FCF / ROIC** en paneles inferiores (no son precio).
- **Qué dibujar:** gráfico semanal/mensual + línea de valor intrínseco + zona de compra (descuento) + eventos.

### 19.5 George Soros — Reflexividad y desequilibrios
- **Tendencia + desequilibrios:** divergencia entre precio y fundamentales/posicionamiento (*boom/bust*).
- **Ruptura de regímenes macro:** niveles de tipos de cambio, tipos de interés, curvas.
- **Sentimiento extremo** (COT, put/call) y **catalizadores** (eventos).
- **Tamaño por convicción:** marca el stop y la fase *"si es correcto, será grande"*.
- **Qué dibujar:** gráfico de precio + sobrevaloración (o infravaloración) vs fundamental + línea de ruptura de régimen + calendario de bancos centrales.

### 19.6 Paul Tudor Jones — 200 DMA y Elliott
- **Media móvil de 200 días** como línea divisoria (paráfrasis de su enfoque público: precaución con largos bajo la 200 días; no es una cita literal).
- **Ondas de Elliott**, **Fibonacci** y **Kondratiev/ciclos largos**.
- **Reglas de riesgo:** buscar R:R muy asimétricos (el "5:1" se le atribuye habitualmente; pendiente por evidencia), stop por pérdida de la estructura.
- **Qué dibujar:** 200 DMA, Elliott, Fib, soporte/resistencia mayor, calendario macro.

### 19.7 Stanley Druckenmiller — Liquidez y concentración
- **Liquidez/macro:** Fed, curva, crédito, DXY, balance bancos centrales.
- **Ruptura de tendencia** en índices/divisas/commodities; **MA 200** y **máximos relativos**.
- **Concentración:** el gráfico de la mejor idea con zona de entrada, stop y escalado.
- **Qué dibujar:** gráfico + panel macro (tipos, DXY) + estructura + niveles de ruptura + MA 50/200.

### 19.8 William O'Neil — CAN SLIM
- **Bases:** taza con asa, base plana, doble fondo, *high tight flag* (§11).
- **Pivotes de compra** y **volumen de ruptura +40–50 %**.
- **RS Line**, **RS rank**, **RS Rating**, **A/D rating**.
- **MAs:** 10 semanas (50 días) y 200 días; reglas de venta: −7/−8 % (regla difundida de CAN SLIM; página pendiente por evidencia) o cierre bajo la 50 con volumen; **venta en clímax** (alza vertical + volumen récord).
- **Qué dibujar:** base + pivote + stop −7 % + RS Line + MAs + volumen + *distribution days* del índice.

### 19.9 Mark Minervini — Trend Template, SEPA y VCP
- **Trend Template** (8 criterios, §3.2) con MAs 50/150/200.
- **VCP:** marca cada contracción (T1, T2, T3…) con % profundidad y volumen decreciente; **pivote** de ruptura.
- **Stop a 5–8 %** (o debajo de la última contracción), **ratio ≥ 3:1** (parámetros atribuidos habitualmente; pendiente por evidencia).
- **RS** alto y **base de ganancias** (EPS en aceleración) como capa fundamental.
- **Qué dibujar:** MAs, contracciones, pivote, stop, objetivo (R-múltiplos), RS.

### 19.10 Linda Raschke — Swing corto y reversión
- **MAs** 5/10/20/50 y **Holy Grail** (ADX>30 + pullback a la 20 EMA).
- **Turtle Soup** (falsa ruptura del máximo/mínimo de 20 días), **80-20** (reversión de apertura-cierre extremo), **Anti** (Stochastic 7-10-4 con rupturas), **momentum pinball** (RSI(3) en pullbacks).
- **Niveles diarios (pivotes, PDH/PDL)**; **bandas de volatilidad**; **gráficos de tick intradía**.
- **Qué dibujar:** Donchian 20, MAs, pivotes diarios, velas de rechazo, stop por ATR.

---

## 20. Errores típicos

1. Dibujar muchos niveles sin marcos: confusión.
2. Soportes "justos" sin zona: stops en el nivel.
3. Fibonacci reajustado a posteriori.
4. Medir "doble suelo" antes de la confirmación del cuello, o usar mínimos que aún no están confirmados como swing (mirar barras futuras).
5. Ignorar la escala log.
6. Buscar el nivel exacto en vez de zona.
7. Mezclar marcos sin jerarquía.
8. Cambiar indicador cada vez que falla.
9. Confundir confluencia con redundancia (EMA 21 + SMA 20 + Bollinger media = lo mismo).
10. Usar patrones de velas aislados.
11. Dibujar la historia con sesgo de retrospectiva: guarda la versión *previa* a la jugada y valora cuántas veces acierta de verdad (backtest/diario).
