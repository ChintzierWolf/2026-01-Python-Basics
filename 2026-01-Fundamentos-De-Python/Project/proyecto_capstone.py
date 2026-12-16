"""
Sistema de Gestión de Inventario - Proyecto Capstone
Curso Python PCEP - Sprint 7

Este es TU proyecto final: constrúyelo completo siguiendo los TODOs.
Cada producto es un diccionario {"id", "nombre", "precio", "cantidad"}
y el inventario es una lista de esos diccionarios.
"""

# ========== ESTADO GLOBAL ==========

# TODO 1: Crea la lista global 'inventario' (vacía) y el contador
# 'siguiente_id' iniciando en 1.

inventario = []
siguiente_id = 1 

# ========== FUNCIONES DE VALIDACIÓN ==========

# TODO 2: Define obtener_numero_positivo(mensaje, tipo=float):
# while True → try tipo(input(mensaje)) → except ValueError imprime error.
# Si el valor es <= 0, avisa que debe ser positivo y vuelve a pedir.
# Si es válido, return valor.

def obtener_numero_positivo(mensaje, tipo=float):
    while True:
        try:
            valor = tipo(input(mensaje))
        except ValueError:
            print("[ERROR] Debes ingresar un número válido.")
            continue
        if valor <= 0:
            print("[ERROR] El valor debe ser mayor a cero.")
        else:
            return valor


# TODO 3: Define obtener_texto(mensaje, longitud_minima=1): pide input con
# .strip() y repite hasta que cumpla la longitud mínima.

def obtener_texto(mensaje, longitud_minima=1):
    while True:
        texto = input(mensaje).strip()
        if len(texto) < longitud_minima:
            print(f"[ERROR] Debe tener al menos {longitud_minima} caracteres.")
        else:
            return texto

# TODO 4: Define confirmar_accion(mensaje): pregunta "(S/N)", normaliza con
# .strip().upper() y devuelve True si "S", False si "N"; cualquier otra
# cosa vuelve a preguntar.

def confirmar_accion(mensaje):
    while True:
        respuesta = input(f"{mensaje} (S/N): ").strip().upper()
        if respuesta == "S":
            return True
        elif respuesta == "N":
            return False
        else:
            print("[ERROR] Responde únicamente con 'S' o 'N'.")

# ========== FUNCIONES CRUD ==========

# TODO 5 (Create): Define crear_producto():
#   - Necesita 'global siguiente_id' para poder incrementarlo.
#   - Pide nombre (mínimo 3 caracteres), precio (float) y cantidad (int)
#     usando tus funciones de validación.
#   - Arma el diccionario del producto, agrégalo con .append() al
#     inventario, incrementa siguiente_id y confirma con un mensaje.

def crear_producto():
    global siguiente_id
    nombre = obtener_texto("Nombre del producto: ", longitud_minima=3)
    precio = obtener_numero_positivo("Precio: ", tipo=float)
    cantidad = obtener_numero_positivo("Cantidad: ", tipo=int)
    producto = {
        "id": siguiente_id,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto)
    siguiente_id += 1
    print(f"[OK] Producto '{nombre}' creado con ID {producto['id']}.")

# TODO 6 (Read): Define ver_productos():
#   - Si el inventario está vacío, avisa y return.
#   - Imprime una tabla con ID, nombre, precio, stock y valor
#     (precio * cantidad) por producto. Usa f-strings con alineación
#     (ej. {'ID':<5}) y :,.2f para dinero.
#   - Al final imprime el total de productos y el valor total del inventario.

def ver_productos():
    if not inventario:
        print("[INFO] El inventario está vacío.")
        return
    print(f"{'ID':<5}{'Nombre':<20}{'Precio':>12}{'Stock':>8}{'Valor':>14}")
    print("-" * 59)
    valor_total = 0
    for producto in inventario:
        valor = producto["precio"] * producto["cantidad"]
        valor_total += valor
        print(f"{producto['id']:<5}{producto['nombre']:<20}{producto['precio']:>12,.2f}{producto['cantidad']:>8}{valor:>14,.2f}")
    print("-" * 59)
    print(f"Total de productos: {len(inventario)}")
    print(f"Valor total del inventario: ${valor_total:,.2f}")

# TODO 7: Define buscar_producto_por_id(id_buscado): recorre el inventario
# y devuelve el diccionario cuyo "id" coincida, o None si no existe.

