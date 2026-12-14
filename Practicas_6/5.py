""" Declara un diccionario con los nombres y notas en servidor de unos alumnos.
Programa que permita filtrar lista de aprobados, lista de suspensos, lista de alumnos
con nota superior a otra introducida """

Alumnos = {
    "Luis": 8.5,
    "Carlos": 4.2,
    "María": 9.0,
    "Pedro": 3.5,
    "Ana": 6.7,
    "Javier": 5.0,
    "Lucía": 7.8,
    "David": 2.9,
    "Sergio": 4.8,
    "Marta": 6.0
}

nota = float( input("DIME UNA NOTA :"))

Aprobados = list(filter(lambda t:t[1] >= 5,Alumnos.items()))
suspensos = list(filter(lambda t:t[1] < 5,Alumnos.items()))
porNota = list(filter(lambda t:t[1] > nota ,Alumnos.items()))

print("Aprobados ",Aprobados)
print("Suspensos ",suspensos)
print("Por nota mayor a ",nota," son :", porNota)