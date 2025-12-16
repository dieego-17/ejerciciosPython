cadena = "Python es genial"
vocales = ["a", "e", "i", "o", "u"]
cantidad = 0
for letra in cadena:
    if letra in vocales:
        cantidad = cantidad + 1
print(f"En el texto <"f"{cadena}"f"> hay {cantidad} vocales")
