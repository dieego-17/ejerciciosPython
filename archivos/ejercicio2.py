# contador de lineas del archivo poema.txt 

with open("poema.txt", "r") as archivo:
    lineas = archivo.readlines()
    print(f"El archivo tiene {len(lineas)} líneas.")