alumnos = []
promedio = []

cantidad = int(input("¿Cuántos alumnos son?: "))

for i in range(cantidad):
    nombre = input("Ingresa el nombre del alumno: ")
    alumnos.append(nombre)

    calificacion = float(input("Ingresa su promedio: "))
    promedio.append(calificacion)

mayor = promedio[0]
menor = promedio[0]
alumno_mayor = alumnos[0]
alumno_menor = alumnos[0]

for i in range(cantidad):
    if promedio[i] > mayor:
        mayor = promedio[i]
        alumno_mayor = alumnos[i]

    if promedio[i] < menor:
        menor = promedio[i]
        alumno_menor = alumnos[i]

print("El promedio más alto es:", mayor)
print("El alumno con el promedio más alto es:", alumno_mayor)

print("El promedio más bajo es:", menor)
print("El alumno con el promedio más bajo es:", alumno_menor)