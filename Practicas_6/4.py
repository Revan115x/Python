""" Para la lista anterior filtra los menores de edad """

lista = [
    ("Luis",15),
    ("Carlos",26)
]

menores = list(filter(lambda t:t[1] < 18,lista))

print(menores)