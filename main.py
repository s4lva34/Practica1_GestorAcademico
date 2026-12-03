while True:
    nombre_usuario = input("¿Cuál es tu nombre? ")
    nombre_usuario = nombre_usuario.strip().capitalize()
    if nombre_usuario == "":
        print("Debe introducir un nombre.")
    else:
        break
print(f"Hola, {nombre_usuario}")
