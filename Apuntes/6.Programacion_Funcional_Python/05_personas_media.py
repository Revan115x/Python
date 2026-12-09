# EJEMPLOS CON LISTAS DE DICCIONARIOS
personas = [
    {"Nombre": "Alicia", "Edad": 22, "Sexo": "F"},
    {"Nombre": "Bob", "Edad": 25, "Sexo": "M"},
    {"Nombre": "Charlie", "Edad": 33, "Sexo": "M"},
    {"Nombre": "Diana", "Edad": 15, "Sexo": "F"},
    {"Nombre": "Esteban", "Edad": 30, "Sexo": "M"},
    {"Nombre": "Federico", "Edad": 44, "Sexo": "M"}
]

edades = list(map(lambda p: p["Edad"], personas))
print(sum(edades) / len(edades))  # 28.166666666666668

mujeres = list(filter(lambda p: p["Sexo"] == "F", personas))
edades_mujeres = list(map(lambda p: p["Edad"], mujeres))
print(sum(edades_mujeres) / len(edades_mujeres))  # 18.5

def edad_media(personas, sexo):
    seleccion = list(filter(lambda p: p["Sexo"] == sexo, personas))
    edades = list(map(lambda p: p["Edad"], seleccion))
    if len(edades) == 0:
        return 0
    return sum(edades) / len(edades)

print(edad_media(personas, "F"))  # 18.5
