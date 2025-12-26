import pandas as pd
import json
import msoffcrypto
from io import BytesIO
import os
from utils_paths import DATA_DIR


def load_and_validate(ruta_excel: str, con_clave: bool = False, clave: str = None):

    # -------- Carga de catálogos --------
    with open(os.path.join(DATA_DIR, "columnas_modelo.json"), "r") as f:
        columnas_validas = json.load(f)

    with open(os.path.join(DATA_DIR, "valores_pl.json"), "r") as f:
        valores_pl = json.load(f)

    with open(os.path.join(DATA_DIR, "valores_cn.json"), "r") as f:
        valores_cn = json.load(f)

    # ---- Lectura del Excel ----
    if not con_clave:
        df = pd.read_excel(ruta_excel)
    else:
        with open(ruta_excel, "rb") as f:
            archivo = msoffcrypto.OfficeFile(f)
            archivo.load_key(password=clave)
            decrypted = BytesIO()
            archivo.decrypt(decrypted)
            decrypted.seek(0)
            df = pd.read_excel(decrypted)

    df_original = df.copy()
    columnas_validas.append("TIPO DE PROCESO")

    df = df[[col for col in df.columns if col in columnas_validas]]

    if "TIPO DE PROCESO" not in df.columns:
        raise ValueError("El archivo debe contener la columna 'TIPO DE PROCESO'.")

    procesos_validos = {"PL", "CN"}
    encontrados = set(df["TIPO DE PROCESO"].unique())
    invalidos = encontrados - procesos_validos

    if invalidos:
        raise ValueError(f"Tipos de proceso inválidos: {', '.join(invalidos)}")

    df_pl = df[df["TIPO DE PROCESO"] == "PL"].copy()
    df_cn = df[df["TIPO DE PROCESO"] == "CN"].copy()

    retorno = {}

    if not df_pl.empty:
        df_pl.drop(columns=["TIPO DE PROCESO"])
        retorno["pl"] = df_pl

    if not df_cn.empty:
        df_cn.drop(columns=["TIPO DE PROCESO"])
        retorno["cn"] = df_cn

    return retorno, df_original








