"""Modo escritura libre: dirección la decide quien llama (es_de / de_es)."""

from core.validator import es_correcta


def preguntar(palabra, validacion_estricta, direccion):
    if direccion == "es_de":
        pregunta, esperado, idioma_respuesta = palabra["traduccion_es"], palabra["palabra_alemana"], "alemán"
    else:
        pregunta, esperado, idioma_respuesta = palabra["palabra_alemana"], palabra["traduccion_es"], "español"

    respuesta = input(f"[{palabra['tipo']}] Traduce a {idioma_respuesta}: {pregunta}\n> ")
    acerto = es_correcta(respuesta, esperado, validacion_estricta)

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")

    return acerto
