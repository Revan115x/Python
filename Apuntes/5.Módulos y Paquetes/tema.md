
# TEMA III - MÓDULOS Y PAQUETES EN PYTHON

# 1. MÓDULOS

## 1.1. ¿Qué es un módulo?

Un módulo es cualquier archivo de Python que termina en `.py`.

Por ejemplo:
- `operaciones.py`
- `potencias.py`
- `principal.py`

Un módulo puede contener:
- Variables.
- Funciones.
- Clases.
- Instrucciones de Python.

La utilidad principal de los módulos es **reutilizar código**. Podemos escribir funciones en un archivo y utilizarlas desde otro sin tener que copiarlas.

### Ejemplo de estructura

```text
proyecto/
│
├── operaciones.py
└── principal.py
```

Archivo `operaciones.py`:

```python
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b
```

Archivo `principal.py`:

```python
import operaciones

resultado = operaciones.sumar(5, 3)

print(resultado)
```

Resultado:

```text
8
```

**Importante:** para importar un módulo utilizamos el nombre del archivo sin la extensión `.py`.

- Archivo: `operaciones.py`
- Importación: `import operaciones`

---

## 1.2. Importar un módulo completo: `import`

Permite importar todo el módulo.

### Sintaxis

```python
import nombre_modulo
```

Para utilizar una función del módulo escribimos:

```python
nombre_modulo.nombre_funcion()
```

### Ejemplo

```python
import operaciones

print(operaciones.sumar(5, 3))
print(operaciones.restar(10, 4))
```

Resultado:

```text
8
6
```

**¿Qué ocurre?**

- Importamos el módulo `operaciones`.
- Para llamar a una función utilizamos `operaciones.nombre_funcion()`.
- Las funciones siguen perteneciendo al módulo original.

**Cuándo utilizarlo:** cuando queremos importar un módulo completo y distinguir claramente de dónde procede cada función.

---

## 1.3. Importar un módulo con alias: `as`

Un alias permite utilizar un nombre más corto para referirnos a un módulo.

### Sintaxis

```python
import nombre_modulo as alias
```

### Ejemplo

```python
import operaciones as op

print(op.sumar(5, 3))
print(op.restar(10, 4))
```

Resultado:

```text
8
6
```

En lugar de escribir `operaciones.sumar()`, escribimos `op.sumar()`.

**Cuándo utilizarlo:** cuando el nombre del módulo es largo o queremos abreviar su uso.

---

## 1.4. Importar elementos concretos: `from ... import`

No tenemos por qué importar un módulo entero. Podemos importar solamente las funciones, variables o clases que necesitamos.

### Sintaxis

```python
from nombre_modulo import elemento
```

### Ejemplo

```python
from operaciones import sumar

print(sumar(5, 3))
```

Resultado:

```text
8
```

Fíjate en la diferencia:

```python
import operaciones

operaciones.sumar(5, 3)
```

Frente a:

```python
from operaciones import sumar

sumar(5, 3)
```

Con `from ... import` no necesitamos escribir el nombre del módulo delante del elemento importado.

### Importar varios elementos

Separamos los nombres con comas:

```python
from operaciones import sumar, restar
```

Ejemplo:

```python
from operaciones import sumar, restar

print(sumar(10, 5))
print(restar(10, 5))
```

Resultado:

```text
15
5
```

---

## 1.5. Importar elementos con alias

También podemos cambiar el nombre de una función o variable al importarla.

### Sintaxis

```python
from modulo import elemento as alias
```

### Ejemplo

```python
from operaciones import sumar as suma

print(suma(4, 6))
```

Resultado:

```text
10
```

### Resolver conflictos entre nombres iguales

Imagina que tenemos dos módulos con una función llamada `cuadrado()`.

Archivo `potencias.py`:

```python
def cuadrado(numero):
    return numero ** 2
```

Archivo `dibujos.py`:

```python
def cuadrado():
    print("Dibujando un cuadrado")
```

Podemos importar las dos funciones con nombres diferentes:

```python
from potencias import cuadrado as pc
from dibujos import cuadrado as dc

print(pc(3))
dc()
```

Resultado:

```text
9
Dibujando un cuadrado
```

**¿Por qué utilizamos alias?**

Porque ambas funciones se llaman igual. Si las importamos sin alias, la segunda referencia puede sustituir a la primera.

