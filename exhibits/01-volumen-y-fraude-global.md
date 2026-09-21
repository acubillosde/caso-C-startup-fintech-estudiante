# Exhibit 1 — Volumen y tasa de fraude global (lo que ven los inversionistas en el data room)

Fuente: `datasets-sinteticos/fraude-fintech/fraude_fintech.csv`
(169,970 transacciones, 14 días de historia, marzo de 2024). Cifras
calculadas directamente sobre el CSV.

## Volumen diario (14 días)

| Fecha | Transacciones |
|---|---:|
| 2024-03-01 | 12,272 |
| 2024-03-02 | 12,288 |
| 2024-03-03 | 12,184 |
| 2024-03-04 | 12,275 |
| 2024-03-05 | 12,131 |
| 2024-03-06 | 11,969 |
| 2024-03-07 | 12,056 |
| 2024-03-08 | 12,097 |
| 2024-03-09 | 12,102 |
| 2024-03-10 | 12,188 |
| 2024-03-11 | 12,158 |
| 2024-03-12 | 12,094 |
| 2024-03-13 | 12,320 |
| 2024-03-14 | 11,836 |

**Promedio: ~12,141 transacciones/día — un volumen ya demasiado alto
para revisión manual transacción por transacción.**

## Fraude global

| Métrica | Valor |
|---|---:|
| Transacciones totales | 169,970 |
| Transacciones fraudulentas | 870 |
| Tasa de fraude global | **0.51%** |
| Fraudes promedio por día | ~62 |

## Lectura para el caso

- El volumen es estable día a día (11,836–12,320) — no hay picos
  estacionales como en retail. La pregunta de los inversionistas no es
  "¿pueden manejar un pico?", es "¿pueden manejar *este* volumen de
  forma sostenible, todos los días, sin que el equipo de revisión
  manual sea el cuello de botella real del crecimiento?"
- Con ~62 fraudes/día mezclados entre ~12,141 transacciones legítimas,
  ningún analista humano puede revisar el 100% del volumen — la
  operación manual actual, por diseño, solo puede mirar una fracción
  filtrada por reglas básicas (ver Exhibit 4 para qué tan bien
  funcionan esas reglas).
