import random
vueltas = int(input("¿Cuantos numeros quieres que genere? "))
while vueltas > 10:
    numero = random.randint(1, 10)
    if numero == 8:
        print("El numero aleatorio es 8, fin del bucle")
        break
    vueltas -= 1
    print(numero)