---

## 1.6. Importar todos los elementos: `from ... import *`

### Sintaxis

```python
from nombre_modulo import *
```

Importa los elementos públicos del módulo, es decir, aquellos que no empiezan por `_`.

Ejemplo:

```python
from math import *

print(sqrt(25))
print(cos(pi))
```

Resultado:

```text
5.0
-1.0
```

**Importante:** esta forma aparece en el temario, pero no es recomendable utilizarla habitualmente. Es preferible importar los elementos concretos que necesitamos para evitar conflictos entre nombres.

---

# 2. MÓDULOS DE LA BIBLIOTECA ESTÁNDAR

Python incorpora una biblioteca de módulos que podemos utilizar sin instalarlos previamente.

Los módulos destacados en el PDF son:

| Módulo | Utilidad |
|---|---|
| `sys` | Información y funciones relacionadas con el intérprete y el sistema |
| `os` | Interacción con el sistema operativo |
| `os.path` | Operaciones relacionadas con rutas |
| `io` | Manejo de flujos de datos y ficheros |
| `string` | Utilidades y constantes para cadenas |
| `datetime` | Fechas y horas |
| `math` | Funciones y constantes matemáticas |
| `statistics` | Operaciones estadísticas |
| `random` | Generación de valores pseudoaleatorios |

Ejemplo:

```python
import math
import random
import statistics

print(math.sqrt(25))
print(random.randint(1, 10))
print(statistics.mean([5, 7, 9]))
```

Posible resultado:

```text
5.0
4
7
```

El resultado de `random.randint()` puede cambiar en cada ejecución.

---

# 3. MÓDULO `os`

## 3.1. ¿Para qué sirve?

El módulo `os` permite acceder a funcionalidades del sistema operativo.

Se utiliza principalmente para:
- Consultar el directorio actual.
- Cambiar de directorio.
- Crear carpetas.
- Eliminar archivos y carpetas.
- Renombrar archivos.
- Consultar o modificar permisos.

Importación:

```python
import os
```

## 3.2. Consultar el directorio actual: `os.getcwd()`

Devuelve la ruta del directorio en el que se está ejecutando el programa.

```python
import os

print(os.getcwd())
```

Ejemplo de resultado:

```text
/home/usuario/proyecto
```

No necesita parámetros.

## 3.3. Cambiar el directorio actual: `os.chdir()`

Permite cambiar el directorio de trabajo.

```python
os.chdir("/home/usuario/Documentos")
```

Podemos comprobar el cambio:

```python
print(os.getcwd())
```

El directorio actual será el nuevo.

## 3.4. Comprobar el acceso: `os.access()`

Permite comprobar si tenemos acceso a un archivo o directorio.

Sintaxis:

```python
os.access(ruta, modo)
```

Modos principales:

| Constante | Significado |
|---|---|
| `os.F_OK` | Comprueba si existe |
| `os.R_OK` | Comprueba si se puede leer |
| `os.W_OK` | Comprueba si se puede escribir |
| `os.X_OK` | Comprueba si se puede ejecutar o acceder |

Ejemplo:

```python
import os

ruta = "datos.txt"

if os.access(ruta, os.F_OK):
    print("El archivo existe")
else:
    print("El archivo no existe")
```

Resultado si existe:

```text
El archivo existe
```

## 3.5. Crear un directorio: `os.mkdir()`

Crea una carpeta.

```python
os.mkdir("nueva_carpeta")
```

Si ya existe una carpeta con ese nombre, puede producirse un error.

## 3.6. Crear directorios recursivamente: `os.makedirs()`

Permite crear una estructura de carpetas completa, incluyendo las carpetas intermedias.

```python
os.makedirs("proyecto/documentos/apuntes")
```

Para evitar un error si la ruta ya existe:

```python
os.makedirs("proyecto/documentos/apuntes", exist_ok=True)
```

## 3.7. Eliminar un archivo: `os.remove()`

Elimina un archivo.

```python
os.remove("datos.txt")
```

No sirve para eliminar carpetas.

## 3.8. Eliminar un directorio: `os.rmdir()`

Elimina una carpeta vacía.

```python
os.rmdir("nueva_carpeta")
```

Si la carpeta contiene archivos u otras carpetas, no podrá eliminarse con este método.

## 3.9. Eliminar directorios recursivamente: `os.removedirs()`

