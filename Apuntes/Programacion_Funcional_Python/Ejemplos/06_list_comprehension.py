# COMPRENSION DE LISTAS
cubos = [x ** 3 for x in [1, 2, 3, 4, 5]]
print(cubos)  # [1, 8, 27, 64, 125]

pares = [x for x in range(10) if x % 2 == 0]
print(pares)  # [0, 2, 4, 6, 8]

resultado = [x + y for x in [1, 2, 3] for y in [4, 5, 6]]
print(resultado)  # [5, 6, 7, 6, 7, 8, 7, 8, 9]

datos = [(n, n * 2, n ** 2) for n in range(10)]
print(datos)
# [(0, 0, 0), (1, 2, 1), (2, 4, 4), (3, 6, 9),
#  (4, 8, 16), (5, 10, 25), (6, 12, 36),
#  (7, 14, 49), (8, 16, 64), (9, 18, 81)]
