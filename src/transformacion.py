# Módulo de transformación y análisis de datos
# Utiliza Polars y DuckDB para procesar los datos de CoinGecko

import polars as pl
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CARPETA_DATOS = BASE_DIR / "data"


def transformar_datos():
    """Limpia los datos con Polars y realiza un análisis con DuckDB."""

    archivo_json = CARPETA_DATOS / "criptomonedas.json"
    archivo_parquet = CARPETA_DATOS / "criptomonedas.parquet"

    if not archivo_json.exists():
        raise FileNotFoundError(
            "No se encontró criptomonedas.json. Ejecutá primero la ingesta."
        )

    # Leer los datos con Polars
    df = pl.read_json(archivo_json)

    columnas = [
        "id",
        "name",
        "symbol",
        "current_price",
        "market_cap",
        "total_volume",
        "circulating_supply",
        "market_cap_rank",
        "price_change_percentage_24h"
    ]

    df = df.select(columnas)

    # Limpiar registros
    df = df.drop_nulls()
    df = df.unique(subset=["id"])

    # Guardar los datos procesados
    df.write_parquet(archivo_parquet)

    print(f"Registros transformados: {df.height}")
    print("Archivo Parquet generado correctamente.")

    # Análisis con DuckDB
    conexion = duckdb.connect()

    consulta = """
        SELECT
            COUNT(*) AS total_criptomonedas,
            ROUND(AVG(current_price), 4) AS precio_promedio,
            ROUND(AVG(market_cap), 2) AS capitalizacion_promedio,
            MAX(market_cap) AS capitalizacion_maxima,
            MIN(current_price) AS precio_minimo
        FROM read_parquet(?)
    """

    resultado = conexion.execute(
        consulta, [str(archivo_parquet)]
    ).fetchdf()

    print("\nRESULTADOS DEL ANÁLISIS")
    print(resultado.to_string(index=False))

    conexion.close()

    return df
