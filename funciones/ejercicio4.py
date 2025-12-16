num = int(input("Introduce un numero: "))
def es_par():
    if num % 2 == 0:
        print(f"El numero {num} es par.")
    else:
        print(f"El numero {num} es impar.")
es_par()