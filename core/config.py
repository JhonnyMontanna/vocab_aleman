"""Configuración global del programa."""

# Validación de respuestas escritas: True = estricta (mayúsculas/umlauts exactos)
# False = flexible (ignora may/min, acepta ss por ß, ignora tildes)
VALIDACION_ESTRICTA = False

# Rutas
RUTA_CSV = "data/vocabulario.csv"
RUTA_CSV_VERBOS = "data/verbos.csv"
RUTA_CSV_DISPARADORES = "data/disparadores.csv"
RUTA_PROGRESO = "progress/progress.json"

# Cuántas palabras se preguntan por sesión (None = todas)
PALABRAS_POR_SESION = 15

# Peso extra que reciben las palabras falladas al elegir qué preguntar
FACTOR_PRIORIDAD_FALLOS = 3
