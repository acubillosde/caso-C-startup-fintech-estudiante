# Proyecto analítico — Caso C: NimbusPay (fintech)

Resuelve el "Plan analítico técnico" (Sprint 1 y Sprint 2) de
[`caso.md`](../caso.md) como un paquete Python modular. Mismo principio
que [`caso-A-banca-estudiante/proyecto-analitico`](../../caso-A-banca-estudiante/proyecto-analitico/):
el notebook (`notebooks/01-eda-exploratorio.ipynb`) solo explora y
comunica; toda la lógica de negocio vive en `src/fintech/`, testeada
(`tests/`) e importable desde la CLI o el DAG de Airflow.

## Qué tiene de distinto respecto a Caso A

- **Un solo modelo, no tres estrategias comparables.** El caso acota el
  sistema automatizado al canal `api_terceros` (Sprint 2) -- no hay una
  "Estrategia B" de población completa que comparar contra la
  segmentada. `models/train.py` entrena un único `RandomForestClassifier`.
- **Sin PSI/trimestres.** El dataset son 14 días continuos de
  transacciones, no periodos trimestrales con un shock macro entre
  ellos -- la validación temporal divide por la mediana de `ts`
  (primera mitad para entrenar, segunda para evaluar), y el monitoreo de
  drift (Evidently) compara esas mismas dos mitades.
- **La línea base es una regla manual, no un modelo baseline.**
  `validation.checks.verificar_mejora_vs_regla_manual` compara el
  recall del modelo contra la regla "monto alto + país distinto"
  (Exhibit 4 de `caso.md`), documentada en `config.yaml`.
- **Columnas dummy fijas.** `categoria_comercio` se convierte a dummies
  sobre una lista FIJA de 9 categorías (`config.yaml`), no sobre las que
  aparezcan en cada batch -- necesario porque, a diferencia de banca,
  aquí una transacción se puntúa una por una en producción, y un batch
  de una sola fila no puede producir por sí solo todas las columnas
  dummy que el modelo espera.

```mermaid
flowchart TD
    subgraph N1["Nivel 1 -- Semi-automatizado"]
        DATA["src/fintech/data/loader.py<br/>conexión a curated_fintech"]
        FEAT["src/fintech/features/build_features.py<br/>filtro de canal + features fijas"]
        TRAIN["src/fintech/models/train.py<br/>RandomForest + MLflow tracking"]
        PRED["src/fintech/models/predict.py<br/>inferencia (mismas features)"]
    end
    subgraph N2["Nivel 2 -- CI/CD automatizado"]
        CLI["cli.py<br/>cargar / entrenar / validar / monitorear-drift"]
        VALID["src/fintech/validation/checks.py<br/>anti-leakage, orden temporal, baseline, franja horaria"]
        TEST["tests/"]
    end
    subgraph N3["Nivel 3 -- CI/CD/CT con gobernanza"]
        DAG["pipelines/dag_reentrenamiento.py"]
        DRIFT["src/fintech/monitoring/drift.py<br/>Evidently"]
        REG["MLflow Model Registry"]
    end
    NB["notebooks/01-eda-exploratorio.ipynb<br/>SOLO exploración (Sprint 1)"]

    DATA --> FEAT --> TRAIN --> PRED
    FEAT --> VALID
    TEST -.valida.-> FEAT
    TEST -.valida.-> VALID
    CLI --> DATA
    CLI --> TRAIN
    CLI --> VALID
    CLI --> DRIFT
    DAG --> CLI
    TRAIN --> REG
    NB --> DATA
    NB --> FEAT

    style NB fill:#fef3e0,stroke:#e0a02c
    style N1 fill:#eaf2fb,stroke:#2980b9
    style N2 fill:#eafaf1,stroke:#27ae60
    style N3 fill:#fbeaea,stroke:#c0392b
```

## Instalación

```bash
cd proyecto-analitico
pip install -e ".[dev]"
```

## Antes de ejecutar: la bodega debe estar arriba y poblada

```bash
cd ../../infra-curso-mlops/infra/docker
cp .env.example .env      # solo la primera vez
docker compose up -d

cd ../../../curso-mlops/datasets-sinteticos/fraude-fintech
export $(grep -v '^#' ../../../infra-curso-mlops/infra/docker/.env | xargs)
python generar_dataset_fraude_fintech.py
psql "postgresql://data_steward_fintech:$DATA_STEWARD_FINTECH_PASSWORD@localhost:5433/dw_curso_mlops" \
    -f ../../../infra-curso-mlops/infra/etl-raw-a-curated/fintech.sql
```

## Cómo ejecutar

```bash
jupyter lab notebooks/01-eda-exploratorio.ipynb   # el único notebook permitido

python cli.py cargar
python cli.py entrenar --tracking-uri sqlite:///mlflow.db --registrar
python cli.py validar
python cli.py monitorear-drift --guardar-html reportes/drift.html
```

**Qué revisar en el resultado de `validar`:** el canal `api_terceros`
tiene muy pocos casos de fraude en entrenamiento (Sprint 1 te dice
cuántos, en tu propio EDA) -- ten en cuenta que "señal limitada" es un
resultado válido y esperado en este caso, no necesariamente un error de
tu implementación. Presta atención en particular a si
`supera_baseline` y `mejora_uniforme_por_franja` cuentan la misma
historia o no: el caso pide explícitamente validar la franja de
madrugada por separado del promedio agregado (Sprint 2, Exhibit 3) --
si tu modelo mejora uno pero no el otro, esa brecha es exactamente el
insumo que el CTO necesita para decidir cuándo expandir la
automatización a otros canales.

## Cómo testear

```bash
pytest tests/ -v
```

No requieren la bodega real -- usan fixtures sintéticos con la misma
forma que `curated_fintech.transacciones_features` (`tests/conftest.py`).

## Orquestación con Airflow

```bash
pip install -e ".[airflow]"
ln -s $(pwd)/pipelines/dag_reentrenamiento.py \
    ../../infra-curso-mlops/infra/docker/airflow/dags/dag_reentrenamiento_fintech.py
```

El DAG (`reentrenamiento_fraude_api_terceros`) llama a las mismas
funciones de `cli.py` -- ver el docstring de
`pipelines/dag_reentrenamiento.py`.
