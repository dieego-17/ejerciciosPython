# vamos a guardar el listado de nombres que aparecen en el array, en el archivo nombres.txt

nombres = ["Diego", "Sejas", "Mario", "Chamba", "Marcos"]

with open("nombres.txt", "w", encoding="utf-8") as archivo:
    for nombre in nombres:
        archivo.write(nombre + "\n")

print("Los nombres se han guardado correctamente en nombres.txt.")
print("los nombres guardados en el archivo se muestran a continuacion")

with open("nombres.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)