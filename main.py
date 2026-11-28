# Punto de entrada principal del pipeline de ciencia de datos

from src.ingesta import *
from src.transformacion import *
from src.persistencia import *
from src.entrenamiento import *


def main():
    print("Iniciando pipeline de ciencia de datos...")


if __name__ == "__main__":
    main()
