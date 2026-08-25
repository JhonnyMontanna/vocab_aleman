"""Punto de entrada del programa de repaso de vocabulario en alemán."""

import random

from core import config
from core.loader import cargar_vocabulario
from progress.tracker import cargar_progreso, guardar_progreso, registrar_resultado, peso_prioridad
from quiz_modes import free_text, multiple_choice, article_quiz
import stats


def elegir_palabras(vocabulario, progreso, cantidad):
    pesos = [peso_prioridad(progreso, p["id"], config.FACTOR_PRIORIDAD_FALLOS) for p in vocabulario]
    cantidad = cantidad or len(vocabulario)
    cantidad = min(cantidad, len(vocabulario))
    return random.choices(vocabulario, weights=pesos, k=cantidad) if cantidad < len(vocabulario) \
        else random.sample(vocabulario, k=len(vocabulario))


def sesion_mixta(vocabulario, progreso):
    palabras = elegir_palabras(vocabulario, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for palabra in palabras:
        modo = random.choice(["libre", "multiple"])
        if modo == "libre":
            acerto = free_text.preguntar(palabra, config.VALIDACION_ESTRICTA)
        else:
            acerto = multiple_choice.preguntar(palabra, vocabulario)

        registrar_resultado(progreso, palabra["id"], acerto)
        correctas += acerto

        if palabra["tipo"] == "sustantivo":
            acerto_articulo = article_quiz.preguntar(palabra)
            if acerto_articulo is not None:
                registrar_resultado(progreso, palabra["id"] + "|articulo", acerto_articulo)

    print(f"Sesión terminada: {correctas}/{len(palabras)} correctas.\n")


def menu():
    print("=== Repaso de vocabulario en alemán ===")
    print("1. Sesión de repaso (modo mixto)")
    print("2. Ver estadísticas")
    print("3. Salir")
    return input("> ").strip()


def main():
    vocabulario = cargar_vocabulario(config.RUTA_CSV)
    progreso = cargar_progreso(config.RUTA_PROGRESO)

    while True:
        opcion = menu()

        if opcion == "1":
            sesion_mixta(vocabulario, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "2":
            stats.mostrar_estadisticas(vocabulario)
        elif opcion == "3":
            print("¡Bis bald!")
            break
        else:
            print("Opción inválida.\n")


if __name__ == "__main__":
    main()
