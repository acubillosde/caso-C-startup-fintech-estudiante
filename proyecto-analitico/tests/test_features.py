"""Pruebas de `fintech.features.build_features`."""
from __future__ import annotations

import pandas as pd
import pytest

from fintech.features.build_features import (
    COLUMNAS_NO_FEATURE,
    columnas_features,
    construir_matriz_features,
    feature_engineering,
    filtrar_canal_objetivo,
)


def test_filtrar_canal_objetivo_solo_deja_api_terceros(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    assert (filtrado["canal"] == "api_terceros").all()
    assert len(filtrado) < len(df_transacciones)


def test_feature_engineering_agrega_hora_y_log_monto(df_transacciones, config):
    procesado = feature_engineering(df_transacciones, config)
    assert procesado["hora"].between(0, 23).all()
    assert (procesado["log_monto"] > 0).all()


def test_feature_engineering_columnas_dummy_son_fijas(df_transacciones, config):
    """Las columnas dummy de categoria_comercio deben ser siempre las mismas
    (una por categoría de config.yaml), sin importar qué categorías
    aparezcan en este batch en particular -- condición necesaria para que
    predict() nunca produzca una matriz con columnas distintas a las de
    entrenamiento."""
    subconjunto = df_transacciones[df_transacciones["categoria_comercio"] == "viajes"].head(5)
    procesado = feature_engineering(subconjunto, config)
    columnas_dummy_esperadas = {f"cat_{c}" for c in config["features"]["categorias_comercio"]}
    assert columnas_dummy_esperadas <= set(procesado.columns)


def test_construir_matriz_features_sin_nulos(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    X, y = construir_matriz_features(filtrado, config)
    assert X.isna().sum().sum() == 0
    assert len(X) == len(y) == len(filtrado)


def test_construir_matriz_features_columnas_esperadas(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    X, _ = construir_matriz_features(filtrado, config)
    assert list(X.columns) == columnas_features(config)


def test_ninguna_columna_prohibida_es_feature(config):
    assert not (COLUMNAS_NO_FEATURE & set(columnas_features(config)))
