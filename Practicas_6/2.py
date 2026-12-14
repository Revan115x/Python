""" 2. Función lambda que invierte una cadena ([::-1] """

palabra = input("CADENA :")

def func(palabra):

    invertir = lambda palabra:palabra[::-1]
    return invertir(palabra)

print(func(palabra))