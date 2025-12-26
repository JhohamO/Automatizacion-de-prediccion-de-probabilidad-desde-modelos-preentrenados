# Sistema de XXX – XXX

Procesamiento automático de información de sujetos (PL / CN) y generación de probabilidades de XXX usando modelos entrenados previamente.

## Descripción General

Este proyecto implementa un pipeline modular para:

Leer archivos Excel de procesos de la entidad XXX.

Validar estructura, columnas y valores permitidos.

Construir dummies con alineación automática respecto al modelo entrenado.

Cargar modelos machine learning preentrenados para PL y CN.

Generar una columna "prob. XXX" con valores entre 0 y 1 que indican  la probabilidad de XXX según cada modelo.

Exportar los resultados a un nuevo archivo Excel.

## Estructura del Proyecto
- `data/`: Contiene archivos necesarios para la ejecución del pipeline. Lista de columnas y valores permitidos y un ejemplo de archivo Excel.
- `models/`: Modelos preentrenados para PL y CN guardados en formato pkl.
- `src/`: Scripts fuente del pipeline.
- `outputs/` : Resultados generados por el pipeline.
- `README.md`: Documentación del proyecto.
- `requirements.txt`: Dependencias del proyecto.

## Requisitos
- Python 3.7 o superior
- Librerías listadas en `requirements.txt`
- Archivos de datos de entrada en formato Excel (.xlsx)

## Uso
- Abrir una terminal y navegar al directorio del proyecto.
- Instalar dependencias:
  ```bash
  pip install -r requirements.txt
  ```
- Ejecución básica (solo archivo excel sin claves):
  ```bash
  python src/Main.py ruta/al/archivo.xlsx
  ```
- Ejecución cuando el Excel tiene clave:
  ```bash
  python src/Main.py ruta/al/archivo.xlsx --clave mipassword
  ```
- Especificando una ruta de salida personalizada:
  ```bash
  python src/Main.py ruta/al/archivo.xlsx --salida resultados/output.xlsx
  ```
- Excel con clave más ruta de salida personalizada:
  ```bash
  python src/Main.py ruta/al/archivo.xlsx --clave mipassword --salida resultados/output.xlsx
  ```
## Salida
El archivo de salida contendrá todas las columnas originales más una nueva columna "prob. XXX" con los valores de probabilidad generados por el modelo correspondiente (PL o CN).
El archivo se guardará en la ruta especificada o en `outputs/` por defecto.

## Ejemplos de entradas
- `data/Pruebas_XXX_PL.xlsx`: Ejemplo de archivo con las columnas mínimas para procesos PL
- `data/Pruebas_XXX_CN.xlsx`: Ejemplo de archivo con las columnas mínimas para procesos CN

- Es posible tener en un mismo documento procesos PL y CN, el sistema los detectará automáticamente, sin embargo, las columnas mínimas deben estar presentes para cada tipo de proceso.
