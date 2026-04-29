from ml_service.model import predecir
from sklearn.cluster import KMeans
import pandas as pd
import random

# 🔹 CARGAR DATASET SOLO PARA CLUSTERING
df = pd.read_csv("student-mat.csv", sep=";").dropna()

kmeans = KMeans(n_clusters=3, random_state=0)
df["cluster"] = kmeans.fit_predict(df[["studytime", "G3"]])

def interpretar_cluster(c):
    return ["Bajo rendimiento", "Rendimiento medio", "Alto rendimiento"][c]


# =========================================
# 🤖 RECOMENDACIÓN
# =========================================
def generar_recomendacion(nota, horas):
    pred = predecir(nota, horas)

    cluster = interpretar_cluster(
        kmeans.predict([[horas, nota]])[0]
    )

    if cluster == "Bajo rendimiento":
        prioridad = "Alta"
        lista = [
            "Estudia mínimo 2 horas diarias",
            "Refuerza la teoría",
            "Evita distracciones",
            "Haz resúmenes",
            "Usa técnica Pomodoro",
            "Repasa errores",
            "Consulta dudas"
        ]

    elif cluster == "Rendimiento medio":
        prioridad = "Media"
        lista = [
            "Haz simulacros",
            "Organiza tu tiempo",
            "Practica ejercicios intermedios",
            "Estudia en grupo",
            "Identifica tus errores"
        ]

    else:
        prioridad = "Baja"
        lista = [
            "Mantén tu nivel",
            "Practica avanzado",
            "Ayuda a otros estudiantes",
            "Busca nuevos retos",
            "Optimiza tu tiempo"
        ]

    recomendaciones = random.sample(lista, min(4, len(lista)))

    texto = f"📊 Predicción: {round(pred,2)}\n\n📌 Recomendaciones:\n"
    for r in recomendaciones:
        texto += f"- {r}\n"

    return prioridad, texto


# =========================================
# 📅 PLAN
# =========================================
def generar_plan(curso, prioridad):
    if prioridad == "Alta":
        return ["Lunes 2h", "Miércoles 2h", "Viernes 2h"]
    elif prioridad == "Media":
        return ["Martes 1.5h", "Jueves 1.5h"]
    else:
        return ["Sábado 1h"]