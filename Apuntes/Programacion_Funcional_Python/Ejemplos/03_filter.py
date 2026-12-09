# FILTER: selecciona los elementos que cumplen la condición
numeros = [3, 4, 1, 2, 2, 9]
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(pares)  # [4, 2, 2]

notas = [3, 8, 5, 4, 9]
aprobados = list(filter(lambda nota: nota >= 5, notas))
print(aprobados)  # [8, 5, 9]