Elimina una estructura de directorios vacíos desde el último hacia atrás.

```python
os.removedirs("proyecto/documentos/apuntes")
```

Las carpetas deben estar vacías para poder eliminarse.

## 3.10. Renombrar: `os.rename()`

Permite cambiar el nombre de un archivo o directorio.

Sintaxis:

```python
os.rename(nombre_actual, nombre_nuevo)
```

Ejemplo:

```python
os.rename("datos.txt", "datos_antiguos.txt")
```

## 3.11. Cambiar permisos: `os.chmod()`

Permite cambiar los permisos de un archivo o directorio.

```python
os.chmod("datos.txt", 0o644)
```

El valor `0o644` está expresado en octal.

## 3.12. Cambiar propietario: `os.chown()`

En sistemas compatibles, permite cambiar el propietario y grupo de un archivo.

```python
os.chown("datos.txt", uid, gid)
```

- `uid`: identificador del usuario.
- `gid`: identificador del grupo.

Normalmente requiere permisos suficientes.

## 3.13. Crear un enlace simbólico: `os.symlink()`

Crea un enlace simbólico hacia otro archivo o ruta.

```python
os.symlink("datos.txt", "acceso_datos")
```

- Primer parámetro: ruta a la que apunta el enlace.
- Segundo parámetro: nombre del enlace que se crea.

## 3.14. Cambiar el directorio raíz: `os.chroot()`

Cambia el directorio raíz del proceso.

Es una operación avanzada, dependiente del sistema operativo y normalmente requiere permisos elevados.

No es una operación habitual en programas básicos.

---

# 4. MÓDULO `os.path`

## 4.1. ¿Para qué sirve?

`os.path` proporciona funciones para trabajar con nombres y rutas de archivos y directorios.

Se utiliza a través del módulo `os`:

```python
import os
```

Y sus funciones se llaman así:

```python
os.path.nombre_funcion()
```

## 4.2. Obtener una ruta absoluta: `os.path.abspath()`

Devuelve la ruta absoluta de una ruta.

```python
import os

print(os.path.abspath("datos.txt"))
```

Ejemplo de resultado:

```text
/home/usuario/proyecto/datos.txt
```

## 4.3. Obtener el nombre final: `os.path.basename()`

Devuelve el último componente de una ruta.

```python
ruta = "/home/usuario/documentos/datos.txt"

print(os.path.basename(ruta))
```

Resultado:

```text
datos.txt
```

## 4.4. Comprobar si existe: `os.path.exists()`

Devuelve `True` si la ruta existe y `False` si no existe.

```python
print(os.path.exists("datos.txt"))
```

## 4.5. Obtener el último acceso: `os.path.getatime()`

Devuelve la fecha del último acceso como una marca de tiempo.

```python
print(os.path.getatime("datos.txt"))
```

Para mostrarla como fecha legible:

```python
import os
import datetime

marca = os.path.getatime("datos.txt")

print(datetime.datetime.fromtimestamp(marca))
```

## 4.6. Obtener el tamaño: `os.path.getsize()`

Devuelve el tamaño de un archivo en bytes.

```python
print(os.path.getsize("datos.txt"))
```

Ejemplo:

```text
120
```

El resultado representa 120 bytes.

## 4.7. Comprobar si es una ruta absoluta: `os.path.isabs()`

```python
print(os.path.isabs("/home/usuario/datos.txt"))
```

Resultado en Linux:

```text
True
```

## 4.8. Comprobar si es un archivo: `os.path.isfile()`

Devuelve `True` si la ruta corresponde a un archivo normal existente.

```python
print(os.path.isfile("datos.txt"))
```

## 4.9. Comprobar si es un directorio: `os.path.isdir()`

Devuelve `True` si la ruta corresponde a un directorio existente.

```python
print(os.path.isdir("documentos"))
```

## 4.10. Comprobar si es un enlace simbólico: `os.path.islink()`

```python
print(os.path.islink("acceso_datos"))
```

## 4.11. Comprobar si es un punto de montaje: `os.path.ismount()`

```python
print(os.path.ismount("/"))
```

Comprueba si la ruta es un punto de montaje.

---

# 5. FECHAS Y HORAS: `time` Y `datetime`

## 5.1. Módulo `time`

