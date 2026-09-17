"""Punto de entrada del programa de repaso de vocabulario en alemán."""

import random

from core import config
from core.loader import cargar_vocabulario
from core.verb_loader import cargar_verbos, PRONOMBRES
from core.trigger_loader import cargar_disparadores
from core.session_setup import (
    elegir_direccion, elegir_formato, elegir_tipos, elegir_tiempos, elegir_casos,
    elegir_categorias, filtrar_por_categoria, elegir_cantidad, filtrar_por_tipo,
)
from progress.tracker import cargar_progreso, guardar_progreso, registrar_resultado, peso_prioridad
from core.mastery import ejecutar_dominio
from quiz_modes import free_text, multiple_choice, article_quiz, conjugation, plural, declension
import stats


def elegir_palabras(pool, progreso, cantidad):
    pesos = [peso_prioridad(progreso, p["id"], config.FACTOR_PRIORIDAD_FALLOS) for p in pool]
    cantidad = min(cantidad or len(pool), len(pool))
    if cantidad < len(pool):
        return random.choices(pool, weights=pesos, k=cantidad)
    return random.sample(pool, k=len(pool))


def sesion_vocabulario(vocabulario, progreso):
    categorias = elegir_categorias(vocabulario)
    pool_categoria = filtrar_por_categoria(vocabulario, categorias)
    tipos = elegir_tipos(pool_categoria)
    pool = filtrar_por_tipo(pool_categoria, tipos)
    direccion_sesion = elegir_direccion()
    formato_sesion = elegir_formato()
    cantidad = elegir_cantidad(len(pool))

    palabras = elegir_palabras(pool, progreso, cantidad)

    def preguntar(palabra):
        direccion = random.choice(["es_de", "de_es"]) if direccion_sesion == "mixto" else direccion_sesion
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto = free_text.preguntar(palabra, config.VALIDACION_ESTRICTA, direccion)
        else:
            acerto = multiple_choice.preguntar(palabra, pool, direccion)

        registrar_resultado(progreso, palabra["id"], acerto)
        return acerto

    total_preguntas, total_aciertos = ejecutar_dominio(palabras, lambda p: p["id"], preguntar)
    print(f"Sesión terminada: {len(palabras)} palabras dominadas en {total_preguntas} preguntas "
          f"({total_aciertos}/{total_preguntas} aciertos).\n")


def sesion_articulos(vocabulario, progreso):
    categorias = elegir_categorias(vocabulario)
    pool_categoria = filtrar_por_categoria(vocabulario, categorias)
    sustantivos = [p for p in pool_categoria if p["tipo"] == "sustantivo"]
    if not sustantivos:
        print("No hay sustantivos en esa categoría.\n")
        return

    formato_sesion = elegir_formato()
    cantidad = elegir_cantidad(len(sustantivos))
    palabras = elegir_palabras(sustantivos, progreso, cantidad)

    def preguntar(palabra):
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion
        if formato == "libre":
            acerto = article_quiz.preguntar_libre(palabra, config.VALIDACION_ESTRICTA)
        else:
            acerto = article_quiz.preguntar_multiple(palabra)

        registrar_resultado(progreso, palabra["id"] + "|articulo", acerto)
        return acerto

    total_preguntas, total_aciertos = ejecutar_dominio(palabras, lambda p: p["id"], preguntar)
    print(f"Sesión terminada: {len(palabras)} palabras dominadas en {total_preguntas} preguntas "
          f"({total_aciertos}/{total_preguntas} aciertos).\n")


