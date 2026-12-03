
# IMPORTAR UN MODULO COMPLETO

import operaciones

print(operaciones.sumar(5, 3))       # 8
print(operaciones.restar(10, 4))     # 6


# IMPORTAR CON ALIAS

import operaciones as op

print(op.multiplicar(4, 3))          # 12


# IMPORTAR FUNCIONES CONCRETAS

from operaciones import sumar, dividir

print(sumar(10, 5))                  # 15
print(dividir(10, 2))                # 5.0


# IMPORTAR UNA FUNCION CON ALIAS

from operaciones import multiplicar as multi

print(multi(5, 5))                   # 25
