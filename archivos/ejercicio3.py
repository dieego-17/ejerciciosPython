#buscador de palabras  (es un texto sobre la ia)

palabra = input("Ingresa la palabra que deseas buscar: ")

with open("articulo.txt", "r") as archivo:
    texto = archivo.read().lower()
    contador = texto.count(palabra.lower())
    print(f"La palabra '{palabra}' aparece {contador} veces en el archivo.")