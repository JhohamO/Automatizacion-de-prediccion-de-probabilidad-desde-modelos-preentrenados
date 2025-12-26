import joblib
import os
from utils_paths import MODELS_DIR

def predicciones(dfs, df_original):

    pl = dfs.get("pl")
    cn = dfs.get("cn")

    modelo_pl = joblib.load(os.path.join(MODELS_DIR, "modelo_pl.pkl"))
    modelo_cn = joblib.load(os.path.join(MODELS_DIR, "modelo_cn.pkl"))

    if pl is not None:
        pl["prob. confiable"] = modelo_pl.predict_proba(pl)[:, 0]

    if cn is not None:
        cn["prob. confiable"] = modelo_cn.predict_proba(cn)[:, 0]

    if pl is not None:
        indices = df_original[df_original["TIPO DE PROCESO"] == "PL"].index
        df_original.loc[indices, "prob. XXX"] = pl["prob. XXX"].values

    if cn is not None:
        indices = df_original[df_original["TIPO DE PROCESO"] == "CN"].index
        df_original.loc[indices, "prob. XXX"] = cn["prob. XXX"].values

    return df_original


