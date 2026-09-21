# NimbusPay — Una historia de milisegundos, sospecha y confianza rota

Caso narrativo extendido con dinámicas organizacionales y decisiones basadas en datos

*Caso C del curso · Sector: fintech / pagos, startup en ronda de inversión Serie A*

> **Exhibits de este caso:** las cifras del Acto II y del plan analítico
> están extraídas directamente de
> `datasets-sinteticos/fraude-fintech/fraude_fintech.csv` y documentadas
> en `exhibits/01-volumen-y-fraude-global.md`,
> `exhibits/02-concentracion-riesgo-canal.md`,
> `exhibits/03-patron-horario-cobertura-manual.md` y
> `exhibits/04-desempeno-regla-simple.md`.

---

## Acto I — El origen: una promesa

Daniela Rey dejó su puesto de gerente de riesgo en un banco digital
para fundar NimbusPay, convencida de que las fintechs pequeñas de la
región no necesitaban resignarse a comprarle su infraestructura de
pagos a un jugador grande. Sebastián Ochoa, su CTO, la acompañó desde
el primer prototipo: había pasado años construyendo integraciones de
pago y sabía exactamente dónde solían romperse. NimbusPay abrió su API
de pagos en 2023 con una promesa modesta pero concreta: *«Integramos en
días lo que a otros les toma meses, y revisamos cada transacción
sospechosa con el mismo cuidado que un banco — sin la burocracia de
uno»*.

En el primer año, con volumen bajo, dos analistas revisando manualmente
las transacciones marcadas por reglas simples fue suficiente. Para la
ronda de Serie A, con el volumen ya rondando 12,000 transacciones
diarias (Exhibit 1) y varios comercios de tamaño mediano integrados vía
`api_terceros`, la pregunta que empezaron a hacer los fondos era
distinta: «Su producto funciona. ¿Pero escala la forma en que detectan
fraude, o escala solo mientras nadie les mande un volumen que su equipo
no pueda mirar a mano?»

### Escena 1 — El correo que detona el trimestre

**Asunto: «Due diligence Serie A — necesitamos evidencia de que la
detección de fraude escala antes del comité de inversión del día 20»**

El correo lo mandó Laura Peña, socia del fondo que lideraba la ronda,
con copia a Daniela y Sebastián. Dos semanas antes, un comercio nuevo
integrado vía `api_terceros` había traído un pico de transacciones
nocturnas que el equipo de dos analistas, trabajando en horario de
oficina, revisó al día siguiente — para entonces, varias ya habían
liquidado. «Necesitamos ver que este proceso no depende de que dos
personas se mantengan despiertas», escribió Laura. Daniela llamó a
Sebastián esa misma tarde. «Tenemos hasta el día 20. ¿Qué le muestro al
comité?». Sebastián no prometió una solución mágica: «Puedo mostrar
dónde se concentra el riesgo real con los datos que ya tenemos. Lo que
no puedo prometer es que automatizamos todo en dos semanas sin quemar
el runway que necesitamos para llegar a cerrar la ronda».

## Acto II — El tablero político: métricas, egos y realidades

Sala de NimbusPay, jueves 8:00 a.m., doce días antes del comité de
inversión. Daniela a la cabeza. A un lado, Sebastián y el único
ingeniero de datos del equipo; al otro, Camilo Vera, Head of Growth,
ansioso por cerrar dos integraciones nuevas de `api_terceros` antes de
fin de mes; al fondo, la controller de finanzas, con la proyección de
runway actualizada esa mañana.

El tablero —reproducido en `exhibits/01-volumen-y-fraude-global.md` y
`exhibits/02-concentracion-riesgo-canal.md`— mostraba: ~12,141
transacciones/día, con una tasa de fraude global de apenas 0.51% pero
imposible de revisar 100% a mano; el canal `api_terceros`, apenas 6.9%
del volumen, concentrando 16.2% de todo el fraude — más del doble de
su peso relativo; y una regla simple de "monto alto + país distinto"
capturando solo el 1% del fraude real con 98% de falsos positivos
(Exhibit 4).

