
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


# ==============================================================================
# 2. FUNCIONES A IMPLEMENTAR
# ==============================================================================

def construir_inventario(material_por_deporte,almacen):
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

    return  deportes,inventario


def obtener_deportes_activos(alquileres_socios,inventario):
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

    return deportes_activos
            

def procesar_alquileres(dni_socio,alquileres_socios,inventario ):
    total_recaudado: float = 0.0
    importe : float = 0.0
    Nuevo_Stock : int = 0 

    for key,value in alquileres_socios.items():
            unidades: int = value[0][1]
            dias: int = value[0][2]
            for key,value in inventario.items():
                tarifa:float = value["disponible"]
                unidades_dispo: int = value["disponible"]
                if dni_socio in inventario:
                    if unidades_dispo >= unidades:
                        if dias >= 3:
                            Nuevo_Stock = unidades_dispo - unidades
                            importe = (tarifa * unidades * dias) * 0.10
                            total_recaudado += importe
                            inventario[key]["stock"] = Nuevo_Stock
                        else:
                            Nuevo_Stock = unidades_dispo - unidades
                            importe = tarifa * unidades * dias
                            total_recaudado += importe
                            if unidades_dispo == 0:
                                print("NO HAY MATERIA SUFUCIENTE")
                                """ me eh liado mucho con esta """
    return total_recaudado

def calcular_valor_almacen_por_deporte(inventario_dict): 
    calulo_categorias: dict = {}

    for key,value in inventario_dict.items():
        categoria:str = value["deporte"]
        tarifa: float = value["tarifa_dia"]
        disponible: int = value["disponible"]

        valor_categoria: float = tarifa * disponible

        if categoria in calulo_categorias:
            calulo_categorias[categoria] += valor_categoria
        else:
            calulo_categorias[categoria] = valor_categoria

    return calulo_categorias


# ==============================================================================
# 3. PROGRAMA PRINCIPAL (MAIN)
# ==============================================================================

# 1. Construir estructuras iniciales
deportes: set[str]
inventario: dict[str, dict[str, str , float , int]]
deportes, inventario = construir_inventario(material_por_deporte, almacen)

print("=== DEPORTES DEL CLUB ===")
print(deportes)

print("\n=== INVENTARIO ===")
cod: str
datos: dict[str, str , float , int]
for cod, datos in inventario.items():
    print(f"{cod}: {datos}")

# 2. Deportes con actividad efectiva
activos: set[str] = obtener_deportes_activos(alquileres_socios, inventario)
print(f"\nDeportes con alquileres efectivos: {activos}")

# 3. Procesar alquileres
recaudacion: float
dni_socio="12345678A"
recaudacion=procesar_alquileres(dni_socio,alquileres_socios, inventario)

print("\n--- RESUMEN DE CAJA ---")
print(f"Total recaudado: {recaudacion:.2f} €")


# 4. Valor diario restante por deporte
valor_almacen: dict[str, float] = calcular_valor_almacen_por_deporte(inventario)

print("\n--- VALOR ALMACÉN POR DEPORTE ---")
deporte: str
valor: float 
for deporte, valor in valor_almacen.items():
    print(f"- {deporte}: {valor:.2f} €/día")

print()

