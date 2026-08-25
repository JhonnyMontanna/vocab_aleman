"""Modo escritura libre: ES->DE o DE->ES."""

import random
from core.validator import es_correcta


def preguntar(palabra, validacion_estricta):
    direccion_es_a_de = random.choice([True, False])

    if direccion_es_a_de:
        pregunta = palabra["traduccion_es"]
        esperado = palabra["palabra_alemana"]
        idioma_respuesta = "alemán"
    else:
        pregunta = palabra["palabra_alemana"]
        esperado = palabra["traduccion_es"]
        idioma_respuesta = "español"

    respuesta = input(f"Traduce a {idioma_respuesta}: {pregunta}\n> ")
    acerto = es_correcta(respuesta, esperado, validacion_estricta)

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")

    return acerto
