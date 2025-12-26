import pandas as pd
import json
import os
from utils_paths import DATA_DIR


def preparar_datos_para_modelo(dfs):
    with open(os.path.join(DATA_DIR, "columnas_pl.json")) as f:
        columnas_pl = json.load(f)

    with open(os.path.join(DATA_DIR, "columnas_cn.json")) as f:
        columnas_cn = json.load(f)

    retorno = {}

    pl = dfs.get("pl")
    cn = dfs.get("cn")

    if pl is not None:
        pl = pl.astype("category")
        pl_dummies = pd.get_dummies(pl, drop_first=True)

        for col in columnas_pl:
            if col not in pl_dummies.columns:
                pl_dummies[col] = 0

        pl_dummies = pl_dummies[columnas_pl]
        retorno["pl"] = pl_dummies

    if cn is not None:
        cn = cn.astype("category")
        cn_dummies = pd.get_dummies(cn, drop_first=True)

        for col in columnas_cn:
            if col not in cn_dummies.columns:
                cn_dummies[col] = 0

        cn_dummies = cn_dummies[columnas_cn]
        retorno["cn"] = cn_dummies

    return retorno




