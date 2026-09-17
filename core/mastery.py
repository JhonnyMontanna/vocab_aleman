"""Modo dominio: en vez de una tanda fija de preguntas con calificación al
final, cada palabra se repite (no inmediatamente, sino más adelante en la
fila) hasta acertarla 2 veces seguidas. Al fallar, la racha se reinicia.
"""

from collections import deque


def ejecutar_dominio(items, id_fn, preguntar_fn, racha_objetivo=2):
    """
    items: lista inicial de elementos a dominar.
    id_fn(item): clave hashable para llevar la racha de cada uno.
    preguntar_fn(item): hace la pregunta, registra el resultado, y devuelve
        True/False según si se acertó.
    Devuelve (total_preguntas_hechas, total_aciertos).
    """
    cola = deque(items)
    rachas = {}
    total_preguntas = 0
    total_aciertos = 0

    while cola:
        item = cola.popleft()
        acierto = preguntar_fn(item)
        total_preguntas += 1

        clave = id_fn(item)
        if acierto:
            total_aciertos += 1
            rachas[clave] = rachas.get(clave, 0) + 1
            if rachas[clave] < racha_objetivo:
                cola.append(item)
        else:
            rachas[clave] = 0
            cola.append(item)

    return total_preguntas, total_aciertos
