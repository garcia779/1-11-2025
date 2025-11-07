from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Correos de entrenamiento
correos = [
    "¡Gana dinero rápido desde casa!",
    "Reunión de equipo mañana a las 10am",
    "Oferta limitada, haz clic aquí",
    "Informe mensual adjunto",
    "100% garantizado, sin riesgo",
    "Compra ahora y recibe un bono",
    "Recordatorio: cita médica a las 3pm",
    "Tu cuenta ha sido bloqueada, verifica ahora",
    "Descuento exclusivo solo por hoy",
    "Agenda de clases para la próxima semana"
]

# Etiquetas: 1 = spam, 0 = no spam
etiquetas = [1, 0, 1, 0, 1, 1, 0, 1, 1, 0]

# Crear el modelo
modelo = make_pipeline(CountVectorizer(), MultinomialNB())
modelo.fit(correos, etiquetas)

# Nuevos correos para probar
nuevos_correos = [
    "Haz clic aquí para ganar dinero",
    "Nos vemos en la reunión de padres",
    "Tu tarjeta de crédito ha sido bloqueada",
    "Promoción especial: compra sin riesgo",
    "Recordatorio: entrega de proyecto mañana"
]

# Predicción
predicciones = modelo.predict(nuevos_correos)

# Mostrar resultados
for correo, pred in zip(nuevos_correos, predicciones):
    resultado = "Es spam" if pred == 1 else "No es spam"
    print(f"📩 \"{correo}\" → {resultado}")