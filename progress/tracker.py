"""Guarda y carga el historial de aciertos/fallos por palabra."""

import json
import os
from datetime import datetime, timedelta

ESTRUCTURA_VACIA = {"palabras": {}}


def cargar_progreso(ruta_json):
    if not os.path.exists(ruta_json):
        return dict(ESTRUCTURA_VACIA)
    with open(ruta_json, encoding="utf-8") as f:
        return json.load(f)


def guardar_progreso(ruta_json, progreso):
    os.makedirs(os.path.dirname(ruta_json), exist_ok=True)
    with open(ruta_json, "w", encoding="utf-8") as f:
        json.dump(progreso, f, ensure_ascii=False, indent=2)


def registrar_resultado(progreso, id_palabra, acerto):
    entrada = progreso["palabras"].setdefault(
        id_palabra, {"aciertos": 0, "fallos": 0, "ultimo_repaso": None, "proximo_repaso": None}
    )
    if acerto:
        entrada["aciertos"] += 1
    else:
        entrada["fallos"] += 1

    ahora = datetime.now()
    entrada["ultimo_repaso"] = ahora.isoformat()
    entrada["proximo_repaso"] = _calcular_proximo_repaso(entrada, ahora).isoformat()


def _calcular_proximo_repaso(entrada, ahora):
    """Leitner simplificado: más fallos -> repaso más pronto."""
    racha = entrada["aciertos"] - entrada["fallos"]
    dias = max(1, min(14, 2 ** max(0, racha)))
    return ahora + timedelta(days=dias)


def peso_prioridad(progreso, id_palabra, factor_prioridad_fallos):
    """Palabras con más fallos o pendientes de repaso pesan más al elegir preguntas.

    Los distintos modos guardan resultados bajo claves compuestas
    (ej. "tisch|mesa|articulo", "tisch|mesa|declinacion|dativ"), así que
    se agregan todas las que pertenecen a la misma palabra base.
    """
    entradas = [
        v for k, v in progreso["palabras"].items()
        if k == id_palabra or k.startswith(id_palabra + "|")
    ]
    if not entradas:
        return 1  # palabra nunca vista: prioridad normal

    fallos_totales = sum(e["fallos"] for e in entradas)
    peso = 1 + fallos_totales * factor_prioridad_fallos

    vencida = any(
        e["proximo_repaso"] and datetime.fromisoformat(e["proximo_repaso"]) <= datetime.now()
        for e in entradas
    )
    if vencida:
        peso *= 2
    return peso