def buscar_producto_por_id(id_buscado):
    for producto in inventario:
        if producto["id"] == id_buscado:
            return producto
    return None

# TODO 8 (Update): Define actualizar_producto():
#   - Si no hay productos, avisa y return.
#   - Muestra los productos, pide el ID (con try/except ValueError) y
#     búscalo con buscar_producto_por_id(). Si es None, avisa y return.
#   - Ofrece un submenú: 1) Nombre  2) Precio  3) Cantidad  4) Todo
#     5) Cancelar — y actualiza el campo elegido usando tus validadores.

def actualizar_producto():
    if not inventario:
        print("[INFO] No hay productos en el inventario.")
        return
    ver_productos()
    try:
        id_buscado = int(input("Ingresa el ID del producto a actualizar: "))
    except ValueError:
        print("[ERROR] El ID debe ser un número entero.")
        return
    producto = buscar_producto_por_id(id_buscado)
    if producto is None:
        print("[ERROR] Producto no encontrado.")
        return
    print("¿Qué deseas actualizar?")
    print("1) Nombre  2) Precio  3) Cantidad  4) Todo  5) Cancelar")
    opcion = input("Elige una opción: ").strip()
    if opcion == "1":
        producto["nombre"] = obtener_texto("Nuevo nombre: ", longitud_minima=3)
        print("[OK] Nombre actualizado.")
    elif opcion == "2":
        producto["precio"] = obtener_numero_positivo("Nuevo precio: ", tipo=float)
        print("[OK] Precio actualizado.")
    elif opcion == "3":
        producto["cantidad"] = obtener_numero_positivo("Nueva cantidad: ", tipo=int)
        print("[OK] Cantidad actualizada.")
    elif opcion == "4":
        producto["nombre"] = obtener_texto("Nuevo nombre: ", longitud_minima=3)
        producto["precio"] = obtener_numero_positivo("Nuevo precio: ", tipo=float)
        producto["cantidad"] = obtener_numero_positivo("Nueva cantidad: ", tipo=int)
        print("[OK] Producto actualizado completamente.")
    elif opcion == "5":
        print("[INFO] Actualización cancelada.")
    else:
        print("[ERROR] Opción inválida.")

# TODO 9 (Delete): Define eliminar_producto():
#   - Igual que Update para buscar el producto por ID.
#   - Muestra los datos del producto y pide confirmación con
#     confirmar_accion(). Solo si confirma, elimínalo con .remove().

def eliminar_producto():
    if not inventario:
        print("[INFO] No hay productos en el inventario.")
        return
    ver_productos()
    try:
        id_buscado = int(input("Ingresa el ID del producto a eliminar: "))
    except ValueError:
        print("[ERROR] El ID debe ser un número entero.")
        return
    producto = buscar_producto_por_id(id_buscado)
    if producto is None:
        print("[ERROR] Producto no encontrado.")
        return
    print(f"Producto: ID {producto['id']} | {producto['nombre']} | ${producto['precio']:,.2f} | Stock: {producto['cantidad']}")
    if confirmar_accion("¿Deseas eliminar este producto?"):
        inventario.remove(producto)
        print("[OK] Producto eliminado.")
    else:
        print("[INFO] Eliminación cancelada.")

# TODO 10 (Extras): Define buscar_por_nombre() (búsqueda parcial,
# insensible a mayúsculas: usa 'termino in nombre.lower()') y
# productos_stock_bajo() (los que tengan cantidad < 5).

def buscar_por_nombre():
    if not inventario:
        print("[INFO] El inventario está vacío.")
        return
    termino = obtener_texto("Nombre a buscar: ").lower()
    encontrados = False
    for producto in inventario:
        if termino in producto["nombre"].lower():
            print(f"ID: {producto['id']} | {producto['nombre']} | ${producto['precio']:,.2f} | Stock: {producto['cantidad']}")
            encontrados = True
    if not encontrados:
        print("[INFO] No se encontraron productos con ese nombre.")

def productos_stock_bajo():
    if not inventario:
        print("[INFO] El inventario está vacío.")
        return
    encontrados = False
    for producto in inventario:
        if producto["cantidad"] < 5:
            print(f"ID: {producto['id']} | {producto['nombre']} | Stock: {producto['cantidad']}")
            encontrados = True
    if not encontrados:
        print("[INFO] No hay productos con stock bajo.")

# ========== MENÚ PRINCIPAL ==========

