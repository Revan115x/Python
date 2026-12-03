
# 1. IMPORTAR UN MODULO DEL PAQUETE

import operaciones.potencias

print(operaciones.potencias.cubo(3))
# 27


# 2. IMPORTAR UNA FUNCION CONCRETA

from operaciones.potencias import cuadrado

print(cuadrado(4))
# 16


# 3. IMPORTAR VARIOS MODULOS

from operaciones import potencias, sumas

print(potencias.cubo(2))
# 8

print(sumas.sumar(5, 4))
# 9

print(sumas.restar(10, 3))
# 7
