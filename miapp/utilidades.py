def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip().capitalize()
        if texto == "":
            print("Debe introducir un nombre.")
        else:
            return texto
