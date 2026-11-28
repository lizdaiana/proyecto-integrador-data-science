# Punto de entrada principal del pipeline de ciencia de datos

from src.ingesta import obtener_criptomonedas
from src.transformacion import transformar_datos
from src.persistencia import guardar_datos
from src.entrenamiento import entrenar_modelo


def main():
    print("=" * 55)
    print("PIPELINE INTEGRAL DE CIENCIA DE DATOS")
    print("=" * 55)

    try:
        print("\nETAPA 1: INGESTA")
        obtener_criptomonedas()

        print("\nETAPA 2: TRANSFORMACIÓN")
        transformar_datos()

        print("\nETAPA 3: PERSISTENCIA")
        guardar_datos()

        print("\nETAPA 4: ENTRENAMIENTO")
        entrenar_modelo()

        print("\n" + "=" * 55)
        print("PIPELINE EJECUTADO CORRECTAMENTE")
        print("=" * 55)

    except Exception as error:
        print(f"\nERROR EN EL PIPELINE: {error}")
        raise


if __name__ == "__main__":
    main()
