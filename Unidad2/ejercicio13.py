def crear_perfil(nombre, **datos):
    return{"nombre":nombre, **datos}
perfil=crear_perfil("Monse", ciudad="TEMAXCALCINGO", nivel="basico")
print(perfil["nombre"], perfil["ciudad"], perfil["nivel"])