El módulo `time` permite trabajar con marcas de tiempo y operaciones relacionadas con el tiempo.

Una marca de tiempo Unix representa los segundos transcurridos desde el 1 de enero de 1970 a las 00:00:00 UTC.

Ejemplo:

```python
import time

print(time.time())
```

Resultado aproximado:

```text
1790000000.123
```

El valor cambia dependiendo del momento de ejecución.

## 5.2. Módulo `datetime`

Permite trabajar de una forma más cómoda con fechas y horas.

Importación:

```python
from datetime import datetime, date, time, timedelta
```

Clases principales:

| Clase | Utilidad |
|---|---|
| `datetime` | Fecha y hora |
| `date` | Solamente fecha |
| `time` | Solamente hora |
| `timedelta` | Duración o diferencia de tiempo |

## 5.3. Obtener la fecha y hora actuales: `datetime.now()`

```python
from datetime import datetime

ahora = datetime.now()

print(ahora)
```

Ejemplo:

```text
2026-12-03 10:30:25.123456
```

Obtener partes concretas:

```python
print(ahora.day)
print(ahora.month)
print(ahora.year)

print(ahora.hour)
print(ahora.minute)
print(ahora.second)
```

## 5.4. Obtener la fecha actual: `date.today()`

```python
from datetime import date

hoy = date.today()

print(hoy)
```

Ejemplo:

```text
2026-12-03
```

Podemos obtener sus partes:

```python
print(hoy.day)
print(hoy.month)
print(hoy.year)
```

## 5.5. Crear una fecha: `date()`

Sintaxis:

```python
date(año, mes, día)
```

Ejemplo:

```python
from datetime import date

fecha = date(2026, 12, 25)

print(fecha)
```

Resultado:

```text
2026-12-25
```

## 5.6. Crear una hora: `time()`

Sintaxis:

```python
time(hora, minuto, segundo)
```

Ejemplo:

```python
from datetime import time

hora = time(10, 30, 45)

print(hora)
```

Resultado:

```text
10:30:45
```

## 5.7. Comparar fechas y horas

Podemos utilizar los operadores habituales:

- `>`
- `<`
- `>=`
- `<=`
- `==`
- `!=`

Ejemplo con horas:

```python
from datetime import time

hora1 = time(10, 5, 0)
hora2 = time(23, 15, 0)

print(hora1 > hora2)
```

Resultado:

```text
False
```

Ejemplo con fechas:

```python
from datetime import date

fecha1 = date(2026, 12, 3)
fecha2 = date(2026, 12, 5)

print(fecha1 < fecha2)
```

Resultado:

```text
True
```

---

# 6. DURACIONES CON `timedelta`

`timedelta` representa una duración de tiempo.

Permite sumar o restar días, horas, minutos, segundos y semanas a una fecha u hora.

Importación:

```python
from datetime import date, datetime, timedelta
```

## 6.1. Sumar días

```python
from datetime import date, timedelta

hoy = date.today()

manana = hoy + timedelta(days=1)

print(manana)
```

Si hoy es 2026-12-03:

```text
2026-12-04
```

## 6.2. Restar días

```python
ayer = hoy - timedelta(days=1)

print(ayer)
```

Si hoy es 2026-12-03:

```text
2026-12-02
```

## 6.3. Sumar semanas

```python
futura = hoy + timedelta(weeks=2)
```

## 6.4. Trabajar con horas y minutos

```python
duracion = timedelta(hours=2, minutes=30)

print(duracion)
```

Resultado:

```text
2:30:00
```

## 6.5. Calcular la diferencia entre dos fechas

```python
from datetime import date

fecha1 = date(2026, 12, 3)
fecha2 = date(2026, 12, 10)

diferencia = fecha2 - fecha1

print(diferencia)
print(diferencia.days)
```

Resultado:

```text
7 days, 0:00:00
7
```

## 6.6. Calcular la diferencia entre dos fechas y horas

```python
from datetime import datetime

fecha1 = datetime(2026, 12, 3, 10, 0, 0)
fecha2 = datetime(2026, 12, 3, 12, 30, 0)

diferencia = fecha2 - fecha1

print(diferencia)
```

Resultado:

```text
2:30:00
```

---

# 7. FORMATEAR Y CONVERTIR FECHAS

## 7.1. Convertir una fecha a texto: `strftime()`

