# Gestor académico CLI

Práctica 1 del Módulo Profesional Optativo (Python), 2º DAM.

Es un programa de consola para apuntar alumnos con sus tres notas, ver si aprueban o suspenden,
sacar estadísticas de la clase y buscar a un alumno por su nombre. Los datos se guardan solo
mientras el programa está abierto (no usa ficheros ni bases de datos).

## Versión de Python y cómo ejecutarlo

- Python 3 (lo he probado con Python 3.14 y 3.15).
- No hace falta instalar nada: solo usa la biblioteca estándar.

Desde la carpeta del proyecto:

```
python main.py
```

## Estructura del proyecto

```
Practica1_GestorAcademico/
├─ main.py
├─ miapp/
│  ├─ __init__.py
│  ├─ datos.py
│  └─ utilidades.py
└─ README.md
```

- **main.py**: muestra el menú, recoge la opción y llama a las funciones del paquete `miapp`.
  Guarda el alumnado en una lista de diccionarios (`{"nombre": ..., "notas": [...]}`).
- **miapp/__init__.py**: está vacío; sirve para que Python trate la carpeta `miapp` como un paquete.
- **miapp/datos.py**: los cálculos sobre el alumnado: `calcular_media`, `esta_aprobado`,
  `buscar_alumno` y `calcular_estadisticas`.
- **miapp/utilidades.py**: pedir datos al usuario y validarlos: `pedir_texto` (no deja nombres vacíos
  y los pone con la primera letra en mayúscula) y `pedir_nota` (solo acepta números entre 0 y 10).

## Ejemplo de uso

Registro a Marta con las notas 7, 8 y 6 y luego muestro el alumnado:

```
¿Cuál es tu nombre? Laura
Hola, Laura
====GESTOR ACADÉMICO====
1. Registrar alumno/a.
2. Mostrar alumnado.
3. Mostrar estadísticas.
4. Buscar alumno/a.
5. Salir.
Elige una opción: 1
Introduce el nombre del alumno/a: marta
Introduce nota 1 del alumno/a: 7
Introduce nota 2 del alumno/a: 8
Introduce nota 3 del alumno/a: 6
...
Elige una opción: 2
Nombre: Marta | Aprobado | Media: 7.00
...
Elige una opción: 5
Saliendo. ¡Hasta pronto!
```

---

README redactado con ayuda de IA y revisado por mí.
