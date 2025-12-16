letra = input("Introduce una letra: ")

#Con una lista
vocal = ["a", "e", "i", "o", "u"]
if letra in vocal:
    print("Es una vocal.")
else:
    print("No es una vocal.")

#Con OR
if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
    print("Es una vocal.")
else:
    print("No es una vocal.")