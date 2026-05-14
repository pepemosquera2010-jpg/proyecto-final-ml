from flask import Flask, render_template, request, session, redirect

import joblib

# =========================================================
# 🔌 BASE DE DATOS
# =========================================================
from database.db import get_connection


# =========================================================
# 🔌 MODELO DE RED NEURONAL Y PLN
# =========================================================
modelo_nlp = joblib.load('modelo_nlp.pkl')
vectorizer_nlp = joblib.load('vectorizer_nlp.pkl')

# =========================================================
# 🧠 FUNCIÓN DE PREDICCIÓN PLN + RED NEURONAL
# =========================================================
def predecir_riesgo_texto(texto):
    X = vectorizer_nlp.transform([texto])
    pred = modelo_nlp.predict(X)[0]
    prob = modelo_nlp.predict_proba(X)[0].max()

    if pred == 1:
        etiqueta = "Riesgo Académico"
    else:
        etiqueta = "Sin Riesgo"

    return etiqueta, prob

# =========================================================
# 🤖 MODELO ML (Clasificación)
# =========================================================
from ml_service.model import (
    accuracy,
    precision,
    recall,
    f1
)


# =========================================================
# 📊 GRÁFICOS ML
# =========================================================
from ml_service.graphs import (
    grafico_confusion,
    grafico_clasificacion
)


# =========================================================
# 🗄 CREACIÓN DE TABLAS (Docker Init)
# =========================================================
def crear_tablas():

    db = get_connection()
    cursor = db.cursor()


    # -------------------------------------------------
    # Tabla usuarios
    # -------------------------------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios(
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100),
            email VARCHAR(100) UNIQUE,
            password VARCHAR(100),
            rol VARCHAR(20) DEFAULT 'user'
        )
    """)


    # -------------------------------------------------
    # Tabla estudiantes
    # -------------------------------------------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes(
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100),
            curso VARCHAR(100),
            nota FLOAT,
            horas_estudio FLOAT,
            prioridad VARCHAR(20),
            recomendacion TEXT,
            usuario_id INT
        )
    """)


    # -------------------------------------------------
    # Crear admin si no existe
    # -------------------------------------------------
    cursor.execute(
        "SELECT * FROM usuarios WHERE email=%s",
        ("admin@admin.com",)
    )

    admin = cursor.fetchone()

    if not admin:

        cursor.execute("""
            INSERT INTO usuarios
            (nombre,email,password,rol)
            VALUES (%s,%s,%s,%s)
        """, (
            "Administrador",
            "admin@admin.com",
            "1234",
            "admin"
        ))


    db.commit()
    db.close()


crear_tablas()



# =========================================================
# 🤖 API ML
# =========================================================
from ml_service.api import obtener_metricas


# =========================================================
# 🧠 IA RECOMENDACIONES
# =========================================================
from ml_service.recommendation import (
    generar_recomendacion,
    generar_plan
)


# =========================================================
# 📈 GRÁFICOS EXTRA
# =========================================================
from ml_service.graphs import (
    generar_grafico_notas,
    generar_grafico_clusters,
    grafico_metricas,
    grafico_prediccion,
    grafico_residual
)



# =========================================================
# 🚀 FLASK APP
# =========================================================
app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static"
)

app.secret_key = "clave_secreta"



# =========================================================
# 🔐 LOGIN
# =========================================================
@app.route("/login", methods=["GET", "POST"])
def login():

    db = get_connection()
    cursor = db.cursor()


    # Debug usuarios
    cursor.execute(
        "SELECT * FROM usuarios"
    )
    print(
        "USUARIOS DESDE FLASK:",
        cursor.fetchall()
    )


    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        print(
            "LOGIN INTENTO:",
            email,
            password
        )


        cursor.execute("""
            SELECT id,nombre,rol
            FROM usuarios
            WHERE email=%s
            AND password=%s
        """,(email,password))

        user = cursor.fetchone()

        print(
            "RESULTADO LOGIN:",
            user
        )


        if user:

            session["user_id"] = user[0]
            session["nombre"] = user[1]
            session["rol"] = user[2]

            return redirect(
                "/admin"
                if user[2] == "admin"
                else "/"
            )


    return render_template(
        "login.html"
    )



# =========================================================
# 🔒 LOGOUT
# =========================================================
@app.route("/logout")
def logout():

    session.clear()
    return redirect("/login")



# =========================================================
# 📝 REGISTER
# =========================================================
@app.route("/register", methods=["GET","POST"])
def register():

    db = get_connection()
    cursor = db.cursor()


    if request.method == "POST":

        nombre = request.form["nombre"]
        email = request.form["email"]
        password = request.form["password"]


        print(
            "Registrando:",
            nombre,
            email
        )


        cursor.execute("""
            INSERT INTO usuarios
            (nombre,email,password)
            VALUES(%s,%s,%s)
        """,(nombre,email,password))


        db.commit()

        print(
            "Usuario guardado correctamente"
        )


        cursor.execute(
            "SELECT * FROM usuarios"
        )

        print(
            cursor.fetchall()
        )

        return redirect(
            "/login"
        )


    return render_template(
        "register.html"
    )



