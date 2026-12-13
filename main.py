def calcular_media(notas):
    # len(notas) para que siempre se divida entre las notas que haya, si coloco / 3 siempre se divide entre 3
    return sum(notas) / len(notas)


while True:
    nombre_usuario = input("¿Cuál es tu nombre? ")
    nombre_usuario = nombre_usuario.strip().capitalize()
    if nombre_usuario == "":
        print("Debe introducir un nombre.")
    else:
        break
print(f"Hola, {nombre_usuario}")
alumnado = []
while True:
    print("====GESTOR ACADÉMICO====")
    print("1. Registrar alumno/a.")
    print("2. Mostrar alumnado.")
    print("3. Mostrar estadísticas.")
    print("4. Buscar alumno/a.")
    print("5. Salir.")
    opcion = input("Elige una opción: ")
    if opcion == "1":
        while True:
            nombre_alumno = input("Introduce el nombre del alumno/a: ").strip().capitalize()
            if nombre_alumno == "":
                print("Debe introducir un nombre.")
            else:

                break
        notas = []
        for i in range(3):
            while True:
                try:
                    nota = float(input(f"Introduce nota {i + 1} del alumno/a: "))
                except ValueError:
                    print("Inserte una nota numérica.")
                else:
                    if nota >= 0 and nota <= 10:
                        notas.append(nota)
                        break
                    else:
                        print("Inserte una nota entre 0 y 10.")
        alumno = {"nombre": nombre_alumno, "notas": notas}
        alumnado.append(alumno)


    elif opcion == "2":
        if alumnado == []:
            print("No hay alumnos registrados.")
        else:
            for alumno in alumnado:
                media = calcular_media(alumno["notas"])
                if media >= 5:
                    resultado = "Aprobado"
                else:
                    resultado = "Suspenso"
                print(f"Nombre: {alumno['nombre']} | {resultado} | Media: {media:.2f}")
    elif opcion == "3":
        if alumnado == []:
            print("Sin alumnos registrados no hay estadísticas para mostrar.")
        else:
            suma_medias = 0
            aprobados = 0
            suspensos = 0
            mejor_media = -1
            nombre_mejor_media = ""
            for alumno in alumnado:
                media = calcular_media(alumno["notas"])
                suma_medias += media
                if media >= 5:
                    aprobados += 1
                else:
                    suspensos += 1
                if mejor_media < media:
                    mejor_media = media
                    nombre_mejor_media = alumno["nombre"]
            print(
                f"Alumnos registrados: {len(alumnado)} | Media global: {suma_medias / len(alumnado):.2f} | Aprobados: {aprobados} | Suspensos: {suspensos}")
            print(f"Mejor media: {mejor_media:.2f} | Nombre del alumno: {nombre_mejor_media}")
    elif opcion == "4":
        nombre_buscado = input("Introduce el nombre del alumno/a a buscar: ")
        nombre_buscado = nombre_buscado.strip().capitalize()
        for alumno in alumnado:
            if alumno["nombre"] == nombre_buscado:
                media = calcular_media(alumno['notas'])
                if media >= 5:
                    resultado = "Aprobado"
                else:
                    resultado = "Suspenso"
                print(f"Notas del alumno: {alumno['notas']} | Media: {media:.2f} | Resultado: {resultado}")
                break
        else:
            print("Alumno/a no encontrado")
    elif opcion == "5":
        print("Saliendo. ¡Hasta pronto!")
        break
    else:
        print("Opción no válida")
