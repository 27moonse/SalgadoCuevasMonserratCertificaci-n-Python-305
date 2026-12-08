def crear_perfil(num_control, **datos):
    return{"num_control":num_control, **datos}
perfil1=crear_perfil("5362642", nombre="Monse", semestre="tres", carrera="tecnico en programacion")
perfil2=crear_perfil("83754830mj", nombre="Paola", semestre="tres", carrera="tecnico en programacion")
print(perfil1["num_control"], perfil1["nombre"], perfil1["semestre"], perfil1["carrera"])
print(perfil2["num_control"], perfil2["nombre"], perfil2["semestre"], perfil2["carrera"])
