"""Tabla de declinación del artículo definido en singular.

No depende de cada palabra individual — solo del género (der/die/das)
y el caso. Por eso vive como tabla fija en vez de columna en el CSV.
"""

CASOS = ("nominativ", "akkusativ", "dativ", "genitiv")
CASO_LABEL = {
    "nominativ": "Nominativ",
    "akkusativ": "Akkusativ",
    "dativ": "Dativ",
    "genitiv": "Genitiv",
}

TABLA_DECLINACION = {
    ("der", "nominativ"): "der",
    ("der", "akkusativ"): "den",
    ("der", "dativ"): "dem",
    ("der", "genitiv"): "des",
    ("die", "nominativ"): "die",
    ("die", "akkusativ"): "die",
    ("die", "dativ"): "der",
    ("die", "genitiv"): "der",
    ("das", "nominativ"): "das",
    ("das", "akkusativ"): "das",
    ("das", "dativ"): "dem",
    ("das", "genitiv"): "des",
}


def forma_esperada(genero, caso):
    return TABLA_DECLINACION[(genero, caso)]
