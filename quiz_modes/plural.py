"""Modo plural: dado el sustantivo en singular, se pide/elige su forma plural."""

import random

from core.validator import es_correcta


def preguntar_libre(palabra, validacion_estricta):
    esperado = palabra["plural"]
    print(f"Plural de: {palabra['palabra_alemana']}")
    respuesta = input("> ")
    acerto = es_correcta(respuesta, esperado, validacion_estricta)

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")
    return acerto


def preguntar_multiple(palabra, pool):
    esperado = palabra["plural"]
    distractores_pool = [p["plural"] for p in pool if p["id"] != palabra["id"] and p["plural"]]
    distractores = random.sample(distractores_pool, k=min(3, len(distractores_pool)))
    opciones = distractores + [esperado]
    random.shuffle(opciones)

    print(f"Plural de: {palabra['palabra_alemana']}")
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
        print(f"❌ Era: {esperado}\n")
    return acerto
