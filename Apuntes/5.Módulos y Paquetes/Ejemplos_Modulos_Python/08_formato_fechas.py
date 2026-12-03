
from datetime import datetime, date, time

# 1. CONVERTIR UNA FECHA A TEXTO: strftime()

fecha = date(2026, 12, 3)

print(fecha.strftime("%d/%m/%Y"))
# 03/12/2026

print(fecha.strftime("%Y-%m-%d"))
# 2026-12-03


# 2. FORMATEAR UNA HORA

hora = time(10, 5, 30)

print(hora.strftime("%H:%M:%S"))
# 10:05:30


# 3. FORMATEAR FECHA Y HORA

ahora = datetime(2026, 12, 3, 10, 5, 30)

print(ahora.strftime("%d/%m/%Y %H:%M:%S"))
# 03/12/2026 10:05:30


# 4. CONVERTIR TEXTO A FECHA: strptime()

texto = "12/10/2017"

fecha_convertida = datetime.strptime(texto, "%d/%m/%Y")

print(fecha_convertida)
# 2017-10-12 00:00:00


# 5. OTRO EJEMPLO DE CONVERSION

texto = "03-12-2026 15:30"

fecha_convertida = datetime.strptime(texto, "%d-%m-%Y %H:%M")

print(fecha_convertida)
# 2026-12-03 15:30:00
