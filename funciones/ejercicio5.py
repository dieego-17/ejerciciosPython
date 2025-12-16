nombre = input("Introduce tu nombre: ")
titulo = input("Introduce titulo: ")
if titulo == "":
        titulo = "Sr"
def saludar_con_titulo():
    print(f"Hola, {titulo} {nombre}.")
saludar_con_titulo()