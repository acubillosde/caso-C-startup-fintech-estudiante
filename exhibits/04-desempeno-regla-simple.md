# Exhibit 4 — Qué tan bien funciona una regla manual simple (el techo de la Estrategia A)

Fuente: `fraude_fintech.csv`. Se evaluó la regla más obvia que un
equipo de operaciones manual definiría sin apoyo de un modelo: marcar
como sospechosa cualquier transacción con `monto` por encima del
percentil 95 (**USD 183.55**) **y** `pais_distinto_residencia == 1`.

## Resultado de la regla

| Métrica | Valor |
|---|---:|
| Transacciones marcadas por la regla | 483 |
| De esas, verdaderos fraudes | 9 |
| **Precisión de la regla** | **1.9%** |
| **Recall sobre el total de fraude (870 casos)** | **1.0%** |

## Lectura para el caso

Una regla simple, del tipo que cualquier equipo de operaciones podría
escribir a mano en un día, captura apenas **1 de cada 100 fraudes
reales**, y de cada transacción que marca, **98 de cada 100 son
falsos positivos**. Esto no es un fallo de que el equipo haya elegido
mal el umbral — es evidencia de que el fraude en este negocio no se
explica por una sola variable obvia (monto alto + país distinto), sino
por combinaciones más sutiles (canal, hora, antigüedad, patrón de
cuenta) que una regla de dos condiciones no puede capturar.

**Esto es exactamente el argumento cuantitativo que un inversionista de
Serie A va a pedir para cuestionar si "seguir operando de forma manual
con alertas básicas" (Estrategia A) es una posición defendible a
medida que el volumen crece** — y, en sentido contrario, también es el
argumento para no prometer que "automatizar todo ahora" (Estrategia B)
resuelve el problema de un salto: el patrón de riesgo real está
concentrado en un segmento específico (Exhibit 2), no distribuido de
forma pareja que un solo modelo genérico resuelva de inmediato en
todos los canales por igual.
