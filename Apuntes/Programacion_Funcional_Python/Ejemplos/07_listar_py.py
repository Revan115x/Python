# LISTAR ARCHIVOS .PY DEL DIRECTORIO ACTUAL
import os
ficheros_python = [f for f in os.listdir(".") if f.endswith(".py")]
print(ficheros_python)  # Depende del contenido del directorio.