`strftime()` convierte una fecha u hora en una cadena de texto con el formato que indiquemos.

Sintaxis:

```python
fecha.strftime("formato")
```

Códigos más utilizados:

| Código | Significado | Ejemplo |
|---|---|---|
| `%d` | Día del mes | `03` |
| `%m` | Mes | `12` |
| `%Y` | Año con cuatro cifras | `2026` |
| `%y` | Año con dos cifras | `26` |
| `%H` | Hora (formato 24 h) | `15` |
| `%I` | Hora (formato 12 h) | `03` |
| `%M` | Minutos | `30` |
| `%S` | Segundos | `45` |
| `%A` | Nombre del día | `Thursday` |
| `%a` | Nombre abreviado del día | `Thu` |
| `%B` | Nombre del mes | `December` |
| `%b` | Nombre abreviado del mes | `Dec` |

Ejemplo:

```python
from datetime import date

fecha = date(2026, 12, 3)

print(fecha.strftime("%d/%m/%Y"))
```

Resultado:

```text
03/12/2026
```

Ejemplo con hora:

```python
from datetime import time

hora = time(10, 5, 0)

print(hora.strftime("%H:%M:%S"))
```

Resultado:

```text
10:05:00
```

## 7.2. Convertir texto a fecha: `strptime()`

`strptime()` hace lo contrario: convierte una cadena de texto en una fecha u hora.

Sintaxis:

```python
datetime.strptime(texto, formato)
```

Ejemplo:

```python
from datetime import datetime

fecha = datetime.strptime("12/10/2017", "%d/%m/%Y")

print(fecha)
```

Resultado:

```text
2017-10-12 00:00:00
```

**Diferencia importante:**

| Método | Qué hace |
|---|---|
| `strftime()` | Fecha u hora → texto |
| `strptime()` | Texto → fecha y hora |

---

# 8. MÓDULO `calendar`

El módulo `calendar` permite trabajar con calendarios.

Importación:

```python
import calendar
```

## 8.1. Mostrar el calendario de un mes: `calendar.month()`

Sintaxis:

```python
calendar.month(año, mes)
```

Ejemplo:

```python
import calendar

print(calendar.month(2026, 12))
```

Resultado:

```text
   December 2026
Mo Tu We Th Fr Sa Su
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28 29 30 31
```

El resultado se adapta al mes y al año indicados.

## 8.2. Mostrar el calendario de un año: `TextCalendar().formatyear()`

Permite generar el calendario de todo un año.

Ejemplo:

```python
import calendar

calendario = calendar.TextCalendar(calendar.MONDAY)

print(calendario.formatyear(2026, 2, 1, 1, 2))
```

Parámetros del ejemplo:
- `2026`: año que queremos mostrar.
- `2`: anchura de cada columna del mes.
- `1`: número de líneas entre meses.
- `1`: número de líneas entre semanas.
- `2`: número de columnas de meses.

## 8.3. Mostrar los elementos de un módulo: `dir()`

La función `dir()` permite consultar los nombres de los elementos disponibles en un módulo u objeto.

Ejemplo:

```python
import math

print(dir(math))
```

Devuelve una lista con los nombres de las funciones, constantes y otros elementos del módulo.

También podemos utilizar:

```python
import calendar

print(dir(calendar))
```

---

# 9. OTRAS LIBRERÍAS

El PDF distingue entre la biblioteca estándar de Python y otras librerías que necesitan instalarse.

Estas librerías amplían las funcionalidades de Python.

| Librería | Utilidad |
|---|---|
| NumPy | Funciones matemáticas avanzadas y arrays |
| SciPy | Funciones matemáticas y científicas |
| matplotlib | Análisis y representación gráfica de datos |
| Pandas | Manejo y análisis de estructuras de datos |
| Requests | Acceso a internet mediante HTTP |

**Importante:** estas librerías no forman parte de la biblioteca estándar. Normalmente se instalan con `pip`.

Ejemplo de instalación:

```bash
pip install numpy
```

Ejemplo de importación:

```python
import numpy
```

En el caso de Requests:

```bash
pip install requests
```

Y su importación:

```python
import requests
```

---

# 10. PAQUETES

## 10.1. ¿Qué es un paquete?

Un paquete es una carpeta que contiene módulos de Python.

Sirve para organizar los módulos de un proyecto y agrupar aquellos que están relacionados.

