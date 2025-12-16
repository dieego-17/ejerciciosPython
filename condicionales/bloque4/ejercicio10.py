precio_inicial = round(float(input("Introduce el precio del producto: ")), 2)

if precio_inicial > 1000:
    precio_final = round(float(precio_inicial * 0.90), 2)
    print(f"El precio final es: {precio_final}")
else:
    print(f"No tiene descuento, el precio es {precio_inicial}") 