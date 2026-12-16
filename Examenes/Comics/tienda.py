# ==============================================================================
# 1. DATOS DE PARTIDA 
# ==============================================================================

secciones_tienda = {
    "Manga": ["M01", "M02", "M03"],
    "Superheroes": ["S01", "S02"],
    "Comic europeo": ["E01", "E02"],
    "Coleccionismo": ["C01", "C02"]
}

# Fichas de los productos:
# ID -> (titulo, autor, editorial, precio, stock)

fichas_comics = {
    "M01": ("One Piece Vol. 1", "Eiichiro Oda", "Planeta", "9.95", "8"),
    "M02": ("Chainsaw Man Vol. 1", "Tatsuki Fujimoto", "Norma", "8.50", "4"),
    "M03": ("Berserk Vol. 1", "Kentaro Miura", "Panini", "15.00", "2"),

    "S01": ("Batman: Año Uno", "Frank Miller", "ECC", "19.90", "3"),
    "S02": ("Spiderman: Blue", "Jeph Loeb", "Panini", "17.50", "5"),

    "E01": ("Blacksad Integral", "Juan Díaz Canales", "Norma", "32.00", "2"),
    "E02": ("Tintín en la Luna", "Hergé", "Juventud", "16.00", "6"),

    "C01": ("Figura Luffy", "Eiichiro Oda", "Bandai", "29.90", "3"),
    "C02": ("Funko Batman", "Funko", "Funko", "14.00", "1"),

    "X01": ("Artbook Coleccionista", "Hayao Miyazaki", "Planeta", "24.00", "2")
}

# Histórico de ventas:
# (id_producto, unidades_solicitadas, descuento_porcentaje)

ventas = [
    ("M01", 3, 10),
    ("C01", 1, 5),
    ("S01", 3, 0),
    ("M01", 6, 0),
    ("C02", 1, 0),
    ("X99", 1, 0),
    ("E01", 1, 15),
    ("M03", 2, 0),
    ("C01", 2, 0),
    ("X01", 1, 10)
]


# ==============================================================================
# 2. FUNCIONES A IMPLEMENTAR 
# ==============================================================================

def preparar_catalogo(secciones_tienda, fichas_comics):

    secciones_set = set()
    catalogo_dict = dict()

    for seccion,datos in secciones_tienda.items():
        sec = seccion
        secciones_set.add(sec)

    for id,info in fichas_comics.items():
        identificador : str = id
        titulo:str = info[0]
        autor:str= info[1]
        editorial:str = info[2]
        precio: float = info[3]
        stock: int = info[4]
        encontrado : bool = False

        for seccion,datos in secciones_tienda.items():
            if identificador in datos:
                encontrado=True
                break

        if encontrado == False:
            seccion = "Almacen"

        catalogo_dict[identificador] = {
            "titulo":titulo,
            "autor":autor,
            "editorial":editorial,
            "seccion":seccion,
            "precio":float (precio),
            "stock":int(stock)
        }

    return secciones_set,catalogo_dict

secciones_set,catalogo_dict = preparar_catalogo(secciones_tienda, fichas_comics)

print(catalogo_dict)

def obtener_secciones_vendidas(ventas, catalogo_dict):

    ventas_sec: set = set()

    for i in ventas:
        identificador: str = i[0]
        ventas_soli: int = i[1]
        if identificador in catalogo_dict:
            stock_disp: int = catalogo_dict[identificador]["stock"]

            # 3. Comprobar si hay stock suficiente
            if stock_disp >= ventas_soli:

                # 4. Obtener su sección
                seccion_venta: str =  catalogo_dict[identificador]["seccion"]

                # 5. Añadir sección al conjunto
                ventas_sec.add(seccion_venta)

    return ventas_sec

ventas_sec = obtener_secciones_vendidas(ventas, catalogo_dict)

print(ventas_sec)

def procesar_ventas(ventas, catalogo_dict):
    Nuevo_Stock : int = 0
    importe : float = 0.0
    total_recaudado: float = 0.0
    productos_agotados : list = []

    for i in ventas:
        identificador: str = i[0]
        ventas_soli: int = i[1]
        descuento: int = i[2]

        if identificador in catalogo_dict:
            stock_disp: int  = catalogo_dict[identificador]["stock"]
            Precio_producto: float = catalogo_dict[identificador]["precio"]

            if stock_disp >= ventas_soli:
                Nuevo_Stock = stock_disp - ventas_soli
                importe = Precio_producto * ventas_soli * (1 - descuento / 100)
                total_recaudado += importe
                catalogo_dict[identificador]["stock"] = Nuevo_Stock

                if Nuevo_Stock == 0:
                        if identificador not in productos_agotados:
                            productos_agotados.append(identificador)
            else:
                print("TUS UNIDADES SOLICIDADAS :", ventas_soli)
                print("UNIDADES STOCK :", stock_disp)
        else:
            print("EL HIJUEPUTA PRODUCTO NO EXISTE")

    return (total_recaudado, productos_agotados)

Productos_Tuple : tuple = procesar_ventas(ventas, catalogo_dict)

print(Productos_Tuple)

def generar_informe_editoriales(catalogo_dict: dict) -> dict:
    informe_editoriales: dict = {}

    for identificador, datos in catalogo_dict.items():
        editorial: str = datos["editorial"]
        precio: float = datos["precio"]
        stock: int = datos["stock"]

        valor_producto: float = precio * stock

        if editorial in informe_editoriales:
            informe_editoriales[editorial] += valor_producto
        else:
            informe_editoriales[editorial] = valor_producto

    return informe_editoriales