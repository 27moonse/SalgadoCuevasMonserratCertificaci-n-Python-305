#Solicitamos el dato cliente
cliente = input("Nombre: ").strip()#strip() para eliminar espacios en blanco al inicio y al final del
#Solicitamos el dato cantidad
cantidad = int(input("Cantidad: "))
#Solicitamos el dato precio
precio = float(input("Precio por unidad: "))
#calculamos el subtotal
subtotal = cantidad * precio
#mostramos el resultado en pantalla
print(f"{cliente} | Subtotal | {subtotal:.2f}")#.2f para mostrar el subtotal con 2 decimales