"""Modo opción múltiple: ES->DE o DE->ES, distractores del resto del vocabulario."""

import random


def preguntar(palabra, todas_las_palabras):
    direccion_es_a_de = random.choice([True, False])
    campo_pregunta = "traduccion_es" if direccion_es_a_de else "palabra_alemana"
    campo_respuesta = "palabra_alemana" if direccion_es_a_de else "traduccion_es"
    idioma_respuesta = "alemán" if direccion_es_a_de else "español"

    correcta = palabra[campo_respuesta]
    distractores_pool = [p[campo_respuesta] for p in todas_las_palabras if p["id"] != palabra["id"]]
    distractores = random.sample(distractores_pool, k=min(3, len(distractores_pool)))

    opciones = distractores + [correcta]
    random.shuffle(opciones)

    print(f"Traduce a {idioma_respuesta}: {palabra[campo_pregunta]}")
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
