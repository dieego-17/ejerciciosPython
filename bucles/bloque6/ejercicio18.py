import random
numero_secreto = random.randint(1, 20)
intentos = 5
while intentos > 0:
    numero = int(input("Adivina el numero secreto del 1 al 20: "))
    if numero == numero_secreto:
        print("Has adivinado el numero, saliendo del bucle.")
        break
    intentos -= 1
    print(f"Te quedan {intentos} intentos.")