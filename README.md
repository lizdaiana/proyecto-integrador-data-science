
# Proyecto Integrador de Ciencia de Datos

## Descripción

Este proyecto desarrolla un pipeline integral de ciencia de datos utilizando información del mercado de criptomonedas obtenida mediante la API de CoinGecko.

El sistema automatiza las etapas de extracción, transformación, almacenamiento, entrenamiento y evaluación de un modelo de Machine Learning.

## Objetivos

- Obtener datos reales de criptomonedas desde una API.
- Limpiar y transformar los datos.
- Realizar análisis mediante DuckDB.
- Almacenar la información en SQLite.
- Entrenar un modelo predictivo con Scikit-Learn.
- Optimizar hiperparámetros mediante GridSearchCV.
- Generar métricas y guardar el modelo entrenado.

## Tecnologías utilizadas

- Python 3.12
- CoinGecko API
- Polars
- DuckDB
- SQLAlchemy 2.0
- SQLite
- Pandas
- Scikit-Learn
- GridSearchCV
- Joblib

## Estructura del proyecto

```text
proyecto-integrador-data-science/
│
├── data/
├── database/
├── models/
├── results/
│
├── src/
│   ├── ingesta.py
│   ├── transformacion.py
│   ├── persistencia.py
│   └── entrenamiento.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Etapas del pipeline

### 1. Ingesta de datos

Se obtienen las 100 principales criptomonedas desde CoinGecko, utilizando su capitalización de mercado como criterio de ordenamiento.

Los datos se almacenan en formato JSON.

### 2. Transformación

Se utiliza Polars para limpiar los datos, eliminar registros incompletos y duplicados.

Posteriormente, DuckDB realiza consultas analíticas sobre los datos procesados.

Los resultados se almacenan en formato Parquet.

### 3. Persistencia

Se utiliza SQLAlchemy 2.0 para almacenar los registros en una base de datos SQLite.

### 4. Entrenamiento

Se construye un modelo Random Forest Regressor mediante Scikit-Learn.

Se implementa un Pipeline de preprocesamiento y GridSearchCV para optimizar los hiperparámetros.

La variable objetivo es la capitalización de mercado de las criptomonedas.

### 5. Evaluación

Se evalúa el modelo mediante:

- MAE: Error Absoluto Medio.
- MSE: Error Cuadrático Medio.
- RMSE: Raíz del Error Cuadrático Medio.
- R²: Coeficiente de determinación.

## Resultados

En la última ejecución registrada se obtuvo:

- R²: 0.5773
- Número de árboles: 200
- Profundidad máxima: sin límite
- Muestras mínimas por hoja: 2

El modelo explica aproximadamente el 57,73 % de la variabilidad de los datos de prueba.

Los resultados pueden variar entre ejecuciones debido a que los datos de mercado se actualizan.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/lizdaiana/proyecto-integrador-data-science.git
cd proyecto-integrador-data-science
```

Crear entorno virtual:

```bash
py -3.12 -m venv .venv
```

Activar en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar dependencias:

```bash
python -m pip install -r requirements.txt
```

Configurar las variables de entorno:

Copiar `.env.example` como `.env` y completar la clave de CoinGecko si corresponde.

## Ejecución

Ejecutar el pipeline completo:

```bash
python main.py
```

El programa realiza automáticamente todas las etapas y genera los archivos de resultados.

## Reconstrucción desde cero

El pipeline fue probado eliminando la base de datos SQLite y ejecutando nuevamente `main.py`.

La base de datos se reconstruyó correctamente y el proceso completó todas las etapas.

## Autor

Proyecto académico desarrollado como entrega final de Ciencia de Datos.
