"""Modo opción múltiple: dirección la decide quien llama (es_de / de_es)."""

import random


def preguntar(palabra, pool, direccion):
    if direccion == "es_de":
        campo_pregunta, campo_respuesta, idioma_respuesta = "traduccion_es", "palabra_alemana", "alemán"
    else:
        campo_pregunta, campo_respuesta, idioma_respuesta = "palabra_alemana", "traduccion_es", "español"

    correcta = palabra[campo_respuesta]
    distractores_pool = [p[campo_respuesta] for p in pool if p["id"] != palabra["id"]]
    distractores = random.sample(distractores_pool, k=min(3, len(distractores_pool)))

    opciones = distractores + [correcta]
    random.shuffle(opciones)

    print(f"[{palabra['tipo']}] Traduce a {idioma_respuesta}: {palabra[campo_pregunta]}")
    for i, opcion in enumerate(opciones, start=1):
        print(f"  {i}. {opcion}")

    eleccion = input("> ").strip()
    try:
        indice = int(eleccion) - 1
        acerto = opciones[indice] == correcta
    except (ValueError, IndexError):
        acerto = False

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {correcta}\n")

    return acerto
