""" 1. Función lambda que decide si un número es par """

num = int(input("Dime un numero : "))

def par(numero):
    pares = lambda n: n % 2 == 0
    return pares(numero)

print(par(num))