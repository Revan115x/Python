
import os

# CREAR UN ARCHIVO PARA HACER LAS PRUEBAS

with open("ejemplo.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Contenido de prueba")


ruta = "ejemplo.txt"


# 1. RUTA ABSOLUTA

print(os.path.abspath(ruta))
# Ejemplo: /home/usuario/proyecto/ejemplo.txt


# 2. NOMBRE DEL ARCHIVO

print(os.path.basename(ruta))
# ejemplo.txt


# 3. COMPROBAR SI EXISTE

print(os.path.exists(ruta))
# True


# 4. TAMAÑO DEL ARCHIVO EN BYTES

print(os.path.getsize(ruta))
# Depende del contenido escrito


# 5. COMPROBAR SI ES ABSOLUTA

print(os.path.isabs(ruta))
# False, porque es una ruta relativa


# 6. COMPROBAR SI ES UN ARCHIVO

print(os.path.isfile(ruta))
# True


# 7. COMPROBAR SI ES UN DIRECTORIO

print(os.path.isdir(ruta))
# False


# 8. OBTENER LA FECHA DEL ULTIMO ACCESO

print(os.path.getatime(ruta))
# Devuelve una marca de tiempo


# 9. COMPROBAR SI ES UN ENLACE SIMBOLICO

print(os.path.islink(ruta))
# False normalmente


# 10. COMPROBAR SI ES UN PUNTO DE MONTAJE

print(os.path.ismount("/"))
# True normalmente en Linux
