# Experimentos de entrenamiento

---

## Experimento 1

Modelo:
Random Forest

Parámetros:

- n_estimators=100
- max_depth=8

Resultados:
MAE: 1.48
R2: 0.78

Observación:
Subajuste moderado.

---

## Experimento 2

Modelo:
Random Forest

Parámetros:

- n_estimators=200
- max_depth=10

Resultados:
MAE: 1.21
R2: 0.84

Observación:
Mejor generalización.
Modelo elegido.

---

## Experimento 3

Modelo:
Decision Tree

Resultados:
R2:0.69

Problema:
Sobreajuste.

Descartado.

---

## Validación

Partición:
80/20

Prueba adicional:
K-Fold Cross Validation (5 folds)

Resultado promedio:
0.82