def sesion_conjugacion(verbos, progreso):
    tiempos = elegir_tiempos()
    formato_sesion = elegir_formato()
    cantidad = elegir_cantidad(len(verbos))

    verbos_sesion = elegir_palabras(verbos, progreso, cantidad)

    def preguntar(verbo):
        pronombre = random.choice(PRONOMBRES)
        tiempo = random.choice(tiempos)
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto = conjugation.preguntar_libre(verbo, pronombre, tiempo, config.VALIDACION_ESTRICTA)
        else:
            acerto = conjugation.preguntar_multiple(verbo, pronombre, tiempo, verbos)

        registrar_resultado(progreso, f"{verbo['id']}|{tiempo}|{pronombre}", acerto)
        return acerto

    total_preguntas, total_aciertos = ejecutar_dominio(verbos_sesion, lambda v: v["id"], preguntar)
    print(f"Sesión terminada: {len(verbos_sesion)} verbos dominados en {total_preguntas} preguntas "
          f"({total_aciertos}/{total_preguntas} aciertos).\n")


def sesion_plurales(vocabulario, progreso):
    categorias = elegir_categorias(vocabulario)
    pool_categoria = filtrar_por_categoria(vocabulario, categorias)
    sustantivos = [p for p in pool_categoria if p["tipo"] == "sustantivo" and p["plural"]]
    if not sustantivos:
        print("No hay sustantivos con plural en esa categoría.\n")
        return

    formato_sesion = elegir_formato()
    cantidad = elegir_cantidad(len(sustantivos))
    palabras = elegir_palabras(sustantivos, progreso, cantidad)

    def preguntar(palabra):
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion
        if formato == "libre":
            acerto = plural.preguntar_libre(palabra, config.VALIDACION_ESTRICTA)
        else:
            acerto = plural.preguntar_multiple(palabra, sustantivos)

        registrar_resultado(progreso, palabra["id"] + "|plural", acerto)
        return acerto

    total_preguntas, total_aciertos = ejecutar_dominio(palabras, lambda p: p["id"], preguntar)
    print(f"Sesión terminada: {len(palabras)} palabras dominadas en {total_preguntas} preguntas "
          f"({total_aciertos}/{total_preguntas} aciertos).\n")


def sesion_declinacion(vocabulario, progreso, disparadores):
    categorias = elegir_categorias(vocabulario)
    pool_categoria = filtrar_por_categoria(vocabulario, categorias)
    sustantivos = [p for p in pool_categoria if p["tipo"] == "sustantivo"]
    if not sustantivos:
        print("No hay sustantivos en esa categoría.\n")
        return

    casos = elegir_casos()
    disparadores_filtrados = [d for d in disparadores if d["caso"] in casos]
    if not disparadores_filtrados:
        print("Ningún disparador tiene esos casos, se usan todos.\n")
        disparadores_filtrados = disparadores

    formato_sesion = elegir_formato()
    cantidad = elegir_cantidad(len(sustantivos))
    palabras = elegir_palabras(sustantivos, progreso, cantidad)

    def preguntar(sustantivo):
        disparador = random.choice(disparadores_filtrados)
        formato = random.choice(["libre", "multiple"]) if formato_sesion == "mixto" else formato_sesion

        if formato == "libre":
            acerto_caso, acerto_articulo = declension.preguntar_libre(disparador, sustantivo)
            registrar_resultado(progreso, f"{sustantivo['id']}|caso", acerto_caso)
            registrar_resultado(progreso, f"{sustantivo['id']}|declinacion|{disparador['caso']}", acerto_articulo)
            return acerto_caso and acerto_articulo
        else:
            acerto = declension.preguntar_multiple(disparador, sustantivo)
            registrar_resultado(progreso, f"{sustantivo['id']}|declinacion|{disparador['caso']}", acerto)
            return acerto

    total_preguntas, total_aciertos = ejecutar_dominio(palabras, lambda p: p["id"], preguntar)
    print(f"Sesión terminada: {len(palabras)} palabras dominadas en {total_preguntas} preguntas "
          f"({total_aciertos}/{total_preguntas} aciertos).\n")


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
    disparadores = cargar_disparadores(config.RUTA_CSV_DISPARADORES)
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
            sesion_declinacion(vocabulario, progreso, disparadores)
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
