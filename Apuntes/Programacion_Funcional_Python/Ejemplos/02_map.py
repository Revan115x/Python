# MAP: transforma todos los elementos
numeros = [1, 4, 2, 6]
cuadrados = list(map(lambda x: x ** 2, numeros))
print(cuadrados)  # [1, 16, 4, 36]

def cuadrado(x):
    return x ** 2

print(list(map(cuadrado, numeros)))  # [1, 16, 4, 36]
