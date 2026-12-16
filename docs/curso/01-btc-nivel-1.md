# Lección 1 · Bitcoin: análisis de nivel 1 (simple)

> Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente.

**Objetivo:** hacer un análisis simple completo de BTC y comprobar tu lectura contra las velas siguientes.

**Datos:** `data/snapshots/2026-12-14/BTC-USD_cotizado.csv.gz` (Yahoo Finance, diario). Último cierre: **15-dic** no está en la copia; la última barra es **14-dic-2026, cierre 45.696,64**. Para el resto de la lección, todo se refiere a esa fecha.

## Paso 1 · Antes de mirar el resultado: tu lectura

Responde por escrito antes de seguir:

1. ¿Está el precio por encima o por debajo de la media de 200 días?
2. ¿Qué pasó con el último máximo y el último mínimo?
3. ¿Qué te dice el RSI?

Solo después, compara con las cifras de abajo.

## Paso 2 · Cifras calculadas (con `tools/bct.py`)

| Indicador | Valor (14-dic-2026) | Lectura |
|---|---|---|
| Cierre | 45.696,64 | Cotizado |
| SMA50 | 63.643 | Precio 28 % por debajo |
| SMA200 | 69.563 | Precio 34 % por debajo |
| RSI(14) diario | 29,6 | Zona de sobreventa (<30), no es señal por sí sola |
| ATR(14) diario | 3.229 (7,1 %) | Volatilidad diaria alta: el stop tiene que ser más ancho que esto |

**Estructura (swings diarios, orden 5, confirmados con 5 barras posteriores):**

| Tipo | Fecha del extremo | Precio | Confirmado el |
|---|---|---|---|
| Máximo | 4-nov-2026 | 81.080 | 9-nov-2026 |
| Mínimo | 21-nov-2026 | 55.150 | 26-nov-2026 |
| Mínimo | 5-dic-2026 | **40.864** | 10-dic-2026 |

Máximo de cierre de los últimos 365 días: 96.929 (14-ene-2026). Mínimo de cierre de los últimos 90 días: 43.018 (5-dic-2026).

## Paso 3 · Análisis simple (formato del nivel 1)

```
Activo: BTC-USD | Marco: diario | Sesgo: BAJISTA
Tendencia: máximos y mínimos descendentes desde el máximo de enero;
           el último mínimo confirmado (40.864) es el más bajo de la serie de swings.
Soportes: 40.864 (confirmado, 5-dic) · 43.018 (mínimo de cierre 90 días)
Resistencias: 55.150 (confirmado, 21-nov) · 63.643 (SMA50)
MAs / Volumen / RSI: precio bajo SMA50 y SMA200 · RSI 29,6
Invalidación del sesgo bajista: cierre diario por encima de 55.150.
Escenario alternativo (una línea): rebote a 55.150 con cierre por encima y RSI
           saliendo de sobreventa; si eso pasa, el sesgo bajista queda en pausa.
Fuente y fecha: Yahoo Finance vía snapshot 2026-12-14; cierre 14-dic-2026.
Conclusión: el sesgo es bajista; el RSI en sobreventa no lo invalida.
Aviso: material educativo, no es asesoramiento financiero.
```

## Paso 4 · Por qué es así (lo que aprendes aquí)

- **Un mínimo "confirmado" no es un suelo asegurado.** El 5-dic es confirmado con orden 5, pero el precio sigue bajando después. Confirmado significa "no es el mínimo de su vecindario", no "ya no se perforará".
- **El RSI en sobreventa indica agotamiento a corto plazo, no reversión.** En tendencias fuertes puede quedarse bajo 30 durante semanas.
- **El ATR decide el stop, no tu deseo.** Con ATR de 3.229, un stop de 1.000 dólares está dentro del ruido normal.

## Paso 5 · Comprobación (hazla después, no antes)

Mira las velas posteriores al 14-dic (cuando tengas datos nuevos) y responde:

1. ¿El precio cerró por encima de 55.150? Si sí, tu escenario alternativo se activó.
2. ¿Perforó 40.864? Si sí, tu soporte confirmado dejó de serlo.
3. ¿Qué pasó con el RSI? ¿Se quedó bajo 30 o salió?

Anota el resultado aunque no te guste.

## Ejercicio para casa

Repite el mismo análisis con el mínimo de cierre de 90 días (43.018) en lugar del mínimo confirmado (40.864). ¿Cambia el sesgo? ¿Cambia la invalidación? Escribe la diferencia en una frase.
