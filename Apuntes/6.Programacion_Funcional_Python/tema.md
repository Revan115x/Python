# TEMA IV — PROGRAMACIÓN FUNCIONAL (Python)

Apuntes basados en el PDF **1. Programación funcional.pdf**, respetando sus apartados y añadiendo ejemplos prácticos para consulta.

## 1. Programación funcional

Es un paradigma que resuelve problemas mediante funciones y expresiones. El PDF lo relaciona con John McCarthy, Lisp y los primeros proyectos de inteligencia artificial.

Ideas principales que destaca el documento:
- **Funciones puras:** con la misma entrada producen la misma salida.
- **Inmutabilidad:** se generan valores nuevos en lugar de modificar los originales.
- **Sin bucles tradicionales:** la repetición puede expresarse mediante recursividad.
- Python no es puramente funcional, pero incorpora `lambda`, `map`, `filter` y `reduce`.

```python
def sumar(a, b):
    return a + b

print(sumar(3, 4))
# 7
```

## 2. Funciones lambda

Función anónima (sin nombre declarado con `def`) que contiene una sola expresión.

**Sintaxis:** `lambda parametros: expresion`

```python
cuadrado = lambda x: x ** 2
print(cuadrado(2))       # 4

sumar = lambda a, b: a + b
print(sumar(3, 5))       # 8
```

También puede usarse como parámetro:

```python
lista = [(3, 2), (4, 1), (8, 4)]
lista.sort(key=lambda elemento: elemento[1])
print(lista)
# [(4, 1), (3, 2), (8, 4)]
```

`key` indica el criterio de ordenación. Aquí se ordena por el segundo elemento de cada tupla. Usa lambda para operaciones pequeñas; si necesitas varias instrucciones, utiliza `def`.

## 3. Función map()

Aplica una función a **cada elemento** de una secuencia.

**Sintaxis:** `map(funcion, secuencia)`

```python
numeros = [1, 4, 2, 6]
cuadrados = list(map(lambda x: x ** 2, numeros))
print(cuadrados)
# [1, 16, 4, 36]
```

Equivalente con `def`:

```python
def cuadrado(x):
    return x ** 2

cuadrados = list(map(cuadrado, [1, 4, 2, 6]))
print(cuadrados)  # [1, 16, 4, 36]
```

Equivalente con bucle:

```python
cuadrados = []
for x in [1, 4, 2, 6]:
    cuadrados.append(x ** 2)
print(cuadrados)  # [1, 16, 4, 36]
```

`map` transforma todos los elementos; normalmente se envuelve con `list()` para obtener una lista visible.

## 4. Función filter()

Devuelve los elementos para los que la función de condición produce `True`.

**Sintaxis:** `filter(funcion, secuencia)`

```python
numeros = [3, 4, 1, 2, 2, 9]
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(pares)
# [4, 2, 2]
```

```python
notas = [3, 8, 5, 4, 9]
aprobados = list(filter(lambda nota: nota >= 5, notas))
print(aprobados)
# [8, 5, 9]
```

`filter` selecciona elementos originales; no los transforma.

## 5. Función reduce()

Aplica una función acumulativa y devuelve **un único valor**. Se importa desde `functools`.

**Sintaxis:**
```python
from functools import reduce
reduce(funcion, secuencia)
reduce(funcion, secuencia, valor_inicial)
```

La función recibe acumulador y elemento. Si no se indica valor inicial, el primer elemento inicia el acumulador.

```python
from functools import reduce

numeros = [6, 7, 5, 9]
suma = reduce(lambda acumulador, numero: acumulador + numero, numeros)
print(suma)  # 27
```

Con valor inicial:

```python
producto = reduce(lambda acum, x: acum * x, [6, 8, 8, 9], 1)
print(producto)  # 3456
```

## 6. Ejercicios del PDF: lista de diccionarios

### Edad media de todas las personas

```python
personas = [
    {"Nombre": "Alicia", "Edad": 22},
    {"Nombre": "Bob", "Edad": 29},
    {"Nombre": "Charlie", "Edad": 33}
]
edades = list(map(lambda persona: persona["Edad"], personas))
media = sum(edades) / len(edades)
print(media)  # 28.0
```

### Edad media de las mujeres

```python
personas = [
    {"Nombre": "Alicia", "Edad": 22, "Sexo": "F"},
    {"Nombre": "Bob", "Edad": 25, "Sexo": "M"},
    {"Nombre": "Charlie", "Edad": 33, "Sexo": "M"},
    {"Nombre": "Diana", "Edad": 15, "Sexo": "F"},
    {"Nombre": "Esteban", "Edad": 30, "Sexo": "M"},
    {"Nombre": "Federico", "Edad": 44, "Sexo": "M"}
]
mujeres = list(filter(lambda p: p["Sexo"] == "F", personas))
edades = list(map(lambda p: p["Edad"], mujeres))
media = sum(edades) / len(edades)
print(media)  # 18.5
```

