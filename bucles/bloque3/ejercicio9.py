cadena = "Hola a todos"
cadena_sin_espacios = []
espacios = []
for letra in cadena:
    if letra == " ":
        espacios.append(letra)
    else:
        cadena_sin_espacios.append(letra)
resultado = "".join(cadena_sin_espacios)
print(resultado)