"""Modo específico: adivinar el artículo (der/die/das) de un sustantivo."""

from core.validator import es_articulo_correcto

ARTICULOS = ("der", "die", "das")


def preguntar(palabra):
    if palabra["tipo"] != "sustantivo":
        return None  # no aplica, se filtra antes en main.py

    print(f"¿Artículo de: {palabra['palabra_alemana']}?  (der / die / das)")
    respuesta = input("> ")
    acerto = es_articulo_correcto(respuesta, palabra["articulo"])

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {palabra['articulo']} {palabra['palabra_alemana']}\n")

    return acerto
