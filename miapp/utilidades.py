def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip().capitalize()
        if texto == "":
            print("Debe introducir un nombre.")
        else:
            return texto


def pedir_nota(mensaje):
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
