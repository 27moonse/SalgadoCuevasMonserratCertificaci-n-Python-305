producto1 = 100
producto2 = 200
producto3 = 150

def venta(producto1, producto2, producto3):
    venta = producto1 + producto2 + producto3
    return venta
def calcular_iva(venta):
    iva = venta * 0.16
    return iva
def mostrar_total(venta, iva):
    print(f"Venta: {venta}")
    print(f"IVA: {iva}")
    print(f"Total: {venta + iva}")



venta = venta(producto1, producto2, producto3)
iva = calcular_iva(v)
mostrar_total(v, i)

