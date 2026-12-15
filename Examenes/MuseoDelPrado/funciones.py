def construir_mapa_maestro(ubicacion_salas: dict, ficha_obras: dict)-> tuple[set, dict]:
    mapa_prado : dict = {}
    autores : set = ()
    for i in ficha_obras:
        codigo_obra = i
        titulo: str = ficha_obras[i]["datos_base"][0]
        autor: str= ficha_obras[i]["datos_base"][1]
        anio : int= ficha_obras[i]["datos_base"][2]
        seguro: float = ficha_obras[i]["tasacion"][0]
        riesgo: str = ficha_obras[i]["tasacion"][1]
        paises_visitados: str = [i]["historial_movimientos"][2]
        encontrado : bool = False
        autores=set.add(autor)

        for key,valor in ubicacion_salas.items():
            if codigo_obra in valor[2]:
                ubicacion_actual : tuple = key[0],key[1],valor[0]
                encontrado = True
        if encontrado == False:
            ubicacion_actual : tuple = "Almacén",0, "Bóveda Subterránea"

        mapa_prado[codigo_obra] = {
            "titulo": titulo,
            "autor": autor,
            "seguro": seguro,
            "riesgo": riesgo,
            "ubicacion_actual": ubicacion_actual,
            "paises_visitados": paises_visitados
        }

    return autores,mapa_prado