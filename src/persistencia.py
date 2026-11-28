# Módulo de persistencia de datos
# Utiliza SQLAlchemy 2.0 y SQLite

import polars as pl
from pathlib import Path
from sqlalchemy import create_engine, text

BASE_DIR = Path(__file__).resolve().parent.parent
CARPETA_DATOS = BASE_DIR / "data"
CARPETA_BD = BASE_DIR / "database"

def guardar_datos():
    """Almacena las criptomonedas procesadas en SQLite."""

    archivo_parquet = CARPETA_DATOS / "criptomonedas.parquet"

    if not archivo_parquet.exists():
        raise FileNotFoundError(
            "No existe el archivo Parquet. Ejecutá primero la transformación."
        )

    CARPETA_BD.mkdir(parents=True, exist_ok=True)

    ruta_bd = CARPETA_BD / "criptomonedas.db"
    motor = create_engine(f"sqlite:///{ruta_bd}")

    df = pl.read_parquet(archivo_parquet)
    datos = df.to_dicts()

    # Crear tabla y almacenar los registros
    with motor.begin() as conexion:
        conexion.execute(text("""
            CREATE TABLE IF NOT EXISTS criptomonedas (
                id TEXT PRIMARY KEY,
                name TEXT,
                symbol TEXT,
                current_price REAL,
                market_cap REAL,
                total_volume REAL,
                circulating_supply REAL,
                market_cap_rank INTEGER,
                price_change_percentage_24h REAL
            )
        """))

        # Actualizar los registros existentes
        conexion.execute(text("DELETE FROM criptomonedas"))

        conexion.execute(
            text("""
                INSERT INTO criptomonedas (
                    id, name, symbol, current_price, market_cap,
                    total_volume, circulating_supply, market_cap_rank,
                    price_change_percentage_24h
                ) VALUES (
                    :id, :name, :symbol, :current_price, :market_cap,
                    :total_volume, :circulating_supply, :market_cap_rank,
                    :price_change_percentage_24h
                )
            """),
            datos
        )

    # Verificar cantidad almacenada
    with motor.connect() as conexion:
        total = conexion.execute(
            text("SELECT COUNT(*) FROM criptomonedas")
        ).scalar_one()

    motor.dispose()

    print(f"Registros almacenados en SQLite: {total}")
    print(f"Base de datos guardada en: {ruta_bd}")

    return total
