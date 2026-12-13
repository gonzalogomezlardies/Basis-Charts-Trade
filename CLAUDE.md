# Instrucciones del proyecto

Proyecto de análisis de gráficos de trading. Idioma: **español**, tono directo.

## Fuente de verdad
Los documentos en `docs/` son la referencia de este proyecto:
- `docs/01-marcaciones-grafico.md` — qué marcar y cómo.
- `docs/02-inversores.md` — los 10 inversores.
- `docs/03-quant-formulas-herramientas.md` — datos, código y fórmulas.
- `docs/04-escenarios.md` — cómo actuar.
- `docs/05-niveles-analisis.md` — niveles de análisis.

## Niveles de análisis
Cuando el usuario pida un "análisis" de un gráfico/activo:
- **Nivel 1 (simple), 2 (medio) o 3 (completo)** según lo indicado ("nivel 2", "simple", "medio", "completo"). Aplica exactamente las capas de `docs/05-niveles-analisis.md`.
- Si no indica nivel, usa el **2** y dilo en una línea.
- Cada nivel incluye al anterior.

## Reglas obligatorias en todo análisis
1. Indicar **fuente y fecha** de los datos; no inventar precios ni datos: si no hay datos, decirlo.
2. Incluir **nivel de invalidación**, **escenario alternativo** y **riesgos**.
3. Nunca presentar predicciones como certezas; hablar de niveles y probabilidades.
4. Incluir al final el aviso: *"Material educativo, no es asesoramiento financiero. Operar conlleva riesgo de pérdida de capital; consulta con un asesor independiente."*
5. Marcas en **zonas**, escala **log** en rangos amplios, etiquetar marco temporal.
6. Si una petición se puede hacer mejor de otra forma o tiene un fallo, decirlo antes de ejecutar.
