"""Compara la respuesta del usuario contra la esperada."""

import unicodedata

EQUIVALENCIAS_FLEXIBLES = {"ß": "ss"}


def _normalizar_flexible(texto):
    texto = texto.strip().lower()
    for original, reemplazo in EQUIVALENCIAS_FLEXIBLES.items():
        texto = texto.replace(original, reemplazo)
    # quita acentos/diacríticos (pero deja pasar ä/ö/ü ya convertidos arriba si se desea)
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return texto


def es_correcta(respuesta_usuario, respuesta_esperada, validacion_estricta):
    if validacion_estricta:
        return respuesta_usuario.strip() == respuesta_esperada.strip()
    return _normalizar_flexible(respuesta_usuario) == _normalizar_flexible(respuesta_esperada)


def es_articulo_correcto(articulo_usuario, articulo_esperado):
    return articulo_usuario.strip().lower() == articulo_esperado.strip().lower()
