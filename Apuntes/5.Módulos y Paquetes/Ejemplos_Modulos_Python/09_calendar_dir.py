
import calendar
from datetime import date

# 1. CALENDARIO DE UN MES CONCRETO

print(calendar.month(2026, 12))


# 2. CALENDARIO DEL MES ACTUAL

hoy = date.today()

print(calendar.month(hoy.year, hoy.month))


# 3. CALENDARIO DE TODO UN AÑO

cal = calendar.TextCalendar(calendar.MONDAY)

print(cal.formatyear(2026))


# 4. VER LOS ELEMENTOS DE UN MODULO

import math

print(dir(math))


# 5. VER LOS ELEMENTOS DE CALENDAR

print(dir(calendar))
