import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Datos de ejemplo (se podrá agregar más frases)
comentarios = [
    "Estoy muy estresado y no puedo estudiar",
    "No entiendo matemáticas",
    "Tengo muchas faltas y estoy preocupado",
    "Estoy desmotivado",
    "No logro organizar mi tiempo",
    "Voy bien en mis cursos",
    "Estoy motivado y estudio todos los días",
    "Entiendo las clases y saco buenas notas",
    "Me siento organizado",
    "Tengo buen rendimiento"
]
# 1 = Riesgo, 0 = No riesgo
labels = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]

# Convertir texto a números con TF-IDF
vectorizer = TfidfVectorizer(stop_words=None)
X = vectorizer.fit_transform(comentarios)

# Separar datos
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.2, random_state=42
)

# Red neuronal multicapa
model = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    activation='relu',
    max_iter=500,
    random_state=42
)
# Entrenar
model.fit(X_train, y_train)

# Evaluar
pred = model.predict(X_test)
print(classification_report(y_test, pred))

# Guardar modelo y vectorizador
joblib.dump(model, 'modelo_nlp.pkl')
joblib.dump(vectorizer, 'vectorizer_nlp.pkl')

print('Modelo NLP entrenado y guardado correctamente.')

# =========================================================
# FUNCION PARA LO DE LA RED NUERONAL
# =========================================================
def predecir_riesgo_texto(comentario):
    X = vectorizer_nlp.transform([comentario])
    pred = modelo_nlp.predict(X)[0]
    prob = modelo_nlp.predict_proba(X)[0]
    confianza = max(prob)

    if pred == 1:
        return 'Riesgo académico', confianza
    else:
        return 'Sin riesgo académico', confianza