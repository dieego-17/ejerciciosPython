lenguaje = {
    "nombre": "Python",
    "dificultad": "facil",
    "extension": ".pdf"
}

print(lenguaje)

print(f"Observamos que la extension {lenguaje["extension"]} esta mal, ya que deberia ser .py")
print("Como está mal, vamos a eliminar esa clave")
lenguaje.pop("extension")
print(lenguaje)