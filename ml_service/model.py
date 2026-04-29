import pandas as pd

from sklearn.ensemble import (
    RandomForestClassifier,
    RandomForestRegressor
)

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.cluster import KMeans

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# =========================================
# 📊 CARGA DEL DATASET
# =========================================

df = pd.read_csv(
    "student-mat.csv",
    sep=";"
).dropna()



# =========================================
# 🎯 VARIABLES PARA REGRESIÓN
# =========================================

X = df[
    [
        "studytime",
        "failures",
        "absences",
        "G1",
        "G2"
    ]
]

y = df["G3"]



# =========================================
# 🔄 ESCALADO DE DATOS
# =========================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)



# =========================================
# 🔀 DIVISIÓN TRAIN / TEST
# =========================================

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)



# =========================================
# 🤖 MODELO REGRESIÓN
# =========================================

modelo = RandomForestRegressor(
    n_estimators=200,   # más árboles = mejor precisión
    max_depth=10,       # evita sobreajuste
    random_state=42
)

modelo.fit(
    X_train,
    y_train
)



# =========================================
# 📊 MÉTRICAS REGRESIÓN
# =========================================

y_pred = modelo.predict(X_test)

mae = round(
    mean_absolute_error(
        y_test,
        y_pred
    ),
    2
)

mse = round(
    mean_squared_error(
        y_test,
        y_pred
    ),
    2
)

r2 = round(
    r2_score(
        y_test,
        y_pred
    ),
    2
)



# =========================================
# 🔎 FUNCIÓN DE PREDICCIÓN
# =========================================

def predecir(nota, horas):
    """
    Recibe:
    - nota actual
    - horas de estudio

    Devuelve:
    - predicción final
    """

    # valores simulados para variables faltantes
    failures = 0
    absences = 5
    G1 = nota - 1
    G2 = nota


    entrada = scaler.transform(
        [
            [
                horas,
                failures,
                absences,
                G1,
                G2
            ]
        ]
    )

    pred = modelo.predict(
        entrada
    )[0]

    return round(pred, 2)



# =========================================
# 🧠 CLUSTERING / EVALUACIÓN
# =========================================

X_cluster = df[
    [
        "studytime",
        "G3"
    ]
]


kmeans_eval = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)


labels = kmeans_eval.fit_predict(
    X_cluster
)


silhouette = round(
    silhouette_score(
        X_cluster,
        labels
    ),
    3
)

davies = round(
    davies_bouldin_score(
        X_cluster,
        labels
    ),
    3
)

calinski = round(
    calinski_harabasz_score(
        X_cluster,
        labels
    ),
    2
)



# =========================================
# 🏷️ MODELO CLASIFICACIÓN SUPERVISADA
# =========================================

# 1 = riesgo / 0 = no riesgo
df["riesgo"] = (
    df["G3"] < 11
).astype(int)


X_class = df[
    [
        "studytime",
        "failures",
        "absences",
        "G1",
        "G2"
    ]
]

y_class = df["riesgo"]



# =========================================
# 🔀 TRAIN / TEST CLASIFICACIÓN
# =========================================

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X_class,
    y_class,
    test_size=0.2,
    random_state=42
)



# =========================================
# 🌲 RANDOM FOREST CLASSIFIER
# =========================================

modelo_clasificacion = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


modelo_clasificacion.fit(
    X_train_c,
    y_train_c
)



# =========================================
# 🔮 PREDICCIÓN CLASIFICACIÓN
# =========================================

y_pred_c = modelo_clasificacion.predict(
    X_test_c
)



# =========================================
# 📊 MÉTRICAS CLASIFICACIÓN
# =========================================

accuracy = round(
    accuracy_score(
        y_test_c,
        y_pred_c
    ),
    3
)


precision = round(
    precision_score(
        y_test_c,
        y_pred_c
    ),
    3
)


recall = round(
    recall_score(
        y_test_c,
        y_pred_c
    ),
    3
)


f1 = round(
    f1_score(
        y_test_c,
        y_pred_c
    ),
    3
)


cm = confusion_matrix(
    y_test_c,
    y_pred_c
)


