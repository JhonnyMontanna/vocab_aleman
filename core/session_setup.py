"""Preguntas al usuario para configurar una sesión antes de empezar."""


def elegir_direccion():
    print("Dirección de traducción:")
    print("  1. Español -> Alemán")
    print("  2. Alemán -> Español")
    print("  3. Mixto (alterna al azar)")
    opcion = input("> ").strip()
    return {"1": "es_de", "2": "de_es"}.get(opcion, "mixto")


def elegir_formato():
    print("Formato de pregunta:")
    print("  1. Escritura libre")
    print("  2. Opción múltiple")
    print("  3. Mixto (alterna al azar)")
    opcion = input("> ").strip()
    return {"1": "libre", "2": "multiple"}.get(opcion, "mixto")


def elegir_tipos(vocabulario):
    tipos_disponibles = sorted({p["tipo"] for p in vocabulario})
    print("Tipos de palabra a incluir:")
    for i, tipo in enumerate(tipos_disponibles, start=1):
        print(f"  {i}. {tipo}")
    print(f"  {len(tipos_disponibles) + 1}. Todos")
    print("Elige uno o varios separados por coma (ej. 1,3), o 'todos':")
    entrada = input("> ").strip().lower()

    if entrada in ("todos", str(len(tipos_disponibles) + 1), ""):
        return tipos_disponibles

    seleccion = []
    for parte in entrada.split(","):
        parte = parte.strip()
        if parte.isdigit() and 1 <= int(parte) <= len(tipos_disponibles):
            seleccion.append(tipos_disponibles[int(parte) - 1])
    return seleccion or tipos_disponibles


def filtrar_por_tipo(vocabulario, tipos):
    filtrado = [p for p in vocabulario if p["tipo"] in tipos]
    if not filtrado:
        print("Ningún tipo seleccionado tiene palabras, se usa todo el vocabulario.\n")
        return vocabulario
    return filtrado


def elegir_tiempos():
    from quiz_modes.conjugation import TIEMPOS, TIEMPO_LABEL

    print("Tiempos verbales a incluir:")
    for i, tiempo in enumerate(TIEMPOS, start=1):
        print(f"  {i}. {TIEMPO_LABEL[tiempo]}")
    print(f"  {len(TIEMPOS) + 1}. Todos")
    print("Elige uno o varios separados por coma, o 'todos':")
    entrada = input("> ").strip().lower()

    if entrada in ("todos", str(len(TIEMPOS) + 1), ""):
        return list(TIEMPOS)

    seleccion = []
    for parte in entrada.split(","):
        parte = parte.strip()
        if parte.isdigit() and 1 <= int(parte) <= len(TIEMPOS):
            seleccion.append(TIEMPOS[int(parte) - 1])
    return seleccion or list(TIEMPOS)


def elegir_casos():
    from core.case_data import CASOS, CASO_LABEL

    print("Casos a incluir:")
    for i, caso in enumerate(CASOS, start=1):
        print(f"  {i}. {CASO_LABEL[caso]}")
    print(f"  {len(CASOS) + 1}. Todos")
    print("Elige uno o varios separados por coma, o 'todos':")
    entrada = input("> ").strip().lower()

    if entrada in ("todos", str(len(CASOS) + 1), ""):
        return list(CASOS)

    seleccion = []
    for parte in entrada.split(","):
        parte = parte.strip()
        if parte.isdigit() and 1 <= int(parte) <= len(CASOS):
            seleccion.append(CASOS[int(parte) - 1])
    return seleccion or list(CASOS)