Según la estructura tradicional explicada en el PDF, una carpeta se considera un paquete cuando contiene un archivo llamado:

```text
__init__.py
```

Este archivo puede estar vacío.

### Ejemplo de estructura

```text
proyecto/
│
├── principal.py
│
└── operaciones/
    │
    ├── __init__.py
    ├── potencias.py
    └── sumas.py
```

En este ejemplo:
- `operaciones` es el paquete.
- `potencias.py` es un módulo.
- `sumas.py` es otro módulo.
- `__init__.py` identifica la estructura del paquete en el modelo tradicional.

Un paquete también puede contener otros subpaquetes.

## 10.2. Importar un módulo de un paquete

Sintaxis:

```python
import paquete.modulo
```

Ejemplo:

```python
import operaciones.potencias

print(operaciones.potencias.cubo(3))
```

Resultado:

```text
27
```

Al importar de esta forma, se escribe el nombre del paquete y del módulo para acceder a la función.

## 10.3. Importar un elemento concreto de un paquete

Sintaxis:

```python
from paquete.modulo import elemento
```

Ejemplo:

```python
from operaciones.potencias import cubo

print(cubo(3))
```

Resultado:

```text
27
```

En este caso no necesitamos escribir el nombre del paquete ni del módulo al llamar a `cubo()`.

## 10.4. Importar varios módulos de un paquete

Podemos importar varios módulos separados por comas:

```python
from operaciones import potencias, sumas
```

Después podemos utilizar sus funciones:

```python
print(potencias.cubo(3))
print(sumas.sumar(5, 4))
```

---

# 11. PAQUETES DISTRIBUIBLES

## 11.1. ¿Qué es un paquete distribuible?

Un paquete distribuible es un paquete que preparamos para que pueda instalarse y utilizarse desde otros proyectos o ubicaciones.

Python busca los módulos en:
- El directorio actual y las rutas de búsqueda correspondientes.
- Las rutas almacenadas en `sys.path`.

Si un paquete no está en una ruta que Python pueda encontrar, no podremos importarlo normalmente.

Para distribuir un paquete podemos prepararlo para su instalación.

## 11.2. Crear el archivo `setup.py`

Según el procedimiento del PDF, primero creamos un archivo llamado:

```text
setup.py
```

Este archivo contiene información del paquete:
- Nombre.
- Versión.
- Autor.
- Descripción.
- Paquetes que se van a distribuir.

Para ello se utiliza `setuptools`, que proporciona la función `setup()`.

Ejemplo básico:

```python
from setuptools import setup, find_packages

setup(
    name="mipaquete",
    version="1.0",
    description="Mi primer paquete de Python",
    author="Mi nombre",
    packages=find_packages()
)
```

El archivo `setup.py` se coloca al mismo nivel que la carpeta del paquete, no dentro de ella.

## 11.3. Generar el paquete distribuible

El procedimiento que aparece en el PDF utiliza este comando:

```bash
python3 setup.py sdist
```

Este comando genera una distribución del paquete.

Tradicionalmente se crea una carpeta `dist` con un archivo comprimido que se puede distribuir.

## 11.4. Instalar el paquete

Desde la terminal, dentro de la carpeta `dist`, el PDF indica:

```bash
pip3 install archivo
```

En la práctica, se indica la ruta o el nombre del archivo de distribución que queremos instalar.

También podemos instalar directamente un archivo comprimido:

```bash
pip install dist/mipaquete-1.0.tar.gz
```

## 11.5. Desinstalar un paquete

Para eliminar un paquete instalado:

```bash
pip3 uninstall nombrepaquete
```

Ejemplo:

```bash
pip uninstall mipaquete
```

---

# 12. RESUMEN RÁPIDO PARA EL EXAMEN

## Importaciones

| Necesito... | Sintaxis |
|---|---|
| Importar un módulo | `import modulo` |
| Importar con alias | `import modulo as alias` |
| Importar una función | `from modulo import funcion` |
| Importar varias funciones | `from modulo import f1, f2` |
| Importar con alias una función | `from modulo import funcion as alias` |
| Importar todo | `from modulo import *` |

## Módulo `os`

