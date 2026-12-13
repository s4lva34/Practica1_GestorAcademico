def pedir_texto(mensaje):
    """Pide un texto hasta que no esté vacío y lo devuelve limpio y con la primera letra en mayúscula"""
    while True:
        texto = input(mensaje).strip().capitalize()
        if texto == "":
            print("Debe introducir un nombre.")
        else:
            return texto


def pedir_nota(mensaje):
    """Pide una nota hasta que sea un número entre 0 y 10 y la devuelve"""
    while True:
        try:
            nota = float(input(mensaje))
        except ValueError:
            print("Inserte una nota numérica.")
        else:
            if nota >= 0 and nota <= 10:
                return nota
            else:
                print("Inserte una nota entre 0 y 10.")
