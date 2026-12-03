
from datetime import date, datetime, timedelta

# 1. FECHA ACTUAL

hoy = date.today()

print(hoy)


# 2. SUMAR UN DIA

manana = hoy + timedelta(days=1)

print(manana)


# 3. RESTAR UN DIA

ayer = hoy - timedelta(days=1)

print(ayer)


# 4. SUMAR UNA SEMANA

semana_siguiente = hoy + timedelta(weeks=1)

print(semana_siguiente)


# 5. SUMAR DIAS Y HORAS

futura = hoy + timedelta(days=5, hours=3)

print(futura)


# 6. DIFERENCIA ENTRE DOS FECHAS

fecha1 = date(2026, 12, 3)
fecha2 = date(2026, 12, 10)

diferencia = fecha2 - fecha1

print(diferencia)
# 7 days, 0:00:00

print(diferencia.days)
# 7


# 7. DIFERENCIA ENTRE DOS FECHAS Y HORAS

inicio = datetime(2026, 12, 3, 10, 0, 0)
fin = datetime(2026, 12, 3, 12, 30, 0)

diferencia = fin - inicio

print(diferencia)
# 2:30:00
