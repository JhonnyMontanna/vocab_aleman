"""Modo conjugación: Präsens, Präteritum, Perfekt."""

import random

from core.validator import es_correcta
from core.verb_loader import PRONOMBRE_LABEL, forma_perfekt

TIEMPOS = ("presente", "preterito", "perfekt")
TIEMPO_LABEL = {
    "presente": "presente (Präsens)",
    "preterito": "pretérito (Präteritum)",
    "perfekt": "perfecto (Perfekt)",
}
TIEMPO_CORTO = {
    "presente": "presente",
    "preterito": "pretérito",
    "perfekt": "perfecto",
}


def _forma_esperada(verbo, pronombre, tiempo):
    if tiempo == "presente":
        return verbo[f"pr_{pronombre}"]
    if tiempo == "preterito":
        return verbo[f"pt_{pronombre}"]
    return forma_perfekt(verbo, pronombre)


def _texto_pregunta(verbo, pronombre, tiempo):
    etiqueta = f" (separable: {verbo['prefijo']})" if verbo["separable"] else ""
    return f"{PRONOMBRE_LABEL[pronombre]} ... ({verbo['infinitivo'].capitalize()}){etiqueta} {TIEMPO_CORTO[tiempo]}"


def preguntar_libre(verbo, pronombre, tiempo, validacion_estricta):
    esperado = _forma_esperada(verbo, pronombre, tiempo)
    print(_texto_pregunta(verbo, pronombre, tiempo))
    respuesta = input("> ")
    acerto = es_correcta(respuesta, esperado, validacion_estricta)

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")
    return acerto


def preguntar_multiple(verbo, pronombre, tiempo, pool):
    esperado = _forma_esperada(verbo, pronombre, tiempo)
    distractores_pool = [
        _forma_esperada(v, pronombre, tiempo) for v in pool if v["id"] != verbo["id"]
    ]
    distractores = random.sample(distractores_pool, k=min(3, len(distractores_pool)))
    opciones = distractores + [esperado]
    random.shuffle(opciones)

    print(_texto_pregunta(verbo, pronombre, tiempo))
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
