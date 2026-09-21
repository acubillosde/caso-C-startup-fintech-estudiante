"""Conexión a la bodega y lectura de `curated_fintech.transacciones_features`.

Se conecta con el rol `data_scientist_fintech` (ver
`curso-mlops/infra/gobernanza-accesos.md`): lectura completa de
`curated_fintech`, que ya excluye `es_cuenta_riesgo` (la variable
"oráculo" del fraude sintético) por diseño -- no hace falta que este
módulo (ni ningún otro) se acuerde de excluirla.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

RUTA_ENV_DEFAULT = Path(__file__).resolve().parents[5] / "infra-curso-mlops" / "infra" / "docker" / ".env"


def construir_engine(config: dict[str, Any], ruta_env: str | Path = RUTA_ENV_DEFAULT) -> Engine:
    if Path(ruta_env).exists():
        load_dotenv(ruta_env)

    wh = config["warehouse"]
    host = os.environ.get(wh["host_env"], wh["host_default"])
    port = os.environ.get(wh["port_env"], wh["port_default"])
    db = os.environ.get(wh["db_env"], wh["db_default"])
    password = os.environ.get(wh["password_env"])

    if not password:
        raise RuntimeError(
            f"No se encontró la variable de entorno {wh['password_env']}. "
            f"Revisa que {ruta_env} exista y la defina (ver .env.example en esa misma carpeta)."
        )

    return create_engine(
        f"postgresql+psycopg2://{wh['usuario']}:{password}@{host}:{port}/{db}"
    )


def cargar_transacciones(
    config: dict[str, Any],
    engine: Engine | None = None,
) -> pd.DataFrame:
    """Lee `curated_fintech.transacciones_features` completa (14 días, sin filtro de periodo:
    a diferencia de banca, este caso no está particionado por trimestre)."""
    wh = config["warehouse"]
    engine = engine or construir_engine(config)
    tabla_completa = f"{wh['esquema']}.{wh['tabla']}"
    df = pd.read_sql(f"SELECT * FROM {tabla_completa}", engine, parse_dates=["ts"])
    if df.empty:
        raise ValueError(
            f"{tabla_completa} está vacía. Revisa que el generador y el ETL de fintech "
            "ya hayan corrido (ver README.md de este proyecto)."
        )
    return df
