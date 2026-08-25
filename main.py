"""Punto de entrada del programa de repaso de vocabulario en alemán."""

import random

from core import config
from core.loader import cargar_vocabulario
from core.verb_loader import cargar_verbos, PRONOMBRES
from core.session_setup import (
    elegir_direccion, elegir_formato, elegir_tipos, elegir_tiempos, elegir_casos, filtrar_por_tipo,
)
from progress.tracker import cargar_progreso, guardar_progreso, registrar_resultado, peso_prioridad
from quiz_modes import free_text, multiple_choice, article_quiz, conjugation, plural, declension
import stats


def elegir_palabras(pool, progreso, cantidad):
    pesos = [peso_prioridad(progreso, p["id"], config.FACTOR_PRIORIDAD_FALLOS) for p in pool]
    cantidad = min(cantidad or len(pool), len(pool))
    if cantidad < len(pool):
        return random.choices(pool, weights=pesos, k=cantidad)
    return random.sample(pool, k=len(pool))


def sesion_vocabulario(vocabulario, progreso):
    tipos = elegir_tipos(vocabulario)
    pool = filtrar_por_tipo(vocabulario, tipos)
    direccion_sesion = elegir_direccion()
    formato_sesion = elegir_formato()

    palabras = elegir_palabras(pool, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for palabra in palabras:
        direccion = random.choice(["es_de", "de_es"]) if direccion_sesion == "mixto" else direccion_sesion
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto = free_text.preguntar(palabra, config.VALIDACION_ESTRICTA, direccion)
        else:
            acerto = multiple_choice.preguntar(palabra, pool, direccion)

        registrar_resultado(progreso, palabra["id"], acerto)
        correctas += acerto

    print(f"Sesión terminada: {correctas}/{len(palabras)} correctas.\n")


def sesion_articulos(vocabulario, progreso):
    sustantivos = [p for p in vocabulario if p["tipo"] == "sustantivo"]
    if not sustantivos:
        print("No hay sustantivos en el vocabulario.\n")
        return

    formato_sesion = elegir_formato()
    palabras = elegir_palabras(sustantivos, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for palabra in palabras:
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion
        if formato == "libre":
            acerto = article_quiz.preguntar_libre(palabra, config.VALIDACION_ESTRICTA)
        else:
            acerto = article_quiz.preguntar_multiple(palabra)

        registrar_resultado(progreso, palabra["id"] + "|articulo", acerto)
        correctas += acerto

    print(f"Sesión terminada: {correctas}/{len(palabras)} correctas.\n")


def sesion_conjugacion(verbos, progreso):
    tiempos = elegir_tiempos()
    formato_sesion = elegir_formato()

    verbos_sesion = elegir_palabras(verbos, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for verbo in verbos_sesion:
        pronombre = random.choice(PRONOMBRES)
        tiempo = random.choice(tiempos)
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto = conjugation.preguntar_libre(verbo, pronombre, tiempo, config.VALIDACION_ESTRICTA)
        else:
            acerto = conjugation.preguntar_multiple(verbo, pronombre, tiempo, verbos)

        registrar_resultado(progreso, f"{verbo['id']}|{tiempo}|{pronombre}", acerto)
        correctas += acerto

    print(f"Sesión terminada: {correctas}/{len(verbos_sesion)} correctas.\n")


def sesion_plurales(vocabulario, progreso):
    sustantivos = [p for p in vocabulario if p["tipo"] == "sustantivo"]
    if not sustantivos:
        print("No hay sustantivos en el vocabulario.\n")
        return

    formato_sesion = elegir_formato()
    palabras = elegir_palabras(sustantivos, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for palabra in palabras:
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion
        if formato == "libre":
            acerto = plural.preguntar_libre(palabra, config.VALIDACION_ESTRICTA)
        else:
            acerto = plural.preguntar_multiple(palabra, sustantivos)

        registrar_resultado(progreso, palabra["id"] + "|plural", acerto)
        correctas += acerto

    print(f"Sesión terminada: {correctas}/{len(palabras)} correctas.\n")


def sesion_declinacion(vocabulario, progreso):
    sustantivos = [p for p in vocabulario if p["tipo"] == "sustantivo"]
    if not sustantivos:
        print("No hay sustantivos en el vocabulario.\n")
        return

    casos = elegir_casos()
    formato_sesion = elegir_formato()
    palabras = elegir_palabras(sustantivos, progreso, config.PALABRAS_POR_SESION)
    correctas = 0

    for palabra in palabras:
        caso = random.choice(casos)
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto = declension.preguntar_libre(palabra, caso)
        else:
            acerto = declension.preguntar_multiple(palabra, caso)

        registrar_resultado(progreso, f"{palabra['id']}|declinacion|{caso}", acerto)
        correctas += acerto

    print(f"Sesión terminada: {correctas}/{len(palabras)} correctas.\n")


def menu():
    print("=== Repaso de vocabulario en alemán ===")
    print("1. Sesión de vocabulario")
    print("2. Sesión de artículos (der/die/das)")
    print("3. Sesión de conjugación de verbos")
    print("4. Sesión de plurales")
    print("5. Sesión de declinación (Nom/Akk/Dat/Gen)")
    print("6. Ver estadísticas")
    print("7. Salir")
    return input("> ").strip()


def main():
    vocabulario = cargar_vocabulario(config.RUTA_CSV)
    verbos = cargar_verbos(config.RUTA_CSV_VERBOS)
    progreso = cargar_progreso(config.RUTA_PROGRESO)

    while True:
        opcion = menu()

        if opcion == "1":
            sesion_vocabulario(vocabulario, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "2":
            sesion_articulos(vocabulario, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "3":
            sesion_conjugacion(verbos, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "4":
            sesion_plurales(vocabulario, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "5":
            sesion_declinacion(vocabulario, progreso)
            guardar_progreso(config.RUTA_PROGRESO, progreso)
        elif opcion == "6":
            stats.mostrar_estadisticas(vocabulario)
        elif opcion == "7":
            print("¡Bis bald!")
            break
        else:
            print("Opción inválida.\n")


if __name__ == "__main__":
    main()
