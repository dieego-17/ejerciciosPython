grados = float(input("Introduce la temperatura (Cº): "))

if grados >= 30:
    print("Hace calor.")
elif grados >= 10 and grados <= 29:
    print("El clima es templado.")
else:
    print("Hace frio.")