"""Chequeos de calidad -- cada uno mapeado a un requisito explícito de `caso.md`.

1. `verificar_sin_leakage` -- "es_cuenta_riesgo... no debe usarse como
   feature de entrada" (Sprint 2).
2. `verificar_orden_temporal` -- entrenar en la primera mitad de los 14
   días, evaluar en la segunda, nunca mezclar al azar.
3. `verificar_mejora_vs_regla_manual` -- el modelo debe superar la línea
   base cuantificada de la regla manual (Exhibit 4).
4. `verificar_cobertura_madrugada` -- Sprint 2 exige validar que el
   modelo mejora la detección en la franja de madrugada, no solo el
   promedio agregado (Exhibit 3).

TODO (estudiante): implementa las cuatro funciones de abajo. Corre
`pytest tests/test_validation.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import pandas as pd
from sklearn.metrics import recall_score

from fintech.features.build_features import COLUMNAS_NO_FEATURE, columnas_features


def verificar_sin_leakage(columnas_modelo: list[str], config: dict[str, Any]) -> None:
    """`es_cuenta_riesgo` ni siquiera existe en `curated_fintech` -- este chequeo
    cubre el error de código que sí puede ocurrir: que alguien agregue
    por accidente `transaction_id`, `ts`, `user_id` o `es_fraude` como feature."""
    # TODO: si la intersección entre COLUMNAS_NO_FEATURE y
    # set(columnas_modelo) no está vacía, levanta AssertionError.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_orden_temporal(df_train: pd.DataFrame, df_eval: pd.DataFrame) -> None:
    """Falla si alguna fila de evaluación es anterior a alguna fila de entrenamiento."""
    # TODO: valida que ni df_train ni df_eval estén vacíos, y que
    # df_eval["ts"].min() no sea anterior a df_train["ts"].max().
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_mejora_vs_regla_manual(recall_modelo: float, config: dict[str, Any]) -> dict[str, Any]:
    """Compara el recall del modelo (a un FPR fijo) contra la regla manual (Exhibit 4).

    Returns
    -------
    Diccionario con `recall_modelo`, `recall_regla_manual`,
    `mejora_absoluta` y `supera_baseline` (bool).
    """
    # TODO: lee config["validacion"]["baseline_regla_manual"]["recall"] y
    # arma el diccionario de salida documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_cobertura_madrugada(
    df_eval_con_prediccion: pd.DataFrame,
    columna_target: str,
    columna_prediccion: str,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Recall del modelo en la franja de madrugada vs. el resto del día (Exhibit 3).

    Responde la pregunta que Sprint 2 exige explícitamente: ¿el modelo
    mejora la detección de madrugada, o solo el promedio agregado?

    Returns
    -------
    Diccionario con `recall_madrugada`, `recall_resto_del_dia` (o `None`
    si esa franja no tiene filas) y `mejora_uniforme` (bool).
    """
    # TODO: usa config["validacion"]["hora_madrugada_inicio"/"hora_madrugada_fin"]
    # para separar las filas de madrugada del resto según df_eval_con_prediccion["ts"].dt.hour,
    # calcula recall_score (columna_target vs. columna_prediccion) en cada
    # franja, y decide si la mejora es uniforme comparando contra la línea
    # base de config["validacion"]["baseline_regla_manual"]["recall"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
