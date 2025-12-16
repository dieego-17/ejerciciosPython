# leer el contenido del archivo notas.txt e imprimirlo por consola

with open("notas.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)