# TODO 11: Define mostrar_menu() con las 7 opciones:
# 1. Crear / 2. Ver todos / 3. Actualizar / 4. Eliminar /
# 5. Buscar por nombre / 6. Stock bajo / 7. Salir

def mostrar_menu():
    print("\n=== SISTEMA DE GESTIÓN DE INVENTARIO ===")
    print("1. Crear producto")
    print("2. Ver todos los productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Buscar por nombre")
    print("6. Productos con stock bajo")
    print("7. Salir")

# TODO 12: Define ejecutar_sistema(): bucle while True que muestra el menú,
# lee la opción como STRING (compara "1", "2"... para no necesitar
# try/except aquí) y llama la función correspondiente con if/elif.
# La opción "7" se despide y hace break; cualquier otra cosa avisa
# "Opción inválida".

def ejecutar_sistema():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-7): ").strip()
        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            ver_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_por_nombre()
        elif opcion == "6":
            productos_stock_bajo()
        elif opcion == "7":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida")

# ========== EJECUCIÓN ==========

# TODO 13: Arranca el sistema solo si el archivo se ejecuta directamente:
# if __name__ == "__main__":
#     ejecutar_sistema().

if __name__ == "__main__":
    ejecutar_sistema()

# ========== OBSERVACIONES Y GUÍA DE ESTUDIO ==========
#
# TODO 1 (Estado global):
#   - Logrado correctamente. Declaraste la lista vacía 'inventario' y el contador
#     'siguiente_id = 1' en el ámbito global sin problemas.
#
# TODO 2 (obtener_numero_positivo):
#   - Logrado correctamente. Buen uso de while True, conversión dinámica con tipo(),
#     manejo de ValueError con continue y validación de números mayores a cero.
#
# TODO 3 (obtener_texto):
#   - Error detectado: Usaste input(print(...)). Como print() devuelve None, Python
#     imprimía el mensaje y luego mostraba 'None' como prompt de input(). Además,
#     faltaba el ciclo while True para repetir cuando el texto no alcanzaba
#     'longitud_minima'.
#   - Qué reforzar: Pasar el texto directamente a input(mensaje) sin envolverlo en
#     print(), y siempre validar len(texto) < longitud_minima dentro de un ciclo.
#
# TODO 4 (confirmar_accion):
#   - Error detectado: Mismo problema de input(print(...)), devolvía un string
#     en vez de un booleano (True/False) y no repetía la pregunta ante respuestas
#     distintas de 'S' o 'N'.
#   - Qué reforzar: Diseñar funciones de confirmación que retornen valores
#     booleanos claros (True / False) mediante if/elif/else dentro de while True.
#
# TODO 5 (crear_producto):
#   - Error detectado: Escribiste 'global_id' (sin espacio y nombre incorrecto)
#     en lugar de 'global siguiente_id', y la función quedó sin cuerpo.
#   - Qué reforzar: Sintaxis de la palabra clave 'global <variable>' para poder
#     modificar contadores globales dentro de una función, e integración de las
#     funciones de validación para construir diccionarios y usar .append().
#
# TODO 6 (ver_productos):
#   - Error detectado: Quedó un SyntaxError ('if len(ver_productos)' sin ':' ni
#     bloque) y pasaste el nombre de la función a len() en lugar de la lista
#     'inventario'.
#   - Qué reforzar: Distinguir el nombre de una función del nombre de la estructura
#     de datos ('inventario'), validar listas vacías con 'if not inventario:' y
#     practicar f-strings tabulados (:<, :>, :,.2f).
#
# TODO 7 al TODO 13 (CRUD restante, menú y ejecución):
#   - Pendientes al momento de la revisión.
#   - Qué reforzar para dominarlos en futuros proyectos:
#     * TODO 7: Recorrer listas de diccionarios y devolver None cuando no hay match.
#     * TODO 8 y 9: Manejar entradas numéricas con try/except ValueError al pedir IDs,
#       actualizar diccionarios en sitio y eliminar elementos con .remove() previa
#       confirmación booleana.
#     * TODO 10: Búsquedas parciales insensibles a mayúsculas (.lower() + 'in') y
#       filtros con banderas booleanas para avisar si no hubo coincidencias.
#     * TODO 11, 12 y 13: Separar la impresión del menú (UI), el bucle principal
#       con opciones en string y el punto de entrada 'if __name__ == "__main__":'.