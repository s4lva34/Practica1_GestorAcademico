from miapp.datos import calcular_media, esta_aprobado, buscar_alumno, calcular_estadisticas
from miapp.utilidades import pedir_texto, pedir_nota

nombre_usuario = pedir_texto("¿Cuál es tu nombre? ")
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
        nombre_alumno = pedir_texto("Introduce el nombre del alumno/a: ")
        notas = []
        for i in range(3):
            nota = pedir_nota(f"Introduce nota {i + 1} del alumno/a: ")
            notas.append(nota)
        alumno = {"nombre": nombre_alumno, "notas": notas}
        alumnado.append(alumno)


    elif opcion == "2":
        if alumnado == []:
            print("No hay alumnos registrados.")
        else:
            for alumno in alumnado:
                media = calcular_media(alumno["notas"])
                if esta_aprobado(media):
                    resultado = "Aprobado"
                else:
                    resultado = "Suspenso"
                print(f"Nombre: {alumno['nombre']} | {resultado} | Media: {media:.2f}")
    elif opcion == "3":
        if alumnado == []:
            print("Sin alumnos registrados no hay estadísticas para mostrar.")
        else:
            estadisticas = calcular_estadisticas(alumnado)
            print(f"Alumnos registrados: {estadisticas['total']} | "
                  f"Media global: {estadisticas['media_global']:.2f} | "
                  f"Aprobados: {estadisticas['aprobados']} | "
                  f"Suspensos: {estadisticas['suspensos']}")
            print(f"Mejor media: {estadisticas['mejor_media']:.2f} | "
                  f"Nombre del alumno: {estadisticas['mejor_nombre']}")

    elif opcion == "4":
        nombre_buscado = input("Introduce el nombre del alumno/a a buscar: ")
        nombre_buscado = nombre_buscado.strip().capitalize()
        alumno = buscar_alumno(alumnado, nombre_buscado)
        if alumno is None:
            print("Alumno/a no encontrado")
        else:
            media = calcular_media(alumno['notas'])
            if esta_aprobado(media):
                resultado = "Aprobado"
            else:
                resultado = "Suspenso"
            print(f"Notas del alumno: {alumno['notas']} | Media: {media:.2f} | Resultado: {resultado}")

    elif opcion == "5":
        print("Saliendo. ¡Hasta pronto!")
        break
    else:
        print("Opción no válida")
