"""Lee y valida el CSV de disparadores de caso (verbos, preposiciones, rol gramatical)."""

import csv
import os

CASOS_VALIDOS = ("nominativ", "akkusativ", "dativ", "genitiv")
COLUMNAS_REQUERIDAS = ["texto_plantilla", "caso", "tipo", "disparador"]


class DisparadorInvalidoError(Exception):
    pass


def cargar_disparadores(ruta_csv):
    if not os.path.exists(ruta_csv):
        raise FileNotFoundError(f"No se encontró el CSV de disparadores: {ruta_csv}")

    with open(ruta_csv, encoding="utf-8-sig") as f:
        lector = csv.DictReader(f)
        faltantes = [c for c in COLUMNAS_REQUERIDAS if c not in (lector.fieldnames or [])]
        if faltantes:
            raise DisparadorInvalidoError(f"Faltan columnas en el CSV de disparadores: {faltantes}")
        disparadores = [_normalizar(fila, i) for i, fila in enumerate(lector, start=2)]

    if not disparadores:
        raise ValueError("El CSV de disparadores no tiene ninguna fila.")
    return disparadores


def _normalizar(fila, num_linea):
    texto = fila["texto_plantilla"].strip()
    caso = fila["caso"].strip().lower()

    if caso not in CASOS_VALIDOS:
        raise DisparadorInvalidoError(f"Línea {num_linea}: caso '{caso}' inválido.")
    if "{sustantivo}" not in texto:
        raise DisparadorInvalidoError(f"Línea {num_linea}: falta '{{sustantivo}}' en texto_plantilla.")
    if "___" not in texto:
        raise DisparadorInvalidoError(f"Línea {num_linea}: falta '___' en texto_plantilla.")

    return {
        "texto_plantilla": texto,
        "caso": caso,
        "tipo": fila["tipo"].strip(),
        "disparador": fila["disparador"].strip(),
    }
