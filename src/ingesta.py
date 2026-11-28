# Módulo de ingesta de datos desde CoinGecko

import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
CARPETA_DATOS = BASE_DIR / "data"

# Cargar variables de entorno
load_dotenv(BASE_DIR / ".env")

API_URL = "https://api.coingecko.com/api/v3/coins/markets"


def obtener_criptomonedas():
    """Obtiene las 100 principales criptomonedas desde CoinGecko."""

    api_key = os.getenv("COINGECKO_API_KEY")

    encabezados = {}
    if api_key:
        encabezados["x-cg-demo-api-key"] = api_key

    parametros = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 100,
        "page": 1,
        "sparkline": "false",
        "price_change_percentage": "24h"
    }

    print("Conectando con CoinGecko...")

    respuesta = requests.get(
        API_URL,
        params=parametros,
        headers=encabezados,
        timeout=30
    )

    respuesta.raise_for_status()
    datos = respuesta.json()

    if not datos:
        raise ValueError("La API no devolvió criptomonedas.")

    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

    archivo = CARPETA_DATOS / "criptomonedas.json"

    with open(archivo, "w", encoding="utf-8") as fichero:
        json.dump(datos, fichero, ensure_ascii=False, indent=4)

    print(f"Extracción exitosa: {len(datos)} criptomonedas.")
    print(f"Archivo guardado en: {archivo}")

    return datos
