
from datetime import datetime, date, time

# 1. FECHA Y HORA ACTUAL

ahora = datetime.now()

print(ahora)
# Ejemplo: 2026-12-03 10:30:25.123456


# 2. OBTENER PARTES DE LA FECHA Y HORA

print(ahora.day)       # Día
print(ahora.month)     # Mes
print(ahora.year)      # Año

print(ahora.hour)      # Hora
print(ahora.minute)    # Minutos
print(ahora.second)    # Segundos


# 3. OBTENER SOLAMENTE LA FECHA

hoy = date.today()

print(hoy)
# Ejemplo: 2026-12-03


# 4. CREAR UNA FECHA MANUALMENTE

fecha = date(2026, 12, 25)

print(fecha)
# 2026-12-25


# 5. CREAR UNA HORA MANUALMENTE

hora = time(10, 30, 45)

print(hora)
# 10:30:45


# 6. COMPARAR FECHAS

fecha1 = date(2026, 12, 3)
fecha2 = date(2026, 12, 10)

print(fecha1 < fecha2)
# True


# 7. COMPARAR HORAS

hora1 = time(10, 5, 0)
hora2 = time(23, 15, 0)

print(hora1 > hora2)
# False