— «Necesitamos cerrar las dos integraciones nuevas de `api_terceros`
antes de fin de mes, la ronda depende de mostrar crecimiento», dijo
Camilo. — «Y yo necesito que alguien entienda que cada integración
nueva de `api_terceros` sin control es exactamente el canal donde ya
sabemos que se concentra el riesgo», respondió Sebastián. La controller
cerró la ronda: «Con el runway actual, tenemos siete meses. Cualquier
cosa que propongamos hoy tiene que caber en ese reloj, no en el ideal
de alguien». Daniela zanjó: «Decisión mañana. Y lo que le mostremos al
comité el día 20 tiene que ser creíble sin ser una apuesta de todo el
capital que nos queda».

### Competidores (y por qué duelen)

**GuardRail** — proveedor de reglas de fraude ya establecido, con
planes desde "básico" hasta "enterprise". Le duele a NimbusPay porque
un inversionista puede preguntar: «¿por qué no simplemente contratan
esto en vez de construir su propio motor?» — la respuesta de NimbusPay
tiene que ser mejor que "porque queremos controlarlo nosotros".

**FraudNet AI** — startup de la misma ronda de financiamiento, con un
modelo de grafos de transacciones ya en producción y una narrativa de
"machine learning de punta" que le gusta a los mismos fondos que
evalúan a NimbusPay. Le duele porque compite literalmente por el mismo
cheque de inversión, con una historia técnica más vistosa aunque no
necesariamente más sólida.

**PayNet Shield** — la red de pagos con la que NimbusPay procesa
transacciones ofrece su propio scoring de fraude incluido gratis. Le
duele porque un inversionista escéptico puede preguntar por qué
NimbusPay necesita construir esto en vez de usar lo que ya viene
"incluido" — la respuesta otra vez tiene que ser sobre control y
especificidad, no sobre "tener un modelo" en abstracto.

NimbusPay no podía competir en presupuesto de I+D con FraudNet AI ni en
distribución con PayNet Shield, pero sí en **evidencia concreta de que
sabe exactamente dónde está su riesgo** — si lograba convertir el
Exhibit 2 en el argumento central frente al comité, en vez de una
promesa de automatización total sin fecha.

## Acto III — Dos caminos, dos roles (el estudiante decide)

Este caso te invita a vivir la historia desde dos perspectivas
simultáneas que chocan y se complementan.

**Rol A — CEO / Fundadora (Daniela):** debes presentar al comité de
inversión evidencia creíble de que la detección de fraude escala,
proteger el runway de siete meses mientras se decide cualquier
inversión en automatización, y decidir qué tanto delegar en un sistema
automatizado sin perder el control que hoy tiene el equipo manual.

**Rol B — CTO (Sebastián):** debes construir, en dos sprints, evidencia
cuantitativa de dónde se concentra el riesgo real, evitar usar
`es_cuenta_riesgo` como si fuera una señal legítima disponible en
producción, diseñar la automatización para el segmento de mayor riesgo
primero en vez de para todo el volumen a la vez, y hacerlo dentro de un
presupuesto de cómputo e ingeniería que el runway pueda sostener.

### La fricción sana (y necesaria) entre CEO y CTO

Camilo (Growth) quiere cerrar integraciones nuevas de `api_terceros`
porque eso es lo que muestra crecimiento al comité — exactamente el
canal donde el riesgo ya está concentrado. Sebastián quiere frenar ese
ritmo de integración hasta tener control automatizado del canal. La
controller de finanzas pesa en esta fricción tanto como cualquier otro
actor: cualquier estrategia que no quepa en siete meses de runway no es
una opción real, sin importar qué tan buena sea técnicamente. Legal
aparece de forma ligera en esta etapa —su interés es que cualquier
bloqueo automático de transacciones cumpla con los términos de servicio
ya firmados con los comercios—, pero no tiene el peso que tendría en
una fintech ya regulada como banco. El comité de inversión quiere una
frase simple: *«¿Cómo saben que esto no se les va a salir de las
manos cuando dupliquen el volumen?»*

## Acto IV — El patrón también tiene memoria: contexto y sesgo

