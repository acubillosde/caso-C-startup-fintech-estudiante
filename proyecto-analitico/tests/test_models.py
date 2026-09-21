"""Pruebas de `fintech.models.train`/`predict` -- sin bodega ni servidor MLflow real."""
from __future__ import annotations

import pytest

from fintech.features.build_features import construir_matriz_features, filtrar_canal_objetivo
from fintech.models.predict import predecir
from fintech.models.train import entrenar


@pytest.fixture(autouse=True)
def _mockear_carga_de_datos(monkeypatch, df_transacciones):
    monkeypatch.setattr(
        "fintech.models.train.cargar_transacciones", lambda config, engine=None: df_transacciones
    )


@pytest.fixture
def tracking_uri_local(tmp_path):
    return f"sqlite:///{tmp_path / 'mlflow.db'}"


def test_entrenar_produce_metricas_esperadas(config, tracking_uri_local):
    resumen = entrenar(config, tracking_uri=tracking_uri_local)
    assert "pr_auc" in resumen["metricas"]
    assert "recall_a_fpr_objetivo" in resumen["metricas"]
    assert 0.0 <= resumen["metricas"]["pr_auc"] <= 1.0


def test_predecir_solo_puntua_canal_objetivo(df_transacciones, config):
    from sklearn.ensemble import RandomForestClassifier

    filtrado = filtrar_canal_objetivo(df_transacciones, config)
    X, y = construir_matriz_features(filtrado, config)
    modelo = RandomForestClassifier(n_estimators=50, random_state=42).fit(X, y)

    resultado = predecir(modelo, df_transacciones, config)
    assert len(resultado) == len(filtrado)
    assert resultado["probabilidad_fraude"].between(0, 1).all()


def test_predecir_devuelve_vacio_si_no_hay_filas_del_canal(config):
    from sklearn.ensemble import RandomForestClassifier
    import pandas as pd

    df_sin_canal_objetivo = pd.DataFrame(
        {"transaction_id": [], "ts": pd.Series([], dtype="datetime64[ns]"),
         "canal": [], "categoria_comercio": [], "monto": [],
         "pais_distinto_residencia": [], "antiguedad_cuenta_dias": []}
    )
    modelo = RandomForestClassifier()
    resultado = predecir(modelo, df_sin_canal_objetivo, config)
    assert resultado.empty
