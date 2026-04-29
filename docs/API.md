# Documentación de API

Sistema Inteligente de Recomendación Académica con Machine Learning

---

## Base URL

```http
http://localhost:5000
```

---

## Autenticación

La aplicación utiliza autenticación por sesiones con Flask.

Usuarios por defecto:

Administrador:

Email:
<admin@admin.com>

Password:
1234

---

## Endpoints

---

## 1. Registro de usuario

Endpoint:

```http
POST /register
```

Descripción:

Permite registrar nuevos usuarios.

Parámetros:

| Campo | Tipo | Descripción |

|---|---|---|
nombre | string | Nombre del usuario |
email | string | Correo único |
password | string | Contraseña |

Ejemplo Request:

```json
{
"nombre":"Pedro",
"email":"pedro@test.com",
"password":"1234"
}
```

Respuesta:

```http
302 Redirect -> /login
```

---

## 2. Login

```http
POST /login
```

Parámetros:

```json
{
"email":"admin@admin.com",
"password":"1234"
}
```

Comportamiento:

- Usuario admin → redirige /admin
- Usuario normal → redirige /

---

## 3. Dashboard Usuario

```http
GET /
```

Descripción:

Visualiza:

- historial de estudiantes
- recomendaciones
- plan de estudio
- predicción ML

Requiere sesión iniciada.

---

## 4. Registrar evaluación académica

```http
POST /
```

Parámetros:

| Campo | Tipo |

|---|---|
nombre | string |
curso | string |
nota | float |
horas | float |

Proceso interno:

- Predicción Random Forest
- Clustering K-Means
- Generación de recomendaciones
- Generación plan estudio

Ejemplo:

```json
{
"nombre":"Juan",
"curso":"Matemática",
"nota":13,
"horas":4
}
```

Respuesta:

Prioridad:

- Alta
- Media
- Baja

Además devuelve:

- recomendaciones personalizadas
- plan de estudio

---

## 5. Dashboard Administrador

```http
GET /admin
```

Visualiza:

- métricas ML
- clustering
- clasificación supervisada
- gráficas
- historial estudiantes

Métricas expuestas:

Regresión:

- MAE
- MSE
- R2

Clustering:

- Silhouette
- Davies-Bouldin
- Calinski-Harabasz

Clasificación:

- Accuracy
- Precision
- Recall
- F1 Score

---

## 6. Logout

```http
GET /logout
```

Cierra sesión.

---

## Arquitectura del Endpoint

Frontend
↓
Flask Routes
↓
Servicios ML
↓
Modelo Random Forest + KMeans
↓
MySQL

---

## Tecnologías

- Flask
- Python
- Scikit-learn
- MySQL
- Docker
- Matplotlib
- Seaborn

---

## Ejecución con Docker

```bash
docker compose up --build
```

Aplicación:

```http
http://localhost:5000
```

---

## Contenedores

Servicios:

- flask_app
- mysql_db

---

## Reproducibilidad

Proyecto dockerizado para ejecución idéntica en cualquier entorno.
