
# IMPORTAR FUNCIONES CON EL MISMO NOMBRE
# Utilizamos alias para diferenciarlas.

from potencias import cuadrado as potencia_cuadrado
from dibujos import cuadrado as dibujo_cuadrado

print(potencia_cuadrado(4))  # 16

dibujo_cuadrado()            # Dibujando un cuadrado


# IMPORTAR VARIAS FUNCIONES

from potencias import cuadrado, cubo

print(cuadrado(3))           # 9
print(cubo(3))               # 27


# IMPORTAR TODOS LOS ELEMENTOS DE UN MODULO

from math import *

print(sqrt(25))              # 5.0
print(pi)                    # 3.141592...
