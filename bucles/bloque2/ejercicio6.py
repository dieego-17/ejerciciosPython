productos = {"manzana": 1.5, "banana": 0.8, "leche": 2.3}
precio = 1.0
prod_mayor_precio = {}

for producto in productos:
    if productos[producto] > precio:
        prod_mayor_precio[producto] = productos[producto]
print(prod_mayor_precio)