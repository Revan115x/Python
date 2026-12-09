# REDUCE: acumula elementos y devuelve un único valor
from functools import reduce

numeros = [6, 7, 5, 9]
suma = reduce(lambda acum, x: acum + x, numeros)
print(suma)  # 27

producto = reduce(lambda acum, x: acum * x, [6, 8, 8, 9], 1)
print(producto)  # 3456
