"""Pruebas de `fintech.validation.checks`."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from fintech.features.build_features import columnas_features, filtrar_canal_objetivo
from fintech.models.train import dividir_temporalmente
from fintech.validation.checks import (
    verificar_cobertura_madrugada,
    verificar_mejora_vs_regla_manual,
    verificar_orden_temporal,
    verificar_sin_leakage,
)


def test_verificar_sin_leakage_pasa_con_columnas_correctas(config):
    verificar_sin_leakage(columnas_features(config), config)  # no debe lanzar


def test_verificar_sin_leakage_falla_si_se_cuela_el_target(config):
    with pytest.raises(AssertionError, match="ANTI-LEAKAGE"):
        verificar_sin_leakage(columnas_features(config) + ["es_fraude"], config)


def test_dividir_temporalmente_no_mezcla_periodos(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    df_train, df_eval = dividir_temporalmente(filtrado)
    verificar_orden_temporal(df_train, df_eval)  # no debe lanzar
    assert df_eval["ts"].min() >= df_train["ts"].max()


def test_verificar_orden_temporal_falla_si_se_invierte(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    df_train, df_eval = dividir_temporalmente(filtrado)
    with pytest.raises(AssertionError, match="VALIDACIÓN TEMPORAL"):
        verificar_orden_temporal(df_eval, df_train)  # invertidos a propósito


def test_verificar_mejora_vs_regla_manual(config):
    resultado = verificar_mejora_vs_regla_manual(0.10, config)
    assert resultado["supera_baseline"]
    assert resultado["mejora_absoluta"] == pytest.approx(0.10 - config["validacion"]["baseline_regla_manual"]["recall"])

    resultado_peor = verificar_mejora_vs_regla_manual(0.001, config)
    assert not resultado_peor["supera_baseline"]


def test_verificar_cobertura_madrugada(df_transacciones, config):
    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    _, df_eval = dividir_temporalmente(filtrado)
    df_eval = df_eval.copy()
    # "modelo" de prueba: predice fraude para todo -- recall 100% en ambas franjas.
    df_eval["prediccion"] = 1

    resultado = verificar_cobertura_madrugada(df_eval, "es_fraude", "prediccion", config)
    assert resultado["recall_madrugada"] == pytest.approx(1.0) or resultado["recall_madrugada"] is None
    assert resultado["recall_resto_del_dia"] == pytest.approx(1.0) or resultado["recall_resto_del_dia"] is None
