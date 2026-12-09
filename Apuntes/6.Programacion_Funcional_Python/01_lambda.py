# FUNCIONES LAMBDA
cuadrado = lambda x: x ** 2
print(cuadrado(2))  # 4

sumar = lambda a, b: a + b
print(sumar(3, 5))  # 8

lista = [(3, 2), (4, 1), (8, 4)]
lista.sort(key=lambda elemento: elemento[1])
print(lista)  # [(4, 1), (3, 2), (8, 4)]
