"""Motor unificado de caso: usa disparadores (verbos, preposiciones, rol
gramatical) para armar una oración con un hueco y pedir el artículo correcto.

- Escritura libre: primero se pregunta el caso (opción múltiple),
  después se escribe el artículo (libre). Dos sub-respuestas, dos resultados.
- Opción múltiple: se pregunta el artículo directo, con distractores
  del mismo género (los que realmente se confunden entre sí).
"""

import random

from core.case_data import CASOS, CASO_LABEL, TABLA_DECLINACION, forma_esperada

TODAS_LAS_FORMAS = sorted(set(TABLA_DECLINACION.values()))


def _armar_oracion(disparador, sustantivo):
    return disparador["texto_plantilla"].replace("{sustantivo}", sustantivo["palabra_alemana"])


def _distractores_mismo_genero(genero, caso_correcto):
    correcto = forma_esperada(genero, caso_correcto)
    formas = {forma_esperada(genero, c) for c in CASOS}
    formas.discard(correcto)
    return list(formas)


def _opciones_articulo(genero, caso_correcto):
    correcto = forma_esperada(genero, caso_correcto)
    distractores = _distractores_mismo_genero(genero, caso_correcto)

    faltan = 3 - len(distractores)
    if faltan > 0:
        pool_extra = [f for f in TODAS_LAS_FORMAS if f != correcto and f not in distractores]
        distractores += random.sample(pool_extra, k=min(faltan, len(pool_extra)))

    opciones = distractores[:3] + [correcto]
    random.shuffle(opciones)
    return opciones


def preguntar_libre(disparador, sustantivo):
    """Devuelve (acerto_caso, acerto_articulo)."""
    caso_correcto = disparador["caso"]
    print(_armar_oracion(disparador, sustantivo))

    opciones_caso = list(CASOS)
    random.shuffle(opciones_caso)
    print("¿Qué caso es?")
    for i, caso in enumerate(opciones_caso, start=1):
        print(f"  {i}. {CASO_LABEL[caso]}")

    eleccion = input("> ").strip()
    try:
        caso_elegido = opciones_caso[int(eleccion) - 1]
    except (ValueError, IndexError):
        caso_elegido = None
    acerto_caso = caso_elegido == caso_correcto

    if acerto_caso:
        print("✅ Caso correcto\n")
    else:
        print(f"❌ Era: {CASO_LABEL[caso_correcto]}\n")

    esperado = forma_esperada(sustantivo["articulo"], caso_correcto)
    respuesta = input("Ahora el artículo:\n> ").strip().lower()
    acerto_articulo = respuesta == esperado

    if acerto_articulo:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")

    return acerto_caso, acerto_articulo


def preguntar_multiple(disparador, sustantivo):
    caso_correcto = disparador["caso"]
    esperado = forma_esperada(sustantivo["articulo"], caso_correcto)
    opciones = _opciones_articulo(sustantivo["articulo"], caso_correcto)

    print(_armar_oracion(disparador, sustantivo))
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
