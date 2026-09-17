"""Lee y valida el CSV de verbos (Präsens, Präteritum, Perfekt)."""

import csv
import os

PRONOMBRES = ["ich", "du", "er", "wir", "ihr", "sie"]
PRONOMBRE_LABEL = {
    "ich": "ich", "du": "du", "er": "er/sie/es",
    "wir": "wir", "ihr": "ihr", "sie": "sie/Sie",
}

# Conjugación de los auxiliares (fija, no va en el CSV)
AUXILIAR_CONJUGADO = {
    "haben": {"ich": "habe", "du": "hast", "er": "hat", "wir": "haben", "ihr": "habt", "sie": "haben"},
    "sein": {"ich": "bin", "du": "bist", "er": "ist", "wir": "sind", "ihr": "seid", "sie": "sind"},
}

COLUMNAS_REQUERIDAS = (
    ["infinitivo", "traduccion_es", "auxiliar", "participio"]
    + [f"pr_{p}" for p in PRONOMBRES]
    + [f"pt_{p}" for p in PRONOMBRES]
    + ["separable", "prefijo"]
)


class VerboInvalidoError(Exception):
    pass


def cargar_verbos(ruta_csv):
    if not os.path.exists(ruta_csv):
        raise FileNotFoundError(f"No se encontró el CSV de verbos: {ruta_csv}")

    with open(ruta_csv, encoding="utf-8-sig") as f:
        lector = csv.DictReader(f)
        faltantes = [c for c in COLUMNAS_REQUERIDAS if c not in (lector.fieldnames or [])]
        if faltantes:
            raise VerboInvalidoError(f"Faltan columnas en el CSV de verbos: {faltantes}")
        verbos = [_normalizar(fila, i) for i, fila in enumerate(lector, start=2)]

    if not verbos:
        raise ValueError("El CSV de verbos no tiene ningún verbo.")
    return verbos


def _normalizar(fila, num_linea):
    infinitivo = fila["infinitivo"].strip()
    auxiliar = fila["auxiliar"].strip().lower()

    if not infinitivo:
        raise VerboInvalidoError(f"Línea {num_linea}: infinitivo vacío.")
    if auxiliar not in AUXILIAR_CONJUGADO:
        raise VerboInvalidoError(f"Línea {num_linea}: auxiliar '{auxiliar}' inválido (debe ser haben/sein).")

    verbo = {
        "infinitivo": infinitivo,
        "traduccion_es": fila["traduccion_es"].strip(),
        "auxiliar": auxiliar,
        "participio": fila["participio"].strip(),
        "separable": fila["separable"].strip().lower() in ("si", "sí", "true", "1"),
        "prefijo": fila["prefijo"].strip(),
        "id": infinitivo.lower(),
    }
    for p in PRONOMBRES:
        verbo[f"pr_{p}"] = fila[f"pr_{p}"].strip()
        verbo[f"pt_{p}"] = fila[f"pt_{p}"].strip()
    return verbo


def forma_perfekt(verbo, pronombre):
    aux = AUXILIAR_CONJUGADO[verbo["auxiliar"]][pronombre]
    return f"{aux} {verbo['participio']}"
