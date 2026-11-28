
# Proyecto Integrador de Ciencia de Datos

## Descripción

Este proyecto desarrolla un pipeline integral de ciencia de datos utilizando información del mercado de criptomonedas obtenida desde la API de CoinGecko.

El objetivo es automatizar la extracción, transformación, almacenamiento y análisis de datos, incorporando un modelo de aprendizaje automático.

## Tecnologías utilizadas

- Python 3.12
- API de CoinGecko
- Polars
- DuckDB
- SQLAlchemy 2.0
- SQLite
- Scikit-Learn
- GridSearchCV

## Etapas del pipeline

1. **Ingesta:** extracción de datos desde la API de CoinGecko.
2. **Transformación:** limpieza y procesamiento con Polars y DuckDB.
3. **Persistencia:** almacenamiento de los datos mediante SQLAlchemy y SQLite.
4. **Entrenamiento:** construcción y optimización de un modelo de Machine Learning con Scikit-Learn y GridSearchCV.
5. **Evaluación:** generación y almacenamiento de métricas del modelo.

## Estructura del proyecto

```text
proyecto-integrador-data-science/
├── data/
├── database/
├── models/
├── results/
├── src/
│   ├── ingesta.py
│   ├── transformacion.py
│   ├── persistencia.py
│   └── entrenamiento.py
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Instalación y ejecución

Las instrucciones completas de instalación y ejecución se incorporarán al finalizar el desarrollo del pipeline.

## Resultados

Se incluirán los resultados de procesamiento, entrenamiento y evaluación del modelo.
