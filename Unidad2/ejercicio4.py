promedio=[9,10,7,6,8]
#1. ENCONTRAR EL PROMEDIO MAS BAJO UTILIZANDO UN CICLO FOR
#Suponemos inicialmente que el promedio más bajo es el primer elemento
promedio_bajo=promedio[0]
promedio_alto=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
    elif contador>promedio_alto:
        promedio_alto=contador
print(promedio_bajo)
print(promedio_alto)