El historial de revisión manual de NimbusPay contaba una historia que
nadie había hecho explícita hasta el Exhibit 3: la franja de madrugada
(00:00–06:00) tenía menos del 5% del volumen, pero una tasa de fraude
casi tres veces mayor que el resto del día — y era, precisamente, la
franja donde la cobertura de dos analistas en horario de oficina era
más débil. No era un sesgo del modelo, todavía no existía un modelo:
era un **sesgo operativo heredado de cómo se organizó el trabajo
humano**, y cualquier automatización que se construyera copiando "a
qué transacciones el equipo ya prestaba atención" iba a heredar
exactamente el mismo punto ciego. De forma similar, el canal
`api_terceros` —el de mayor riesgo relativo— era también el más nuevo
y el que el equipo entendía menos, porque Growth lo había integrado más
rápido de lo que Datos había podido estudiarlo.

«Automaticemos con evidencia, sí», dijo Daniela en el cierre del Acto
II, ya solo con Sebastián en la sala. «Pero si el sistema nuevo solo
aprende a mirar donde ya mirábamos, vamos a automatizar el mismo punto
ciego que ya tenemos — con la diferencia de que ahora parecerá que
"la tecnología ya lo resolvió"».

## Acto V — Tres estrategias y sus consecuencias internas

El memo de alternativas, con copia a la controller para su revisión de
runway, llegó el día antes del comité. Elegir no era solo un ejercicio
técnico: tocaba cuánto capital comprometer, y qué tan rápido Growth
podía seguir integrando comercios nuevos.

**A) Mantener operación manual con alertas básicas**
Seguir con reglas simples (monto, país, categoría) filtrando qué revisa
el equipo de dos analistas, sin inversión adicional en automatización.
*Entrega:* costo cero adicional, statu quo operativo.
*Implicación organizacional:* el Exhibit 4 ya muestra el techo de esta
opción — 1% de recall real sobre el fraude total — y no resuelve el
punto ciego de cobertura nocturna del Exhibit 3. Es difícil de
defender ante el comité como evidencia de que el proceso escala.

**B) Invertir todo el capital disponible en automatización completa
ahora**
Construir de una vez un sistema de detección en tiempo real para todos
los canales, con el equipo de ingeniería completo dedicado varios
meses.
*Entrega:* si funciona, cobertura automatizada total desde el primer
lanzamiento.
*Implicación organizacional:* consume una parte crítica del runway de
siete meses antes de validar que el enfoque funciona con datos reales
de producción; si el primer intento no da los resultados esperados, no
queda margen para corregir antes de la siguiente ronda o de quedarse
sin caja.

**C) Automatización incremental priorizando el cuello de botella de
mayor riesgo primero**
Construir primero un sistema de detección específico para el canal
`api_terceros` (6.9% del volumen, 16.2% del fraude — Exhibit 2),
incluyendo cobertura explícita de la franja horaria de madrugada
(Exhibit 3), y expandir a otros canales solo si el resultado lo
justifica.
*Entrega:* reducción medible del riesgo concentrado, con una inversión
acotada y evidencia temprana que mostrar al comité de inversión.
*Implicación organizacional:* exige que Growth acepte una pausa o
control adicional en la velocidad de integración de comercios vía
`api_terceros` mientras se construye el sistema — una negociación
interna, no solo una decisión técnica.

## Dinámicas organizacionales: roles, incentivos y RACI

El boceto acordado para los 90 días antes de la siguiente revisión con
el fondo:

| Rol | Dueño de qué |
|---|---|
| Daniela — CEO / Fundadora | Dueña del resultado ante inversionistas: evidencia de escalabilidad y uso del runway. |
| Sebastián — CTO | Dueño del método: dónde se automatiza primero, prevención de leakage, presupuesto de ingeniería. |
| Camilo — Head of Growth | Dueño del ritmo de integración de comercios nuevos, especialmente vía `api_terceros`. |
| Controller de Finanzas | Dueña del runway y de que cualquier estrategia quepa en el capital disponible. |
| Legal (parcial, en esta etapa) | Dueño de que el bloqueo automático de transacciones respete los términos ya firmados con comercios. |

**RACI del piloto (resumen):**

