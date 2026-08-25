"""Muestra un resumen del progreso guardado."""

from core import config
from progress.tracker import cargar_progreso


def mostrar_estadisticas(vocabulario):
    progreso = cargar_progreso(config.RUTA_PROGRESO)
    palabras_por_id = {p["id"]: p for p in vocabulario}

    if not progreso["palabras"]:
        print("Todavía no hay estadísticas. Haz una sesión primero.\n")
        return

    filas = []
    for id_palabra, datos in progreso["palabras"].items():
        palabra = palabras_por_id.get(id_palabra)
        nombre = palabra["palabra_alemana"] if palabra else id_palabra
        filas.append((nombre, datos["aciertos"], datos["fallos"]))

    filas.sort(key=lambda f: f[2], reverse=True)  # más fallos primero

    print(f"{'Palabra':<25}{'Aciertos':<10}{'Fallos':<10}")
    for nombre, aciertos, fallos in filas:
        print(f"{nombre:<25}{aciertos:<10}{fallos:<10}")
    print()
