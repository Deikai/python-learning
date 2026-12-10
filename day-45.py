def retirar_dinero(saldo, cantidad):
    if cantidad <= 0:
        raise ValueError("Cantidad invalida")
    if cantidad > saldo:
        raise ValueError("Saldo insuficiente")
    else:
        saldo = saldo - cantidad
    return saldo

try:
    saldo = 500
    result = retirar_dinero(saldo, 200)
    print(result)
except ValueError as error:
    print(f"Error detectado: {error}")