| Actividad | Responsable (R) | Aprobador (A) | Consultado (C) | Informado (I) |
|---|---|---|---|---|
| Recomendar estrategia A/B/C | Sebastián (CTO) | Daniela (CEO) | Controller, Camilo | Legal |
| Definir qué canal se automatiza primero | Sebastián | Daniela | Camilo | Controller |
| Pausar o limitar ritmo de integración de `api_terceros` | Camilo (Growth) | Daniela | Sebastián | Controller |
| Monitoreo y expansión a otros canales | Sebastián | Daniela | Controller | Camilo |

A diferencia de una fintech ya regulada, aquí la Controller de Finanzas
pesa en el RACI casi tanto como el CTO — en una startup con runway
limitado, ninguna estrategia técnica es evaluable sin su aprobación de
que cabe en el capital disponible.

## Cultura: seguridad psicológica y revisión semanal de incidentes

Daniela impuso una regla desde el incidente que detonó el correo de
Laura: *«El incidente de `api_terceros` no se revisa para señalar a
los dos analistas que no vieron la transacción de madrugada — se
revisa para decidir, esta semana, si necesitamos cobertura distinta,
no la próxima vez que un fondo nos lo pregunte»*. NimbusPay instauró
una **revisión semanal de incidentes de fraude**, de 30 minutos, entre
Sebastián, Camilo y Daniela — cadencia corta, acorde al tamaño del
equipo, sin la formalidad de un comité mensual que una startup en
Serie A todavía no necesita.

## Microescenas: correos, chats y notas internas

— **Correo de la Controller de Finanzas:** «Con el runway actual de
siete meses, cualquier estrategia que comprometa más de 15% del
presupuesto de ingeniería en un solo trimestre necesita mi aprobación
explícita antes de comprometerse con el comité de inversión».

— **Chat de Camilo (Growth):** «Tengo dos comercios nuevos de
`api_terceros` listos para integrar esta semana. Si vamos a pausar
eso, necesito saberlo hoy, no después de que ya les prometí fecha».

— **Nota de Sebastián (CTO), a modo de recordatorio interno:**
«`es_cuenta_riesgo` no puede ser una feature del modelo — es la
variable que usamos para generar el fraude en el dataset de prueba, no
algo que sabríamos de antemano en producción. Si el modelo la usa, el
desempeño que le mostremos al comité va a ser una ilusión».

— **Mensaje de Laura (inversionista), tras la primera muestra de
resultados:** «Esto es justo lo que necesitábamos ver: no una promesa
de "IA total", sino evidencia de que saben exactamente dónde está
concentrado el riesgo y qué van a hacer primero con el capital que les
demos».

## Plan analítico técnico (rol de CTO/Datos): dos sprints

**Sprint 1 (2 semanas): diagnóstico cuantitativo del riesgo concentrado**
- *EDA:* volumen diario y tasa de fraude global (Exhibit 1); fraude por
  `canal`, `pais_distinto_residencia` y su combinación (Exhibit 2);
  patrón horario de fraude, con foco en la franja de madrugada
  (Exhibit 3).
- *Baseline de referencia:* medir el desempeño real de la regla manual
  actual (monto alto + país distinto) para tener una línea base
  cuantificada, no solo intuida (Exhibit 4: 1% de recall, 1.9% de
  precisión).
- *Métricas:* PR-AUC y recall a un FPR fijo (nunca accuracy, dado el
  desbalance de ~0.5% de fraude).
- *Entrega:* documento de una página para el comité de inversión con
  el Exhibit 2 como evidencia central de "sabemos dónde está el
  riesgo", listo antes del día 20.

**Sprint 2 (3 semanas): primer sistema automatizado, acotado al canal
de mayor riesgo**
- *Modelo:* clasificador de baja latencia entrenado y desplegado
  **solo para transacciones del canal `api_terceros`** (Estrategia C),
  usando `monto`, `pais_distinto_residencia`, hora del día y categoría
  de comercio como features.
- *Política anti-leakage:* `es_cuenta_riesgo` es la variable "oráculo"
  usada para generar el fraude sintético (Exhibit 2) — no debe usarse
  como feature de entrada; el modelo debe aprender de señales
  observables en el momento de la transacción.
