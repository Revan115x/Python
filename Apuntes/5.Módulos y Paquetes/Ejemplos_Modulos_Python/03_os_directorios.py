
import os

# 1. CONSULTAR EL DIRECTORIO ACTUAL

print(os.getcwd())


# 2. CREAR UNA CARPETA

if not os.path.exists("prueba_os"):
    os.mkdir("prueba_os")

print("Carpeta creada")


# 3. CREAR VARIAS CARPETAS

os.makedirs("prueba_os/documentos/apuntes", exist_ok=True)

print("Estructura creada")


# 4. COMPROBAR SI EXISTE UNA RUTA

if os.path.exists("prueba_os"):
    print("La carpeta existe")


# 5. COMPROBAR SI ES UN DIRECTORIO

if os.path.isdir("prueba_os"):
    print("Es un directorio")


# 6. CAMBIAR EL DIRECTORIO ACTUAL

# Guarda primero la ubicación original.
ruta_original = os.getcwd()

os.chdir("prueba_os")

print("Nuevo directorio:")
print(os.getcwd())

# Volver al directorio original.
os.chdir(ruta_original)

print("Directorio restaurado:")
print(os.getcwd())
