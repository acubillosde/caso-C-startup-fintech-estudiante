"""Inferencia: puntúa transacciones nuevas del canal `api_terceros`.

Debe usar `features.build_features.construir_matriz_features` -- la
misma función que entrena el modelo -- para que una transacción nueva
se transforme exactamente igual que en entrenamiento.

TODO (estudiante): implementa `cargar_modelo` y `predecir`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow.sklearn
import pandas as pd

from fintech.features.build_features import construir_matriz_features, filtrar_canal_objetivo


def cargar_modelo(nombre_registro: str, alias_o_version: str = "campeon", tracking_uri: str | None = None):
    """Carga un modelo del MLflow Model Registry por alias o versión."""
    # TODO: si se da tracking_uri, configúralo; construye la URI correcta
    # según si alias_o_version es un número o un texto, y cárgala con
    # mlflow.sklearn.load_model.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def predecir(modelo, data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Filtra al canal objetivo y puntúa -- una transacción de otro canal no
    debe pasar por este modelo (el caso restringe el sistema automatizado
    a `api_terceros`, no lo extiende a los demás canales sin evidencia).

    Returns
    -------
    DataFrame con `transaction_id`, `ts` y `probabilidad_fraude` -- vacío
    (mismas columnas) si no hay filas del canal objetivo.
    """
    # TODO: filtra con filtrar_canal_objetivo; si queda vacío, devuelve un
    # DataFrame vacío con las columnas documentadas arriba. Si no,
    # construye X con construir_matriz_features, puntúa con
    # modelo.predict_proba, y arma el resultado.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
