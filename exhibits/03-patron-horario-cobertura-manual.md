# Exhibit 3 — Patrón horario: la madrugada que nadie está revisando

Fuente: `fraude_fintech.csv`, hora extraída de `timestamp`.

## Volumen y tasa de fraude por franja horaria

| Franja | % del volumen | Tasa de fraude | Fraudes en la franja |
|---|---:|---:|---:|
| Madrugada (00:00–05:59) | 4.1% | **1.34%** | 94 |
| Resto del día (06:00–23:59) | 95.9% | 0.48% | 776 |

La franja de madrugada tiene **menos del 5% del volumen** pero una tasa
de fraude **casi 3 veces mayor** que el resto del día.

## Detalle por hora

| Hora | Transacciones | Tasa de fraude |
|---|---:|---:|
| 00h | 1,896 | 1.37% |
| 01h | 1,127 | 1.33% |
| 02h | 735 | 1.50% |
| 03h | 815 | **2.45%** |
| 04h | 902 | 1.66% |
| 05h | 1,565 | 0.45% |
| 06h–23h (rango típico) | ~9,200–13,100/h | 0.40%–0.60% |

## Lectura para el caso

Un equipo de revisión manual que trabaja en horario de oficina (o
incluso con turnos extendidos pero concentrados en horas de mayor
volumen) está, por diseño, mirando menos la franja donde el fraude es
proporcionalmente más frecuente. Esto no es un problema de que "el
equipo trabaje mal" — es una limitación estructural de cualquier
operación 100% manual (Estrategia A): la cobertura humana nunca es
pareja las 24 horas, y el fraude no respeta ese horario. Es uno de los
argumentos centrales para automatizar al menos la detección en tiempo
real, aunque la decisión final (bloquear vs. escalar) siga
requiriendo criterio humano en los casos ambiguos.
