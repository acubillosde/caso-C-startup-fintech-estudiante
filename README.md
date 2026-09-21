# NimbusPay (caso-C-startup-fintech) — progresión de madurez MLOps

## Ramas (acumulativas -- cada una nace de la anterior)

- `nivel-0-manual` -- notebook único, sin ninguna herramienta de MLOps.
- `nivel-1-semiautomatizado` -- proyecto modular + MLflow + DVC.
- `nivel-2-cicd` -- + orquestación con Airflow y tests automatizados.
- `nivel-3-gobernanza` -- + monitoreo de drift y explicabilidad.

Compara cualquier par con `git diff <rama-A> <rama-B>` para ver exactamente qué cambia al subir de nivel.

## Nivel 3 — Gobernanza total (agregado sobre Nivel 2)

Se agregaron dos piezas de gobernanza continua:

- `src/fintech/monitoring/drift.py` -- envuelve Evidently AI (`DataDriftPreset`) para vigilar si las transacciones del canal `api_terceros` cambian de distribución entre la primera y la segunda mitad de la ventana. `cli.py monitorear-drift` vuelve a estar disponible (estaba recortado en los niveles 1 y 2).
- `src/fintech/monitoring/explicabilidad.py` -- reporte SHAP (`TreeExplainer` sobre el `RandomForestClassifier`) con los factores globales y las "tres razones" de las transacciones de mayor riesgo. El caso descansa en analistas que revisan a mano lo que el modelo marca: esto les da un punto de partida, no una decisión tomada.

Juntos responden las dos preguntas de gobernanza: ¿cambiaron los datos que llegan? y ¿por qué el modelo vigente puntúa así?

> **Nota de extracción:** este repo asume `curso-mlops` e `infra-curso-mlops` clonados como hermanos (mismo directorio padre) -- ver sus propios READMEs para el detalle de cada dependencia externa (`datasets-sinteticos/`, el stack de Postgres/Airflow/MLflow).
