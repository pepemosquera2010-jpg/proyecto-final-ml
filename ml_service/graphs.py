import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from sklearn.cluster import KMeans


from ml_service.model import (
    y_test,
    y_pred,
    mae,
    mse,
    r2,
    accuracy,
    precision,
    recall,
    f1,
    cm,
    silhouette,
    davies,
    calinski
)



# =========================================
# 📂 DATASET PARA CLUSTERING
# =========================================

df = pd.read_csv(
    "student-mat.csv",
    sep=";"
).dropna()


kmeans = KMeans(
    n_clusters=3,
    random_state=0
)

df["cluster"] = kmeans.fit_predict(
    df[
        [
            "studytime",
            "G3"
        ]
    ]
)


studytime = df["studytime"].tolist()
notas_cluster = df["G3"].tolist()
clusters = df["cluster"].tolist()



# =========================================
# 📊 GRÁFICO DE NOTAS
# =========================================

def generar_grafico_notas(cursos, notas):

    plt.figure()

    plt.bar(
        cursos,
        notas
    )

    plt.title(
        "Rendimiento Académico"
    )


    ruta = "frontend/static/grafico.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/grafico.png"



# =========================================
# 🧠 GRÁFICO CLUSTERING
# =========================================

def generar_grafico_clusters():

    plt.figure()

    for i in range(len(studytime)):
        plt.scatter(
            studytime[i],
            notas_cluster[i]
        )

    plt.xlabel(
        "Horas de estudio"
    )

    plt.ylabel(
        "Nota"
    )

    plt.title(
        "Clustering"
    )


    ruta = "frontend/static/clusters.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/clusters.png"



# =========================================
# 📊 MÉTRICAS REGRESIÓN + CLUSTER
# =========================================

def grafico_metricas():

    plt.figure(
        figsize=(8,5)
    )

    nombres = [
        "MAE",
        "MSE",
        "R2",
        "Silhouette",
        "Davies",
        "Calinski"
    ]


    valores = [
        mae,
        mse,
        r2,
        silhouette,
        davies,
        calinski
    ]


    plt.bar(
        nombres,
        valores
    )


    plt.title(
        "Evaluación Regresión + Clustering"
    )


    ruta = "frontend/static/metricas.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/metricas.png"



# =========================================
# 📈 REAL VS PREDICCIÓN
# =========================================

def grafico_prediccion():

    plt.figure()

    plt.scatter(
        y_test,
        y_pred
    )


    plt.plot(
        [min(y_test), max(y_test)],
        [min(y_test), max(y_test)],
        color='red'
    )


    plt.xlabel("Real")
    plt.ylabel("Predicción")

    plt.title(
        "Real vs Predicción"
    )


    ruta = "frontend/static/prediccion.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/prediccion.png"



# =========================================
# 📉 GRÁFICO DE ERRORES (RESIDUAL)
# =========================================

def grafico_residual():

    errores = y_test - y_pred


    plt.figure()

    plt.scatter(
        y_pred,
        errores
    )


    plt.axhline(
        y=0
    )


    plt.xlabel(
        "Predicción"
    )

    plt.ylabel(
        "Error"
    )

    plt.title(
        "Errores"
    )


    ruta = "frontend/static/residual.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/residual.png"



# =========================================
# 🔲 MATRIZ DE CONFUSIÓN
# =========================================

def grafico_confusion():

    plt.figure(
        figsize=(6,5)
    )


    sns.heatmap(
        cm,
        annot=True,
        fmt='d'
    )


    plt.title(
        "Matriz de Confusión"
    )

    plt.xlabel(
        "Predicción"
    )

    plt.ylabel(
        "Real"
    )


    ruta = "frontend/static/confusion.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/confusion.png"



# =========================================
# 📊 MÉTRICAS CLASIFICACIÓN
# =========================================

def grafico_clasificacion():

    plt.figure(
        figsize=(7,5)
    )


    nombres = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1"
    ]


    valores = [
        accuracy,
        precision,
        recall,
        f1
    ]


    plt.bar(
        nombres,
        valores
    )


    plt.title(
        "Rendimiento Clasificador"
    )


    ruta = "frontend/static/clasificacion.png"

    plt.savefig(ruta)
    plt.close()

    return "/static/clasificacion.png"