"""Wrapper de Evidently AI para el reporte de drift del canal `api_terceros`.

A diferencia de banca (que compara trimestres discretos), aquí la
"referencia" natural es la primera mitad de los 14 días de transacciones
y el "actual" la segunda -- la misma partición temporal que usa
`models.train.dividir_temporalmente`.

TODO (estudiante): implementa las tres funciones de abajo. Revisa la
documentación de `evidently` (clase `Report`, preset `DataDriftPreset`)
para la forma exacta del reporte y de `reporte.as_dict()`.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

from fintech.features.build_features import columnas_features, feature_engineering


def generar_reporte_drift(
    df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]
) -> Report:
    """Corre `DataDriftPreset` de Evidently sobre las columnas de features del modelo."""
    # TODO: aplica feature_engineering a ambos DataFrames, construye un
    # Report(metrics=[DataDriftPreset()]) y córrelo limitado a las
    # columnas de columnas_features(config).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_drift(
    df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]
) -> dict[str, Any]:
    """Corre el reporte y lo reduce a lo que el pipeline necesita para decidir.

    Returns
    -------
    Diccionario con `share_of_drifted_columns`, `dataset_drift_detectado`,
    `umbral`, `alerta_disparada` (bool) y `reporte`.
    """
    # TODO: llama generar_reporte_drift, extrae "DatasetDriftMetric" de
    # reporte.as_dict()["metrics"], y compara contra
    # config["monitoreo"]["drift_share_umbral"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def guardar_reporte_html(reporte: Report, ruta_salida: str | Path) -> Path:
    """Guarda el reporte como HTML."""
    # TODO: crea el directorio padre si no existe, guarda con
    # reporte.save_html(...), y devuelve la ruta como Path.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
