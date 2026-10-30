dias_permitidos = ("Lunes", "Miercoles", "Viernes")
dia_ingresado = input("Ingresa el día de la semana para la solicitud: ")
if dia_ingresado in dias_permitidos:
    print("Solicitud permitida")
else:
    print("No hay atencion ese dia")