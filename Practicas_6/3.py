""" Declara una lista, cada elemento de la misma será una tupla con dos valores:
nombre y edad. Mapea la lista para incrementar la edad de las personas en 1 """

lista = [
    ("Luis",15),
    ("Carlos",26)
]

incrementar = list(map(lambda t:t[1] ++ 1,lista))

print(incrementar)