### Función que recibe la lista y el sexo

```python
def edad_media(personas, sexo):
    seleccion = list(filter(lambda p: p["Sexo"] == sexo, personas))
    edades = list(map(lambda p: p["Edad"], seleccion))
    if len(edades) == 0:
        return 0
    return sum(edades) / len(edades)

print(edad_media(personas, "F"))  # 18.5
```

## 7. List comprehension (comprensión de listas)

Crea una lista nueva mediante una expresión y un recorrido.

**Sintaxis:** `[expresion for elemento in secuencia if condicion]`

La parte `if` es opcional y el resultado siempre es una lista.

```python
cubos = [x ** 3 for x in [1, 2, 3, 4, 5]]
print(cubos)  # [1, 8, 27, 64, 125]

pares = [x for x in range(10) if x % 2 == 0]
print(pares)  # [0, 2, 4, 6, 8]

resultado = [x + y for x in [1, 2, 3] for y in [4, 5, 6]]
print(resultado)  # [5, 6, 7, 6, 7, 8, 7, 8, 9]
```

Listar archivos Python del directorio actual:

```python
import os
ficheros_python = [f for f in os.listdir(".") if f.endswith(".py")]
print(ficheros_python)
# Depende de los archivos .py que haya en el directorio.
```

Número, doble y cuadrado del 0 al 9:

```python
datos = [(n, n * 2, n ** 2) for n in range(10)]
print(datos)
# [(0, 0, 0), (1, 2, 1), (2, 4, 4), (3, 6, 9),
#  (4, 8, 16), (5, 10, 25), (6, 12, 36),
#  (7, 14, 49), (8, 16, 64), (9, 18, 81)]
```

### Diferencias rápidas

| Herramienta | Uso |
|---|---|
| `map` | Transformar cada elemento |
| `filter` | Seleccionar elementos que cumplen condición |
| `reduce` | Acumular varios elementos en un único valor |
| Comprensión | Crear una lista con expresión y condición opcional |

## 8. Recursividad

Técnica en la que una función se llama a sí misma para resolver un problema más pequeño del mismo tipo.

Toda función recursiva necesita:
1. **Caso base:** detiene las llamadas.
2. **Caso recursivo:** vuelve a llamar a la función con un problema más pequeño.

Estructura:

```python
def funcion(parametro):
    if caso_base:
        return resultado
    else:
        return funcion(parametro_modificado)
```

### Factorial

```python
def factorial(n):
    if n == 0 or n == 1:  # Caso base
        return 1
    else:
        return n * factorial(n - 1)  # Caso recursivo

print(factorial(5))  # 120
```

### Fibonacci

```python
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))  # 8
```

### Suma de una lista

```python
def suma_lista(lista):
    if not lista:       # Caso base: lista vacía
        return 0
    else:
        return lista[0] + suma_lista(lista[1:])

print(suma_lista([1, 2, 3, 4]))  # 10
```

`lista[0]` es el primer elemento; `lista[1:]` es el resto de la lista.

**Ventajas:** código elegante y útil para problemas naturalmente recursivos (árboles, búsquedas).  
**Desventajas:** puede consumir memoria, ser menos eficiente y resultar más difícil de programar.

## 9. Chuleta de examen

```python
# LAMBDA
doble = lambda x: x * 2

# MAP: transforma todos
dobles = list(map(lambda x: x * 2, [1, 2, 3]))
# [2, 4, 6]

# FILTER: selecciona
pares = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4]))
# [2, 4]

# REDUCE: acumula
from functools import reduce
suma = reduce(lambda acum, x: acum + x, [1, 2, 3])
# 6

# COMPRENSIÓN
cuadrados = [x ** 2 for x in [1, 2, 3]]
# [1, 4, 9]

# RECURSIVIDAD: caso base + caso recursivo
def cuenta_atras(n):
    if n == 0:
        return
    print(n)
    cuenta_atras(n - 1)
```

Cómo reconocer qué usar:
- “Aplicar una operación a cada elemento” → `map`.
- “Quedarse con los que cumplan…” → `filter`.
- “Acumular / obtener un único resultado” → `reduce`.
- “Crear una lista nueva con una expresión” → comprensión.
- “La función se llama a sí misma” → recursividad.
- “Función anónima de una línea” → `lambda`.

## 10. Aclaraciones técnicas

- El PDF escribe “funtools”, pero el módulo correcto es **`functools`**: `from functools import reduce`.
- En Python 3, `map()` y `filter()` devuelven iterables; usa `list(...)` para obtener una lista.
- El tercer argumento de `reduce` es el valor inicial del acumulador.
- La versión recursiva de Fibonacci del PDF funciona para valores pequeños, pero repite cálculos y puede ser lenta para valores grandes.
