
# ==============================================================================
# 1. DATOS DE PARTIDA
# ==============================================================================

categorias_lista: list[str] = [
    "Portátiles", "Periféricos", "Monitores",
    "Almacenamiento", "Periféricos", "Monitores"
]

ids_lista: list[str] = ["P01", "P02", "P03", "P04", "P05"]

datos_lista: list[list[str]] = [
    ["Teclado Mecánico", "Periféricos", "60.0", "15"],
    ["Monitor 4K 27\"", "Monitores", "300.0", "5"],
    ["Ratón Inalámbrico", "Periféricos", "25.0", "0"],
    ["Disco SSD 1TB", "Almacenamiento", "80.0", "20"],
    ["Laptop Gaming", "Portátiles", "1200.0", "3"],
]

# Cada tupla contiene: (ID del producto, unidades vendidas, descuento %)
ventas: list[tuple[str, int, int]] = [
    ("P01", 2, 10),
    ("P05", 1, 5),
    ("P01", 1, 0),
    ("P04", 5, 15),
    ("P01", 6, 0),
    ("P03", 2, 0),
    ("P06", 3, 5)
]


# ==============================================================================
# 2. FUNCIONES A IMPLEMENTAR
# ==============================================================================

# ------------------------------------------------------------------------------
# A. PREPARAR ESTRUCTURAS
# ------------------------------------------------------------------------------

def preparar_estructuras(categorias_lista, ids_lista, datos_lista):

    # Creamos un conjunto vacío para guardar categorías sin repetir.
    categorias_set: set[str] = set()

    # Creamos un diccionario vacío para guardar todos los productos.
    catalogo_dict: dict = {}

    # Convertimos la lista de categorías en un conjunto.
    categorias_set = set(categorias_lista)

    # zip relaciona cada ID con su correspondiente lista de datos.
    productos = zip(ids_lista, datos_lista)

    # Recorremos los productos: id_producto será el ID y datos los datos del producto.
    for id_producto, datos in productos:

        # Creamos un diccionario dentro del catálogo para cada producto.
        catalogo_dict[id_producto] = {

            # Posición 0: nombre del producto.
            "nombre": datos[0],

            # Posición 1: categoría del producto.
            "categoria": datos[1],

            # Posición 2: convertimos el precio de texto a número decimal.
            "precio": float(datos[2]),

            # Posición 3: convertimos el stock de texto a número entero.
            "stock": int(datos[3])
        }

    # Devolvemos una tupla con los dos resultados.
    return (categorias_set, catalogo_dict)


# ------------------------------------------------------------------------------
# B.1. OBTENER CATEGORÍAS VENDIDAS
# ------------------------------------------------------------------------------

def get_categorias_vendidas(ventas_list, catalogo_dict):

    # Creamos un conjunto porque no queremos categorías repetidas.
    categorias_set: set[str] = set()

    # Recorremos todas las ventas.
    for venta in ventas_list:

        # venta[0] contiene el ID del producto.
        # Comprobamos que ese ID exista en el catálogo.
        if venta[0] in catalogo_dict:

            # Accedemos al stock del producto.
            # Solo nos interesa si actualmente tiene stock disponible.
            if catalogo_dict[venta[0]]["stock"] > 0:

                # Accedemos a la categoría del producto y la añadimos al conjunto.
                categorias_set.add(catalogo_dict[venta[0]]["categoria"])

    # Devolvemos el conjunto de categorías.
    return categorias_set


# ------------------------------------------------------------------------------
# B.2. PROCESAR VENTAS Y ACTUALIZAR STOCK
# ------------------------------------------------------------------------------

