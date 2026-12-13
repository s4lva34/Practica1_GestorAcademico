# Los docstrings de este archivo y del de utilidades los he formalizado con IA para que queden mejor redactados

def calcular_media(notas):
    """Devuelve la media de una lista de notas"""
    # len(notas) para que siempre se divida entre las notas que haya, si coloco / 3 siempre se divide entre 3
    return sum(notas) / len(notas)


def esta_aprobado(media):
    """Devuelve True si la media es 5 o más y False si no"""
    return media >= 5


def buscar_alumno(alumnado, nombre):
    """Busca un alumno por su nombre y devuelve su ficha o None si no está"""
    for alumno in alumnado:
        if alumno['nombre'] == nombre:
            return alumno
    return None


def calcular_estadisticas(alumnado):
    """Devuelve un diccionario con el total, la media global, aprobados, suspensos y la mejor media"""
    suma_medias = 0
    aprobados = 0
    suspensos = 0
    mejor_media = -1
    nombre_mejor_media = ""
    for alumno in alumnado:
        media = calcular_media(alumno["notas"])
        suma_medias += media
        if esta_aprobado(media):
            aprobados += 1
        else:
            suspensos += 1
        if mejor_media < media:
            mejor_media = media
            nombre_mejor_media = alumno["nombre"]
    return {
        "total": len(alumnado),
        "media_global": suma_medias / len(alumnado),
        "aprobados": aprobados,
        "suspensos": suspensos,
        "mejor_nombre": nombre_mejor_media,
        "mejor_media": mejor_media,
    }
