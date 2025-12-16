cadena = "Hola Mundo"
cantidad = 10
cadena_invertida = []
for letra in cadena:
    cantidad -= 1
    letras = cadena[cantidad]
    cadena_invertida.append(letras)
resultado = "".join(cadena_invertida)
print(resultado)