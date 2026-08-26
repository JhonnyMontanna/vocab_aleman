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
GENEROS = ("der", "die", "das")

CASO_ABREV = {"nominativ": "Nom", "akkusativo": "Akk", "akkusativ": "Akk", "dativ": "Dat", "genitiv": "Gen"}
GENERO_ABREV = {"der": "masc", "die": "fem", "das": "neutro"}

TODOS_LOS_PARES = [(forma_esperada(g, c), g, c) for g in GENEROS for c in CASOS]


def _armar_oracion(disparador, sustantivo):
    return disparador["texto_plantilla"].replace("{sustantivo}", sustantivo["palabra_alemana"])


def _distractores_mismo_genero(genero, caso_correcto):
    correcto = forma_esperada(genero, caso_correcto)
    vistos = {correcto}
    resultado = []
    for caso in CASOS:
        if caso == caso_correcto:
            continue
        forma = forma_esperada(genero, caso)
        if forma in vistos:
            continue
        vistos.add(forma)
        resultado.append((forma, genero, caso))
    return resultado


def _opciones_articulo(genero, caso_correcto):
    correcto = (forma_esperada(genero, caso_correcto), genero, caso_correcto)
    distractores = _distractores_mismo_genero(genero, caso_correcto)

    usados = {correcto[0]} | {d[0] for d in distractores}
    faltan = 3 - len(distractores)
    if faltan > 0:
        vistos_extra = {}
        for triple in TODOS_LOS_PARES:
            if triple[0] not in usados:
                vistos_extra.setdefault(triple[0], triple)
        pool_extra = list(vistos_extra.values())
        distractores += random.sample(pool_extra, k=min(faltan, len(pool_extra)))

    opciones = distractores[:3] + [correcto]
    random.shuffle(opciones)
    return opciones


def _etiqueta(triple):
    forma, genero, caso = triple
    return f"({CASO_ABREV[caso]})({GENERO_ABREV[genero]}) {forma}"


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
        print(f"  {i}. {_etiqueta(opcion)}")

    eleccion = input("> ").strip()
    try:
        indice = int(eleccion) - 1
        acerto = opciones[indice][0] == esperado
    except (ValueError, IndexError):
        acerto = False

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")

    return acerto
