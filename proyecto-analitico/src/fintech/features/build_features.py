"""Feature engineering para el modelo de fraude del canal `api_terceros`.

Única definición de `filtrar_canal_objetivo`/`feature_engineering`/
`construir_matriz_features` del proyecto -- la usan `models.train`,
`models.predict`, `validation.checks` y el notebook de EDA. Que
entrenamiento y scoring compartan literalmente esta función es lo que
evita que un servicio de scoring en producción calcule `log_monto` o las
categorías dummy de forma distinta a como se entrenó el modelo.

TODO (estudiante): implementa las cuatro funciones de abajo siguiendo el
Sprint 2 de `caso.md` ("usando monto, pais_distinto_residencia, hora del
día y categoría de comercio como features") y `config/config.yaml`.
Corre `pytest tests/test_features.py -v` para autoevaluar tu
implementación contra estas mismas firmas.
"""
from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

TARGET = "es_fraude"

# transaction_id/ts/user_id son identificadores o metadata de tiempo, no
# señales de entrada; es_fraude es el target. Ninguno debe ser feature.
COLUMNAS_NO_FEATURE = {"transaction_id", "ts", "user_id", TARGET}


def filtrar_canal_objetivo(data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Restringe al canal de mayor riesgo concentrado (Sprint 2, Exhibit 2).

    El sistema automatizado del caso se acota deliberadamente al canal
    de `config["alcance"]["canal_objetivo"]` -- no se entrena sobre toda
    la población de transacciones.
    """
    # TODO: filtra `data` a las filas cuyo `canal` sea
    # config["alcance"]["canal_objetivo"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def feature_engineering(data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Construye las señales observables en el momento de la transacción.

    Debe ser determinista: `hora` viene de `ts`, `log_monto` es una
    transformación fija de `monto`, y las columnas dummy de
    `categoria_comercio` deben construirse sobre una lista FIJA de
    categorías (`config["features"]["categorias_comercio"]`) -- no sobre
    las categorías que aparezcan en este batch -- para que una fila
    nueva en producción produzca siempre las mismas columnas que vio el
    modelo al entrenar, sin importar qué categorías trajo ese batch en
    particular.
    """
    # TODO: agrega hora (d["ts"].dt.hour), log_monto (np.log1p(d["monto"])),
    # y las columnas dummy de categoria_comercio usando
    # pd.Categorical(..., categories=config["features"]["categorias_comercio"])
    # + pd.get_dummies (prefijo "cat") para que las categorías ausentes en
    # este batch también aparezcan como columna (en ceros).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def columnas_features(config: dict[str, Any]) -> list[str]:
    """Lista de columnas de entrada del modelo (Sprint 2: monto,
    pais_distinto_residencia, hora del día, categoría de comercio)."""
    # TODO: arma la lista de columnas de entrada -- incluye las columnas
    # numéricas/temporales que el caso pide, más una columna "cat_<c>" por
    # cada categoría de config["features"]["categorias_comercio"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def construir_matriz_features(
    data: pd.DataFrame, config: dict[str, Any]
) -> tuple[pd.DataFrame, pd.Series]:
    """Devuelve (X, y) a partir de transacciones YA filtradas al canal objetivo.

    No debe filtrar por canal internamente -- eso lo decide el llamador
    (`models.train` filtra antes de dividir train/eval; `models.predict`
    puede recibir ya solo filas de `api_terceros`) para que esta función
    siga siendo una transformación pura sobre lo que se le pase.

    Debe fallar con `ValueError` si, después de `feature_engineering`,
    alguna columna de `columnas_features` no existe o tiene nulos.
    """
    # TODO: llama feature_engineering, verifica que todas las columnas de
    # columnas_features(config) existan y no tengan nulos (ValueError si
    # no), y devuelve (X, y) -- y vacía si TARGET no está en `data`.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
