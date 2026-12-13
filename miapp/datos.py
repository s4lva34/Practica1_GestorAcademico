def calcular_media(notas):
    # len(notas) para que siempre se divida entre las notas que haya, si coloco / 3 siempre se divide entre 3
    return sum(notas) / len(notas)


def esta_aprobado(media):
    return media >= 5


def buscar_alumno(alumnado, nombre):
    for alumno in alumnado:
        if alumno['nombre'] == nombre:
            return alumno
    return None

