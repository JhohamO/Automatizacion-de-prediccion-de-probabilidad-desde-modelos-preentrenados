import argparse
import os
import pandas as pd
from load_and_validate import load_and_validate
from preprocess import preparar_datos_para_modelo
from predict import predicciones
from utils_paths import OUTPUTS_DIR


def main(ruta_excel, con_clave=False, clave=None, ruta_salida=None):

    dfs_limpios, df_original = load_and_validate(
        ruta_excel=ruta_excel,
        con_clave=con_clave,
        clave=clave
    )

    dfs_preparados = preparar_datos_para_modelo(dfs_limpios)
    df_final = predicciones(dfs_preparados, df_original)

    if ruta_salida is None:
        ruta_salida = os.path.join(OUTPUTS_DIR, "resultado.xlsx")

    df_final.to_excel(ruta_salida, index=False)
    print(f"✔ Archivo generado en: {ruta_salida}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pipeline de predicción PL/CN")
    parser.add_argument("excel", help="Ruta al archivo Excel de entrada")
    parser.add_argument("--clave", help="Clave del archivo si está protegido", default=None)
    parser.add_argument("--salida", help="Ruta del archivo de salida", default=None)
    args = parser.parse_args()

    main(
        ruta_excel=args.excel,
        con_clave=(args.clave is not None),
        clave=args.clave,
        ruta_salida=args.salida
    )