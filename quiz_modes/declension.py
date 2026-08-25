"""Modo declinación: artículo definido según género y caso (singular)."""

import random

from core.case_data import TABLA_DECLINACION, CASO_LABEL, forma_esperada


def preguntar_libre(palabra, caso):
    esperado = forma_esperada(palabra["articulo"], caso)
    print(f"{palabra['palabra_alemana']} ({CASO_LABEL[caso]}): ¿qué artículo?")
    respuesta = input("> ").strip().lower()
    acerto = respuesta == esperado

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado} {palabra['palabra_alemana']}\n")
    return acerto


def preguntar_multiple(palabra, caso):
    esperado = forma_esperada(palabra["articulo"], caso)
    todas_las_formas = sorted(set(TABLA_DECLINACION.values()))
    distractores_pool = [f for f in todas_las_formas if f != esperado]
    distractores = random.sample(distractores_pool, k=min(3, len(distractores_pool)))
    opciones = distractores + [esperado]
    random.shuffle(opciones)

    print(f"{palabra['palabra_alemana']} ({CASO_LABEL[caso]}): ¿qué artículo?")
    for i, opcion in enumerate(opciones, start=1):
        print(f"  {i}. {opcion}")

    eleccion = input("> ").strip()
    try:
        indice = int(eleccion) - 1
        acerto = opciones[indice] == esperado
    except (ValueError, IndexError):
        acerto = False

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado} {palabra['palabra_alemana']}\n")
    return acerto
