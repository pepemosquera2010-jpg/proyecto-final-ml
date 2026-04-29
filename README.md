# Sistema Inteligente de Predicción de Rendimiento Académico

## Descripción

Sistema web desarrollado con Flask + Machine Learning + MySQL + Docker para:

- Predecir rendimiento estudiantil.
- Clasificar estudiantes en riesgo.
- Generar clustering por perfiles.
- Recomendar planes de estudio.

---

## Modelos utilizados

### Regresión

Random Forest Regressor

Variables:

- studytime
- failures
- absences
- G1
- G2

Predice:

- G3 (nota final)

---

## Clasificación

Random Forest Classifier

Predice:

- Riesgo académico

---

## Clustering

K-Means (k=3)

Clusters:

- Bajo rendimiento
- Rendimiento medio
- Alto rendimiento

---

## Métricas

Regresión:

- MAE
- MSE
- R²

Clustering:

- Silhouette
- Davies-Bouldin
- Calinski-Harabasz

Clasificación:

- Accuracy
- Precision
- Recall
- F1

---

## Ejecutar proyecto

### Clonar

```bash

git clone https://github.com/tuusuario/proyecto.git

cd proyecto
