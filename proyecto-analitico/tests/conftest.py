"""Fixtures compartidas: config real + un DataFrame sintético con la forma
exacta de `curated_fintech.transacciones_features`."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from fintech.config import cargar_config

CANALES = ["app_movil", "web", "pos_fisico", "api_terceros"]
CATEGORIAS = [
    "supermercado", "restaurante", "electronica", "viajes", "suscripciones",
    "transferencia_p2p", "retiro_cajero", "servicios", "entretenimiento",
]
PAISES = ["MX", "CO", "AR", "CL", "PE", "US"]


@pytest.fixture
def config():
    return cargar_config()


@pytest.fixture
def df_transacciones() -> pd.DataFrame:
    rng = np.random.default_rng(7)
    n = 4000
    ts = pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.uniform(0, 14 * 24, n), unit="h")
    canal = rng.choice(CANALES, n, p=[0.45, 0.30, 0.18, 0.07])
    pais_residencia = rng.choice(PAISES, n)
    pais_transaccion = rng.choice(PAISES, n)
    es_api_terceros = canal == "api_terceros"

    # Fraude concentrado en api_terceros -- misma dinámica que el caso real.
    prob_fraude = np.where(es_api_terceros, 0.03, 0.002)
    es_fraude = rng.binomial(1, prob_fraude)

    return pd.DataFrame(
        {
            "transaction_id": [f"TXN-{i:06d}" for i in range(n)],
            "ts": ts,
            "user_id": rng.integers(1, 500, n).astype(str),
            "monto": rng.lognormal(mean=4.0, sigma=1.2, size=n).round(2),
            "canal": canal,
            "categoria_comercio": rng.choice(CATEGORIAS, n),
            "pais_residencia_usuario": pais_residencia,
            "pais_transaccion": pais_transaccion,
            "pais_distinto_residencia": (pais_residencia != pais_transaccion).astype(int),
            "antiguedad_cuenta_dias": rng.integers(1, 2000, n),
            "limite_transaccion": rng.uniform(500, 20000, n).round(2),
            "es_fraude": es_fraude,
        }
    ).sort_values("ts").reset_index(drop=True)
