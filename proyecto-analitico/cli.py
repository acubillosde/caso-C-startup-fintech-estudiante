"""CLI del proyecto analítico del Caso C -- el mismo punto de entrada que usa el DAG.

Uso:
    pip install -e .
    python cli.py cargar
    python cli.py entrenar --registrar
    python cli.py validar
    python cli.py monitorear-drift
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from fintech.config import RUTA_CONFIG_DEFAULT, cargar_config
from fintech.data.loader import cargar_transacciones
from fintech.features.build_features import columnas_features, construir_matriz_features, filtrar_canal_objetivo
from fintech.models.train import (
    dividir_temporalmente,
    entrenar as entrenar_modelo,
    entrenar_modelo_base,
    recall_a_fpr_objetivo,
)
from fintech.monitoring.drift import evaluar_drift, guardar_reporte_html
from fintech.validation.checks import (
    verificar_cobertura_madrugada,
    verificar_mejora_vs_regla_manual,
    verificar_orden_temporal,
    verificar_sin_leakage,
)

app = typer.Typer(help=__doc__)


@app.command()
def cargar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> None:
    """Lee `curated_fintech.transacciones_features` y muestra un resumen."""
    config = cargar_config(config_path)
    df = cargar_transacciones(config)
    df_canal = filtrar_canal_objetivo(df, config)
    typer.echo(f"{len(df)} transacciones totales; {len(df_canal)} en el canal objetivo "
               f"({config['alcance']['canal_objetivo']})")
    typer.echo(f"Tasa de fraude en el canal objetivo: {df_canal['es_fraude'].mean():.2%}")


@app.command()
def entrenar(
    tracking_uri: Optional[str] = typer.Option(None),
    registrar: bool = typer.Option(False),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Entrena el clasificador de fraude para `api_terceros` y lo loguea en MLflow."""
    config = cargar_config(config_path)
    resumen = entrenar_modelo(config, tracking_uri=tracking_uri, registrar=registrar)
    typer.echo(resumen)
    return resumen


@app.command()
def validar(config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config")) -> dict:
    """Corre los cuatro chequeos de `validation.checks` -- el gate antes de promover el modelo."""
    config = cargar_config(config_path)
    df = cargar_transacciones(config)
    df_canal = filtrar_canal_objetivo(df, config)
    df_train, df_eval = dividir_temporalmente(df_canal)

    verificar_sin_leakage(columnas_features(config), config)
    verificar_orden_temporal(df_train, df_eval)

    X_train, y_train = construir_matriz_features(df_train, config)
    X_eval, y_eval = construir_matriz_features(df_eval, config)
    modelo = entrenar_modelo_base(X_train, y_train, config)
    y_proba = modelo.predict_proba(X_eval)[:, 1]

    vc = config["validacion"]
    recall_fpr = recall_a_fpr_objetivo(y_eval, y_proba, vc["fpr_objetivo"])
    resultado_baseline = verificar_mejora_vs_regla_manual(recall_fpr, config)
    typer.echo(f"Recall a FPR={vc['fpr_objetivo']:.0%}: {recall_fpr:.4f}")
    typer.echo(f"vs. regla manual: {resultado_baseline}")

    df_eval_con_prediccion = df_eval.copy()
    df_eval_con_prediccion["prediccion"] = (y_proba >= 0.5).astype(int)
    resultado_madrugada = verificar_cobertura_madrugada(
        df_eval_con_prediccion, "es_fraude", "prediccion", config
    )
    typer.echo(f"Cobertura por franja horaria: {resultado_madrugada}")

    resultado = {
        "supera_baseline": resultado_baseline["supera_baseline"],
        "mejora_uniforme_por_franja": resultado_madrugada["mejora_uniforme"],
    }
    typer.echo(f"Validación completa: {resultado}")
    return resultado


@app.command("monitorear-drift")
def monitorear_drift(
    guardar_html: Optional[Path] = typer.Option(None),
    config_path: Path = typer.Option(RUTA_CONFIG_DEFAULT, "--config"),
) -> dict:
    """Corre Evidently comparando la primera vs. segunda mitad de los 14 días."""
    config = cargar_config(config_path)
    df = cargar_transacciones(config)
    df_canal = filtrar_canal_objetivo(df, config)
    df_referencia, df_actual = dividir_temporalmente(df_canal)

    resultado = evaluar_drift(df_referencia, df_actual, config)
    if guardar_html:
        ruta = guardar_reporte_html(resultado["reporte"], guardar_html)
        typer.echo(f"Reporte guardado en {ruta}")

    resumen = {
        "share_of_drifted_columns": resultado["share_of_drifted_columns"],
        "dataset_drift_detectado": resultado["dataset_drift_detectado"],
        "alerta_disparada": resultado["alerta_disparada"],
    }
    typer.echo(resumen)
    return resumen


if __name__ == "__main__":
    app()
