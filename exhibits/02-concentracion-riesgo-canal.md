# Exhibit 2 — Dónde se concentra el riesgo: el argumento para la Estrategia C

Fuente: `fraude_fintech.csv`. Esta es la evidencia detrás de "atacar
primero el cuello de botella de mayor riesgo" en vez de automatizar
todo por igual.

## Fraude por `canal`

| Canal | % del volumen total | Tasa de fraude | % del fraude total |
|---|---:|---:|---:|
| `app_movil` | 45.1% | 0.45% | 39.7% |
| `web` | 29.9% | 0.42% | 24.5% |
| `pos_fisico` | 18.1% | 0.56% | 19.7% |
| **`api_terceros`** | **6.9%** | **1.20%** | **16.2%** |

`api_terceros` es apenas el 6.9% del volumen, pero concentra el 16.2%
de todo el fraude — una tasa **2.3 veces mayor** que el promedio
general.

## Fraude por `pais_distinto_residencia`

| ¿Transacción en país distinto al de residencia? | Tasa de fraude | N |
|---|---:|---:|
| No (mismo país, 94.1% del volumen) | 0.40% | 159,980 |
| **Sí (5.9% del volumen)** | **2.30%** | 9,990 |

## Combinación: `api_terceros` + transacción transfronteriza

| Segmento | Tasa de fraude | N |
|---|---:|---:|
| `api_terceros`, mismo país | 1.13% | 11,075 |
| **`api_terceros`, país distinto** | **2.32%** | 689 |

## `es_cuenta_riesgo` (variable "oráculo" — no usar como feature de
entrada de un modelo real)

| `es_cuenta_riesgo` | Tasa de fraude | N |
|---|---:|---:|
| No (96.7% de las cuentas) | 0.33% | 164,418 |
| Sí (3.3% de las cuentas) | 5.91% | 5,552 |

**Advertencia de diseño:** `es_cuenta_riesgo` se usó para *generar*
el fraude sintético — en un sistema real esta señal no existiría de
forma tan directa. Es la variable "trampa" del dataset: cualquier
modelo que la use como feature de entrada va a mostrar un desempeño
irreal en el análisis offline y va a fallar en producción (fuga de
información / *data leakage*, ver Sprint 2 del plan analítico).

## Lectura para el caso

`api_terceros` es, con evidencia, el cuello de botella de mayor riesgo:
concentra proporcionalmente más del doble de fraude que su peso en el
volumen, y ese riesgo se agrava más todavía cuando se combina con una
transacción transfronteriza. Es exactamente el segmento que la
Estrategia C propondría automatizar primero, antes que invertir el
mismo esfuerzo en canales de menor riesgo relativo como `web` o
`pos_fisico`.
