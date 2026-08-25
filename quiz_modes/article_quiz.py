"""Modo artículos: der/die/das, en formato múltiple (número) o escritura libre (palabra completa)."""

from core.validator import es_correcta

ARTICULOS = ("der", "die", "das")


def preguntar_multiple(palabra):
    print(f"¿Artículo de: {palabra['palabra_alemana']}?")
    for i, articulo in enumerate(ARTICULOS, start=1):
        print(f"  {i}. {articulo}")

    eleccion = input("> ").strip()
    try:
        articulo_elegido = ARTICULOS[int(eleccion) - 1]
    except (ValueError, IndexError):
        articulo_elegido = None

    acerto = articulo_elegido == palabra["articulo"]
    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {palabra['articulo']} {palabra['palabra_alemana']}\n")

    return acerto


def preguntar_libre(palabra, validacion_estricta):
    esperado = f"{palabra['articulo']} {palabra['palabra_alemana']}"
    respuesta = input(f"Escribe la palabra completa con su artículo: {palabra['palabra_alemana']}\n> ")
    acerto = es_correcta(respuesta, esperado, validacion_estricta)

    if acerto:
        print("✅ Correcto\n")
    else:
        print(f"❌ Era: {esperado}\n")

    return acerto
