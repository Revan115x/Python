
# ==============================================================================
# 1. DATOS DE PARTIDA
# ==============================================================================
material_por_deporte: dict[str, list[str]] = {
    "Tenis": ["M01"],
    "Ciclismo": ["M02", "M05"],
    "Pádel": ["M03"],
    "Natación": ["M04"]
}

almacen: str = [
    "M01:Raqueta Pro:15.5:8",
    "M02:Bicicleta Montaña:25.0:3",
    "M03:Pala Carbono:12.0:0",
    "M04:Neopreno:18.0:6",
    "M05:Casco Ruta:5.0:10"
]

alquileres_socios: dict[str, list[tuple[str, int, int]]] = {
    "12345678A": [("M01", 2, 3), ("M02", 1, 2)], # 2 unidades de M01 durante 3 días
    "87654321B": [("M01", 3, 1), ("M04", 2, 4)],
    "11223344C": [("M05", 10, 1), ("M03", 1, 2),("P67",3,3)]
}

deportes: set[str] = set()
inventario: dict[str, dict[str, str , float , int]] = dict()
for i in almacen:
    separacion : list = i.split(":")
    identificador = separacion[0]
    nombre:str = separacion[1]
    tarifa:float = float (separacion[2])
    disponible:int = int(separacion[3])
    for key,value in material_por_deporte.items():
        if identificador in value:
            deporte:str = key
            deportes.add(deporte)
    inventario[identificador]={
        "nombre":nombre,
        "deporte":deporte,
        "tarifa_dia":tarifa,
        "disponible":disponible,
    }

print(inventario)
print(deportes)

deportes_activos :set =set()

for key,value in alquileres_socios.items():
    id: str = value[0][0]
    unidades: int = int(id[2])
    for key,value in inventario.items():
        unidades_dispo: int = inventario[id]["disponible"]
        categoria: str = inventario[id]["deporte"]
        if id in inventario:
            if unidades_dispo >= unidades:
                deportes_activos.add(categoria)

print(deportes_activos)

dni_socio:str = "12345678A"
total_recaudado: float = 0.0
importe : float = 0.0
Nuevo_Stock : int = 0 

for key,value in alquileres_socios.items():
        id = value[0][0]
        unidades_1: int = value[0][1]
        dias: int = value[0][2]
        for key,value in inventario.items():
            tarifa:float = value["disponible"]
            unidades_dispo: int = value["disponible"]
            if dni_socio in inventario:
                print("mal")
                if unidades_dispo >= unidades:
                    if dias >= 3:
                        Nuevo_Stock = unidades_dispo - unidades_1
                        importe = tarifa * unidades * dias * 0.10
                        inventario[id]["stock"] = Nuevo_Stock
                        total_recaudado += importe
                    else:
                        importe = tarifa * unidades * dias
                        total_recaudado += importe
                        if unidades_dispo == 0:
                            print("NO HAY MATERIA SUFUCIENTE")

print(total_recaudado)

""" calulo_categorias: dict = {}

for key,value in inventario.items():
    categoria:str = value["deporte"]
    tarifa: float = value["tarifa_dia"]
    disponible: int = value["disponible"]

    valor_categoria: float = tarifa * disponible

    if categoria in calulo_categorias:
        calulo_categorias[categoria] += valor_categoria
    else:
        calulo_categorias[categoria] = valor_categoria

print(calulo_categorias) """