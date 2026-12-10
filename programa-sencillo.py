productos = [
    {"nombre": "Teclado", "precio": 50, "stock": 3},
    {"nombre": "Mouse", "precio": 25, "stock": 0},
    {"nombre": "Monitor", "precio": 200, "stock": 2},
    {"nombre": "Audifonos", "precio": 40, "stock": 5},
]

total = 0 
for producto in productos:
    if producto["stock"] >= 1:
        total = total + (producto["precio"] * producto["stock"])
        print(producto["nombre"])
print(total)
