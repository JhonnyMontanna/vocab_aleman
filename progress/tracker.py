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
    """Palabras con más fallos o pendientes de repaso pesan más al elegir preguntas."""
    entrada = progreso["palabras"].get(id_palabra)
    if entrada is None:
        return 1  # palabra nunca vista: prioridad normal

    peso = 1 + entrada["fallos"] * factor_prioridad_fallos
    if entrada["proximo_repaso"]:
        vencida = datetime.fromisoformat(entrada["proximo_repaso"]) <= datetime.now()
        if vencida:
            peso *= 2
    return peso
