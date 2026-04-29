from ml_service.model import (
mae,mse,r2,
silhouette,davies,calinski
)


# =========================================
# 🤖 API DE PREDICCIÓN
# =========================================
def obtener_prediccion(nota, horas):
    pred = predecir(nota, horas)
    return {
        "prediccion": pred
    }


# =========================================
# 📊 API DE MÉTRICAS
# =========================================
def obtener_metricas():

    return {
        "mae":mae,
        "mse":mse,
        "r2":r2,
        "silhouette":silhouette,
        "davies":davies,
        "calinski":calinski
    }


# =========================================
# 📈 API DATOS MODELO
# =========================================
def obtener_datos_modelo():
    return {
        "y_test": y_test,
        "y_pred": y_pred
    }