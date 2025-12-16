numero = int(input("Introduce un numero: "))
while numero != 0:
    nuevo_numero = int(input("Introduce un numero: "))
    if nuevo_numero != 0:
        numero += nuevo_numero
        print(numero)
    else:
        numero = 0