def procesar_ventas_y_actualizar_stock(ventas_list, catalogo_dict):

    # Variable que acumulará todo el dinero recaudado.
    total_recaudado: float = 0.0

    # Lista que guardará los IDs de los productos que se queden sin stock.
    lista_ids_agotados: list[str] = []

    # Recorremos una venta cada vez.
    for venta in ventas_list:

        # venta[0] es el ID del producto.
        # Comprobamos que el producto exista en el catálogo.
        if venta[0] in catalogo_dict:

            # Guardamos el ID para no tener que repetir venta[0].
            id_producto: str = venta[0]

            # venta[1] indica cuántas unidades se quieren vender.
            unidades_vendidas: int = venta[1]

            # venta[2] indica el descuento en porcentaje.
            descuento: int = venta[2]

            # Consultamos el stock actual del producto.
            stock_actual: int = catalogo_dict[id_producto]["stock"]

            # Comprobamos que hay stock suficiente y que no está agotado.
            if stock_actual >= unidades_vendidas and stock_actual > 0:

                # Restamos las unidades vendidas al stock actual.
                stock_restante: int = stock_actual - unidades_vendidas

                # Actualizamos el stock directamente en el catálogo original.
                catalogo_dict[id_producto]["stock"] = stock_restante

                # Consultamos el precio del producto.
                precio: float = catalogo_dict[id_producto]["precio"]

                # Calculamos el importe de esta venta aplicando el descuento.
                importe_venta: float = precio * unidades_vendidas * (1 - descuento / 100)

                # Sumamos el importe de esta venta al total recaudado.
                total_recaudado = total_recaudado + importe_venta

                # Comprobamos si el producto se ha quedado sin unidades.
                if stock_restante == 0:

                    # Añadimos su ID a la lista de productos agotados.
                    lista_ids_agotados.append(id_producto)

            else:

                # Si no hay unidades suficientes, no modificamos el stock ni cobramos.
                print("Venta no procesada. Stock insuficiente:", id_producto)

        else:

            # Si el ID no existe, no podemos procesar la venta.
            print("Venta no procesada. Producto no encontrado:", venta[0])

    # Devolvemos una tupla con el dinero recaudado y los IDs agotados.
    return (total_recaudado, lista_ids_agotados)


# ------------------------------------------------------------------------------
# B.3. GENERAR RESUMEN POR CATEGORÍA
# ------------------------------------------------------------------------------

def generar_resumen_por_categoria(catalogo_dict):

    # Creamos un diccionario vacío para guardar el valor del stock por categoría.
    resumen_dict: dict = {}

    # .items() permite recorrer las claves y los valores del catálogo.
    # id_producto será el ID y datos será el diccionario interior del producto.
    for id_producto, datos in catalogo_dict.items():

        # Obtenemos la categoría del producto.
        categoria: str = datos["categoria"]

        # Obtenemos su precio.
        precio: float = datos["precio"]

        # Obtenemos su stock actual.
        stock: int = datos["stock"]

        # Calculamos cuánto vale el stock de este producto.
        valor_stock: float = precio * stock

        # Comprobamos si la categoría ya existe en el resumen.
        if categoria in resumen_dict:

            # Si existe, sumamos el valor del nuevo producto al valor acumulado.
            resumen_dict[categoria] = resumen_dict[categoria] + valor_stock

        else:

            # Si no existe, creamos la categoría con el valor de este producto.
            resumen_dict[categoria] = valor_stock

    # Devolvemos el diccionario agrupado por categorías.
    return resumen_dict


# ==============================================================================
# 3. PROGRAMA PRINCIPAL
# ==============================================================================

# 1. Preparamos las estructuras iniciales.
# La función devuelve una tupla, por eso recogemos sus dos elementos.
categorias_set, catalogo_dict = preparar_estructuras(
    categorias_lista, ids_lista, datos_lista
)

print("CATÁLOGO INICIAL")
print(catalogo_dict)


# 2. Obtenemos las categorías que tienen ventas efectivas.
# Esta función consulta el catálogo antes de procesar las ventas.
ventas_total = get_categorias_vendidas(ventas, catalogo_dict)

print("\nCATEGORÍAS CON VENTAS EFECTIVAS")
print(ventas_total)


# 3. Procesamos las ventas y actualizamos el inventario.
# Recogemos los dos elementos que devuelve la función.
total, agotados = procesar_ventas_y_actualizar_stock(ventas, catalogo_dict)

print("\nTOTAL RECAUDADO")
print(total)

print("\nPRODUCTOS AGOTADOS")
print(agotados)

print("\nCATÁLOGO DESPUÉS DE LAS VENTAS")
print(catalogo_dict)


# 4. Generamos el resumen del valor del inventario por categoría.
# Se utiliza el catálogo actualizado después de procesar las ventas.
resumen = generar_resumen_por_categoria(catalogo_dict)

print("\nVALOR DEL INVENTARIO POR CATEGORÍA")
print(resumen)
