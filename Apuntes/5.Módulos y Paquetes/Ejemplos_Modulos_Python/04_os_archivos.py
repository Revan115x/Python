
import os

# CREAR UN ARCHIVO DE PRUEBA

with open("datos.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Hola, estoy probando el modulo os")


# COMPROBAR SI EXISTE

if os.access("datos.txt", os.F_OK):
    print("El archivo existe")


# COMPROBAR SI SE PUEDE LEER

if os.access("datos.txt", os.R_OK):
    print("Se puede leer")


# RENOMBRAR EL ARCHIVO

os.rename("datos.txt", "datos_nuevos.txt")

print("Archivo renombrado")


# COMPROBAR SI EXISTE EL NUEVO NOMBRE

print(os.path.exists("datos_nuevos.txt"))  # True


# ELIMINAR EL ARCHIVO

os.remove("datos_nuevos.txt")

print("Archivo eliminado")


# ELIMINAR UNA CARPETA VACIA

if os.path.exists("carpeta_vacia"):
    os.rmdir("carpeta_vacia")
