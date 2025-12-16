numero = int(input("Introduce un numero, para calcular su factorial: "))
factorial = 1
while numero != 0:
    factorial *= numero
    numero -= 1
print(factorial)