- *Cobertura de cobertura horaria:* validar explícitamente que el
  modelo mejora la detección en la franja de madrugada (Exhibit 3), no
  solo el promedio agregado.
- *Presupuesto de latencia e infraestructura:* diseñado para el
  presupuesto de ingeniería aprobado por la Controller, no para la
  arquitectura ideal sin restricción de runway.
- *Entrega:* tablero técnico (PR-AUC, recall a FPR fijo, desempeño por
  franja horaria) + runbook de expansión a otros canales condicionado a
  resultados, para la siguiente revisión con el fondo.

## Tu decisión (doble): negocio y técnica

**Como CEO / Fundadora:** elige la estrategia A/B/C, decide si pausar o
limitar el ritmo de integración de comercios nuevos vía `api_terceros`
mientras se construye el sistema, y redacta el mensaje que se presenta
al comité de inversión el día 20 mostrando evidencia, no solo promesas.

**Como CTO:** selecciona qué canal automatizar primero según la
evidencia del Sprint 1, fija el nivel de recall mínimo aceptable a un
FPR objetivo para el canal `api_terceros`, y define el criterio
explícito para decidir cuándo expandir la automatización a los demás
canales.

## Epílogo — dos futuros probables

**A) Convergencia:** el sistema acotado a `api_terceros` reduce el
fraude concentrado en ese canal sin comprometer más del presupuesto
aprobado por la Controller; el comité de inversión aprueba la Serie A
citando el Exhibit 2 como el momento en que NimbusPay demostró que
entendía su propio riesgo mejor que sus competidores; Camilo retoma el
ritmo de integración de comercios con un proceso de onboarding que
incluye revisión de riesgo desde el día uno.

**B) Disonancia:** el equipo invierte en la Estrategia B (automatización
completa) antes del comité, consumiendo casi la mitad del runway
proyectado en dos meses — pero el primer modelo, entrenado sin
suficiente cuidado sobre `es_cuenta_riesgo`, muestra un desempeño
excelente en pruebas offline y decepcionante en producción real
(fuga de información). El comité de inversión pospone la decisión y
pide una segunda evidencia con runway ya más ajustado. Se activa la
Estrategia C con el capital restante, enfocada exclusivamente en
`api_terceros`, y se redefine el RACI para que la Controller apruebe
cualquier alcance de automatización antes de comprometerse con una
fecha frente a un inversionista.

## Material para clase (trabajo en equipo)

**Equipo 1 (CEO/Fundraising):** redacta el mensaje que Daniela presenta
al comité de inversión el día 20, usando el Exhibit 2 como evidencia
central.

**Equipo 2 (CTO/Datos):** presenta el diagnóstico de concentración de
riesgo (Exhibits 2 y 3) y el desempeño del sistema acotado a
`api_terceros` frente al baseline de reglas (Exhibit 4).

**Equipo 3 (Finanzas/Runway):** construye la sensibilidad de runway
frente a las tres estrategias (A: costo cero, B: inversión total, C:
incremental) a lo largo de los siete meses disponibles.

**Equipo 4 (Growth/Legal):** define el proceso de onboarding de nuevos
comercios `api_terceros` que incorpore evaluación de riesgo desde el
inicio, y revisa que cualquier bloqueo automático respete los términos
de servicio vigentes.

## Guía de evaluación

1. Coherencia entre la decisión de negocio (estrategia elegida, ritmo
   de integración de `api_terceros`) y la evidencia técnica que la
   respalda, citando los exhibits correspondientes.
2. Manejo del riesgo (leakage de `es_cuenta_riesgo`, punto ciego
   operativo de cobertura horaria) y realismo del presupuesto frente al
   runway disponible.
3. Diseño del piloto: métricas (PR-AUC, recall a FPR fijo), alcance
   acotado al segmento de mayor riesgo, y criterio explícito de cuándo
   expandir.
4. Narrativa: ¿la evidencia presentada convencería a un inversionista
   de que la detección de fraude escala, sin prometer más de lo que el
   capital disponible permite construir?
