"""Reporte de explicabilidad (SHAP) para las transacciones que el modelo marca.

El caso descansa en analistas que revisan a mano lo que el modelo marca
como sospechoso: si el modelo es una caja negra, cada revisión empieza
de cero. Este módulo genera, con `shap.TreeExplainer` sobre el
`RandomForestClassifier` vigente, dos cosas:

1. Los factores globales que más pesan en la probabilidad de fraude.
2. Las "tres razones" de cada una de las transacciones de mayor riesgo
   -- un punto de partida para la revisión del analista, no un
   reemplazo de su criterio.

Se conecta con `monitoring.drift`: ese módulo responde "¿cambiaron las
transacciones que llegan?", este responde "¿por qué el modelo vigente
puntúa así las que llegan?".
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shap

from fintech.data.loader import cargar_transacciones
from fintech.features.build_features import (
    columnas_features,
    construir_matriz_features,
    filtrar_canal_objetivo,
)
from fintech.models.train import dividir_temporalmente

RUTA_REPORTES = Path(__file__).resolve().parent.parent.parent.parent / "reportes"

NOMBRES_LEGIBLES = {
    "monto": "Monto de la transacción",
    "log_monto": "Monto (escala logarítmica)",
    "pais_distinto_residencia": "País de la transacción distinto al de residencia",
    "antiguedad_cuenta_dias": "Antigüedad de la cuenta (días)",
    "hora": "Hora del día",
}


def _nombre_legible(feature: str) -> str:
    """Nombre legible de una feature para el reporte.

    Si está en `NOMBRES_LEGIBLES`, devuélvelo. Si empieza con `cat_`,
    devuelve `"Categoría del comercio: <resto>"`. En cualquier otro caso,
    devuelve la feature tal cual.
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def _top_features_individuales(
    shap_row: np.ndarray, features: list[str], n: int = 3
) -> list[tuple[str, float]]:
    """Devuelve las `n` features con mayor |valor SHAP| de una fila, como (nombre, valor).

    Usa `np.argsort(-np.abs(shap_row))[:n]` para el orden.
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte(
    modelo,
    version_modelo: str,
    config: dict[str, Any],
    n_muestra: int = 200,
    n_casos_individuales: int = 3,
) -> Path:
    """Genera el reporte de explicabilidad en Markdown y lo guarda en `reportes/`.

    Explica la mitad "de evaluación" de la partición temporal -- las
    transacciones que el modelo NO vio al entrenar.

    Pasos:
    1. Carga con `cargar_transacciones(config)`, filtra al canal objetivo
       con `filtrar_canal_objetivo` y quédate con la segunda mitad de
       `dividir_temporalmente`.
    2. Construye `X_eval` con `construir_matriz_features` y toma los
       nombres con `columnas_features(config)`.
    3. Toma una muestra de `X_eval` (`n_muestra`, `random_state=42`),
       crea `shap.TreeExplainer(modelo)` y calcula los valores SHAP.
    4. Si `shap_values.values` tiene 3 dimensiones (muestras, features,
       clases), quédate con la clase positiva (índice 1).
    5. Importancia global: media de `|valores|` por columna, descendente,
       top 5.
    6. `proba_fraude = modelo.predict_proba(muestra)[:, 1]`; toma las
       `n_casos_individuales` transacciones con mayor probabilidad.
    7. Arma el Markdown con dos secciones ("Factores globales" y
       "Transacciones de mayor riesgo -- tres razones por transacción"),
       usando `_nombre_legible` y `_top_features_individuales`.
    8. Guarda en `RUTA_REPORTES / f"reporte_explicabilidad_{fecha}.md"`
       (fecha UTC `%Y-%m-%d`; crea `RUTA_REPORTES` si no existe) y
       devuelve la ruta.

    Returns
    -------
    La ruta (`Path`) del archivo Markdown generado.
    """
    # TODO: implementa los 8 pasos documentados arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
