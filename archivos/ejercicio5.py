# r: Modo de lectura. Genera un error si el archivo no existe.
with open("archivotextoorigen.txt", "r") as origen:
    contenido = origen.read()


# w: Modo de escritura. Crea el archivo si no existe o sobrescribe si ya existe.
with open("destino.txt", "w") as destino:
    destino.write(contenido)

print("El contenido se ha copiado de archivotextoorigen.txt a destino.txt correctamente.")
