# Módulo de entrenamiento del modelo
# Utiliza Scikit-Learn, Pipeline y GridSearchCV

import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sqlalchemy import create_engine, text

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

BASE_DIR = Path(__file__).resolve().parent.parent


def entrenar_modelo():

    ruta_bd = BASE_DIR / "database" / "criptomonedas.db"
    carpeta_modelos = BASE_DIR / "models"
    carpeta_resultados = BASE_DIR / "results"

    carpeta_modelos.mkdir(parents=True, exist_ok=True)
    carpeta_resultados.mkdir(parents=True, exist_ok=True)

    motor = create_engine(f"sqlite:///{ruta_bd}")

    consulta = """
        SELECT current_price, total_volume,
               circulating_supply, market_cap
        FROM criptomonedas
        WHERE current_price > 0
          AND total_volume >= 0
          AND circulating_supply > 0
          AND market_cap > 0
    """

    with motor.connect() as conexion:
        df = pd.read_sql(text(consulta), conexion)

    motor.dispose()

    if len(df) < 10:
        raise ValueError("No hay suficientes registros para entrenar.")

    variables = [
        "current_price",
        "total_volume",
        "circulating_supply"
    ]

    X = df[variables]
    y = np.log1p(df["market_cap"])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42
    )

    pipeline = Pipeline([
        ("imputador", SimpleImputer(strategy="median")),
        ("escalador", StandardScaler()),
        ("modelo", RandomForestRegressor(random_state=42))
    ])

    parametros = {
        "modelo__n_estimators": [100, 200],
        "modelo__max_depth": [None, 10, 20],
        "modelo__min_samples_leaf": [1, 2]
    }

    busqueda = GridSearchCV(
        pipeline,
        parametros,
        cv=3,
        scoring="neg_mean_absolute_error",
        n_jobs=-1
    )

    print("Entrenando modelo con transformación logarítmica...")

    busqueda.fit(X_train, y_train)

    mejor_modelo = busqueda.best_estimator_

    predicciones_log = mejor_modelo.predict(X_test)

    # Recuperar valores originales de capitalización
    predicciones = np.expm1(predicciones_log)
    valores_reales = np.expm1(y_test)

    mae = mean_absolute_error(valores_reales, predicciones)
    mse = mean_squared_error(valores_reales, predicciones)
    rmse = np.sqrt(mse)
    r2 = r2_score(valores_reales, predicciones)

    archivo_modelo = carpeta_modelos / "modelo_criptomonedas.pkl"
    joblib.dump(mejor_modelo, archivo_modelo)

    metricas = pd.DataFrame([{
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2,
        "Mejores_parametros": str(busqueda.best_params_)
    }])

    archivo_metricas = carpeta_resultados / "metricas_modelo.csv"
    metricas.to_csv(archivo_metricas, index=False)

    print("\nRESULTADOS DEL MODELO MEJORADO")
    print("--------------------------------")
    print(f"MAE: {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R²: {r2:.4f}")
    print(f"Mejores parámetros: {busqueda.best_params_}")

    print(f"\nModelo guardado: {archivo_modelo}")
    print(f"Métricas guardadas: {archivo_metricas}")

    return mejor_modelo
