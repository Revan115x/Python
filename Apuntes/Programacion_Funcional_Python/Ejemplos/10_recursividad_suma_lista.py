# SUMA RECURSIVA DE LOS ELEMENTOS DE UNA LISTA
def suma_lista(lista):
    if not lista:  # Caso base
        return 0
    return lista[0] + suma_lista(lista[1:])  # Caso recursivo

print(suma_lista([1, 2, 3, 4]))  # 10