| Necesito... | Función |
|---|---|
| Saber dónde estoy | `os.getcwd()` |
| Cambiar de directorio | `os.chdir(ruta)` |
| Comprobar acceso | `os.access(ruta, modo)` |
| Crear una carpeta | `os.mkdir(ruta)` |
| Crear carpetas intermedias | `os.makedirs(ruta)` |
| Eliminar archivo | `os.remove(ruta)` |
| Eliminar carpeta vacía | `os.rmdir(ruta)` |
| Eliminar directorios vacíos | `os.removedirs(ruta)` |
| Renombrar | `os.rename(actual, nuevo)` |
| Cambiar permisos | `os.chmod(ruta, permisos)` |
| Crear enlace simbólico | `os.symlink(origen, destino)` |

## Módulo `os.path`

| Necesito... | Función |
|---|---|
| Ruta absoluta | `os.path.abspath(ruta)` |
| Nombre final de la ruta | `os.path.basename(ruta)` |
| Comprobar existencia | `os.path.exists(ruta)` |
| Último acceso | `os.path.getatime(ruta)` |
| Tamaño en bytes | `os.path.getsize(ruta)` |
| Saber si es absoluta | `os.path.isabs(ruta)` |
| Saber si es archivo | `os.path.isfile(ruta)` |
| Saber si es directorio | `os.path.isdir(ruta)` |
| Saber si es enlace | `os.path.islink(ruta)` |
| Saber si es punto de montaje | `os.path.ismount(ruta)` |

## Fechas y horas

| Necesito... | Sintaxis |
|---|---|
| Fecha y hora actual | `datetime.now()` |
| Fecha actual | `date.today()` |
| Crear fecha | `date(año, mes, día)` |
| Crear hora | `time(hora, minuto, segundo)` |
| Sumar/restar tiempo | `timedelta(days=1)` |
| Fecha a texto | `strftime(formato)` |
| Texto a fecha | `strptime(texto, formato)` |
| Diferencia entre fechas | `fecha2 - fecha1` |

## Calendarios y módulos

| Necesito... | Sintaxis |
|---|---|
| Calendario de un mes | `calendar.month(año, mes)` |
| Calendario de un año | `TextCalendar().formatyear(año)` |
| Ver elementos de un módulo | `dir(modulo)` |

## Paquetes

| Necesito... | Sintaxis |
|---|---|
| Importar módulo de paquete | `import paquete.modulo` |
| Importar función de paquete | `from paquete.modulo import funcion` |
| Importar módulos del paquete | `from paquete import modulo1, modulo2` |
| Instalar paquete | `pip install paquete` |
| Desinstalar paquete | `pip uninstall paquete` |

---

# 13. ACLARACIONES Y ACTUALIZACIONES DEL PDF

Esta sección distingue algunos detalles del documento original de la forma correcta de trabajar actualmente.

### 13.1. `os.chown()`

En el PDF aparece:

```python
os.chown(path, permisos)
```

La firma correcta utiliza tres argumentos:

```python
os.chown(path, uid, gid)
```

No confundir con `os.chmod()`, que sí trabaja con permisos.

### 13.2. `os.mkdirs()`

En el PDF aparece `os.mkdirs()`. La función habitual y correcta del módulo `os` es:

```python
os.makedirs()
```

### 13.3. Límite del año 2038

El PDF afirma que `time` no puede manejar fechas posteriores a 2038 por un desbordamiento de `float`.

Esta afirmación está desactualizada y generalizada: el límite de 2038 afecta principalmente a sistemas que utilizan marcas de tiempo Unix con representación de 32 bits. No es un límite universal de Python.

### 13.4. Nombre de Requests

En el PDF aparece `Request`, pero la librería habitual se llama:

```text
requests
```

Instalación:

```bash
pip install requests
```

Importación:

```python
import requests
```

### 13.5. `__init__.py`

El PDF explica el modelo tradicional de paquetes, en el que se utiliza `__init__.py`.

En versiones actuales de Python existen también los paquetes de espacio de nombres, que pueden funcionar sin ese archivo. Para seguir el temario y los ejercicios de clase, utiliza la estructura con `__init__.py`.

### 13.6. `setup.py sdist`

El procedimiento del PDF utiliza `setup.py sdist`. Es un método tradicional que sigue siendo útil para entender el material de clase, aunque actualmente existen formas más modernas de construir paquetes, como `pyproject.toml`.

Para el examen, reconoce el procedimiento explicado por tu profesor.