# =========================================================
# 🧑‍💼 PANEL ADMIN
# =========================================================
@app.route("/admin")
def admin():

    if session.get("rol") != "admin":
        return redirect("/login")


    db = get_connection()
    cursor = db.cursor()


    # -------------------------------------------------
    # Datos estudiantes
    # -------------------------------------------------
    cursor.execute("""
        SELECT
            u.nombre,
            e.curso,
            e.nota,
            e.horas_estudio
        FROM estudiantes e
        JOIN usuarios u
        ON e.usuario_id = u.id
    """)

    datos = cursor.fetchall()



    # -------------------------------------------------
    # Total estudiantes
    # -------------------------------------------------
    cursor.execute(
        "SELECT COUNT(*) FROM estudiantes"
    )

    total = cursor.fetchone()[0]



    # -------------------------------------------------
    # Datos gráficos
    # -------------------------------------------------
    cursos = [d[1] for d in datos]
    notas = [float(d[2]) for d in datos]



    # -------------------------------------------------
    # Métricas ML
    # -------------------------------------------------
    metricas = obtener_metricas()

    mae = metricas["mae"]
    mse = metricas["mse"]
    r2 = metricas["r2"]

    silhouette = metricas["silhouette"]
    davies = metricas["davies"]
    calinski = metricas["calinski"]



    # -------------------------------------------------
    # Render Admin
    # -------------------------------------------------
    return render_template(
        "admin.html",

        datos=datos,
        total=total,


        # Clasificación supervisada
        accuracy=accuracy,
        precision=precision,
        recall=recall,
        f1=f1,


        # Gráficos
        grafico=generar_grafico_notas(
            cursos,
            notas
        ),

        grafico_cluster=
            generar_grafico_clusters(),

        grafico_metricas=
            grafico_metricas(),

        grafico_prediccion=
            grafico_prediccion(),

        grafico_residual=
            grafico_residual(),

        grafico_confusion=
            grafico_confusion(),

        grafico_clasificacion=
            grafico_clasificacion(),


        # Métricas
        mae=mae,
        mse=mse,
        r2=r2,

        silhouette=silhouette,
        davies=davies,
        calinski=calinski
    )



# =========================================================
# 🏠 PANEL USUARIO
# =========================================================
@app.route("/", methods=["GET","POST"])
def index():

    if not session.get("user_id"):
        return redirect("/login")


    db = get_connection()
    cursor = db.cursor()

    resultado = None



    # -------------------------------------------------
    # Registro + IA
    # -------------------------------------------------
    if request.method == "POST":

        nombre = request.form["nombre"]
        curso = request.form["curso"]

        nota = float(
            request.form["nota"]
        )

        horas = float(
            request.form["horas"]
        )


        prioridad,recomendacion = (
            generar_recomendacion(
                nota,
                horas
            )
        )

        plan = generar_plan(
            curso,
            prioridad
        )


        cursor.execute("""
            INSERT INTO estudiantes
            (
                nombre,
                curso,
                nota,
                horas_estudio,
                prioridad,
                recomendacion,
                usuario_id
            )
            VALUES
            (%s,%s,%s,%s,%s,%s,%s)
        """,(
            nombre,
            curso,
            nota,
            horas,
            prioridad,
            recomendacion,
            session["user_id"]
        ))

        db.commit()


        resultado = {
            "prioridad": prioridad,
            "recomendacion": recomendacion,
            "plan": plan
        }



    # -------------------------------------------------
    # Historial usuario
    # -------------------------------------------------
    cursor.execute("""
        SELECT
            nombre,
            curso,
            nota,
            horas_estudio,
            prioridad
        FROM estudiantes
        WHERE usuario_id=%s
    """,(session["user_id"],))

    historial = cursor.fetchall()



    return render_template(
        "index.html",
        resultado=resultado,
        historial=historial,
        nombre=session.get("nombre")
    )

# =========================================================
# 🚀 REDES NEURONALES
# =========================================================
@app.route('/analizar_comentario', methods=['GET', 'POST'])
def analizar_comentario():
    resultado = None
    confianza = None

    if request.method == 'POST':
        comentario = request.form['comentario']
        resultado, confianza = predecir_riesgo_texto(comentario)

    return render_template(
        'analizar_comentario.html',
        resultado=resultado,
        confianza=confianza
    )

# =========================================================
# 🚀 RUN
# =========================================================
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

