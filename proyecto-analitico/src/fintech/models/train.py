"""Entrenamiento del clasificador de fraude para `api_terceros` (Estrategia C del Sprint 2).

A diferencia de banca (tres estrategias comparables), este caso solo
entrena UN modelo: el caso es explícito en que el sistema automatizado
se acota al canal de mayor riesgo concentrado, no a toda la población de
transacciones (ver `caso.md`, Sprint 2). La Estrategia A (regla manual)
se mide en `validation.checks` como línea base, no como un modelo
entrenable.

Validación temporal: debe entrenar en la primera mitad de los 14 días
de transacciones y evaluar en la segunda -- "nunca mezclar al azar en
un problema de fraude".

TODO (estudiante): implementa las tres funciones de abajo. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, recall_score

from fintech.data.loader import cargar_transacciones
from fintech.features.build_features import construir_matriz_features, filtrar_canal_objetivo


def dividir_temporalmente(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Divide por la mediana de `ts` -- primera mitad para entrenar, segunda para evaluar."""
    # TODO: calcula la mediana de data["ts"] y divide en dos DataFrames.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def recall_a_fpr_objetivo(y_true: pd.Series, y_proba, fpr_objetivo: float) -> float:
    """Recall del modelo fijando el FPR en `fpr_objetivo` -- la métrica que el
    CTO usa para fijar el umbral de decisión (Sprint 2, "Tu decisión doble")."""
    # TODO: usa sklearn.metrics.roc_curve(y_true, y_proba) para obtener
    # (fpr, tpr, umbrales), encuentra el punto de la curva donde fpr se
    # acerca a fpr_objetivo sin superarlo, y devuelve el tpr (recall) en
    # ese punto.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar_modelo_base(X_train: pd.DataFrame, y_train: pd.Series, config: dict[str, Any]):
    """Instancia y ajusta el `RandomForestClassifier` de la Estrategia C sobre
    (X_train, y_train), con los parámetros de
    `config["modelos"]["estrategia_c_api_terceros"]`.

    Función pública (no solo un detalle interno de `entrenar`): `cli.py
    validar` también la usa para ajustar el modelo con el que calcula el
    recall a FPR objetivo y la cobertura por franja horaria, sin duplicar
    esta lógica.
    """
    # TODO: instancia un RandomForestClassifier con los parámetros de
    # config["modelos"]["estrategia_c_api_terceros"]["parametros"] y
    # ajústalo sobre (X_train, y_train).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar(
    config: dict[str, Any],
    tracking_uri: str | None = None,
    registrar: bool = False,
    engine=None,
) -> dict[str, Any]:
    """Entrena el RandomForest de la Estrategia C y lo loguea en MLflow.

    Returns
    -------
    Diccionario con, al menos, `run_id` y `metricas` (con `pr_auc`,
    `recall_a_fpr_objetivo` y `tasa_fraude_eval`).
    """
    # TODO, en orden:
    # 1. Resuelve tracking_uri desde config si no se dio; configura mlflow
    #    (set_tracking_uri, set_experiment con config["modelos"]["experimento_mlflow"]).
    # 2. Carga las transacciones, filtra al canal objetivo
    #    (filtrar_canal_objetivo), y divide temporalmente
    #    (dividir_temporalmente) en train/eval.
    # 3. Construye (X_train, y_train) y (X_eval, y_eval) con
    #    construir_matriz_features.
    # 4. Dentro de un mlflow.start_run(): entrena con entrenar_modelo_base,
    #    calcula pr_auc (average_precision_score) y recall_a_fpr_objetivo
    #    sobre eval, loguea parámetros y métricas, y loguea el modelo con
    #    mlflow.sklearn.log_model (registered_model_name solo si `registrar`).
    # 5. Devuelve el resumen con la forma documentada arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
