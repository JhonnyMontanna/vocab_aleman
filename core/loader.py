"""Lee y valida el CSV de vocabulario."""

import csv
import os

COLUMNAS_REQUERIDAS = [
    "palabra_alemana",
    "articulo",
    "traduccion_es",
    "tipo",
    "categoria",
    "ejemplo_aleman",
    "plural",
]


class PalabraInvalidaError(Exception):
    pass


def cargar_vocabulario(ruta_csv):
    """Devuelve una lista de dicts, uno por palabra, desde el CSV."""
    if not os.path.exists(ruta_csv):
        raise FileNotFoundError(f"No se encontró el CSV: {ruta_csv}")

    with open(ruta_csv, encoding="utf-8") as f:
        lector = csv.DictReader(f)
        _validar_columnas(lector.fieldnames)
        palabras = [_normalizar_fila(fila, i) for i, fila in enumerate(lector, start=2)]

    if not palabras:
        raise ValueError("El CSV no tiene ninguna palabra.")

    return palabras


def _validar_columnas(fieldnames):
    faltantes = [c for c in COLUMNAS_REQUERIDAS if c not in (fieldnames or [])]
    if faltantes:
        raise PalabraInvalidaError(f"Faltan columnas en el CSV: {faltantes}")


def _normalizar_fila(fila, num_linea):
    palabra = fila["palabra_alemana"].strip()
    traduccion = fila["traduccion_es"].strip()
    if not palabra or not traduccion:
        raise PalabraInvalidaError(
            f"Línea {num_linea}: palabra_alemana y traduccion_es son obligatorias."
        )

    tipo = fila["tipo"].strip().lower()
    articulo = fila["articulo"].strip().lower()
    plural = fila["plural"].strip()
    if tipo == "sustantivo" and articulo not in ("der", "die", "das"):
        raise PalabraInvalidaError(
            f"Línea {num_linea}: sustantivo '{palabra}' sin articulo der/die/das válido."
        )
    if tipo == "sustantivo" and not plural:
        raise PalabraInvalidaError(
            f"Línea {num_linea}: sustantivo '{palabra}' sin plural."
        )

    return {
        "palabra_alemana": palabra,
        "articulo": articulo,
        "traduccion_es": traduccion,
        "tipo": tipo,
        "categoria": fila["categoria"].strip(),
        "ejemplo_aleman": fila["ejemplo_aleman"].strip(),
        "plural": plural,
        # id estable para llevar el progreso aunque cambie el orden del CSV
        "id": f"{palabra.lower()}|{traduccion.lower()}",
    }
