# DRILL 5: EL MOTOR CENTRAL — SOFÍA CONECTA TODO

# TODO 1: Pega las cuatro funciones de los drills anteriores
# (agregar, listar, actualizar_zona, eliminar_acreditacion) y la lista
# global 'acreditaciones' al inicio del archivo.

acreditaciones = []

def agregar_acreditacion():
    nombre = input("Ingrese el nombre del periodista: ").strip().title()
    medio = input("Ingrese el medio del periodista: ").strip()
    zona = input("Ingrese la zona del periodista: ").strip()
    acreditaciones.append({"nombre": nombre, "medio": medio, "zona": zona})
    print(f"Acreditación agregada para {nombre}")
    return nombre

def listar_acreditaciones():
    if len(acreditaciones) == 0:
        print("No hay acreditaciones registradas.")
        return
    print("=== ACREDITACIONES REGISTRADAS ===")
    for i, acreditacion in enumerate(acreditaciones):
        print(f"{i + 1}. {acreditacion['nombre']} | {acreditacion['medio']} | Zona: {acreditacion['zona']}")
    print(f"Total: {len(acreditaciones)} acreditaciones.")

def actualizar_zona(nombre_buscado, nueva_zona):
    for persona in acreditaciones:
        if persona["nombre"] == nombre_buscado:
            persona["zona"] = nueva_zona
            print("Se actualizó la zona")
            return True
    print("No se encontro")
    return False

def eliminar_acreditacion(nombre_buscado):
    for persona in acreditaciones:
        if persona["nombre"] == nombre_buscado:
            acreditaciones.remove(persona)
            print("Se eliminó la acreditación")
            return True
    print("No se encontró la acreditación")
    return False

# TODO 2: Define una función llamada 'mostrar_menu' que imprima
# las cinco opciones del sistema:
# 1. Registrar acreditación
# 2. Listar acreditaciones
# 3. Actualizar zona
# 4. Eliminar acreditación
# 5. Salir

def mostrar_menu():
    print("\n=== MENU PRINCIPAL SONIDOLIBRE ===")
    print("1. Registrar acreditación")
    print("2. Listar acreditaciones")
    print("3. Actualizar zona")
    print("4. Eliminar acreditación")
    print("5. Salir")
    return input("Elija una opción: ")

# TODO 3: Crea un bucle while True que:
#   - Llame a mostrar_menu().
#   - Use try/except ValueError para pedir la opción con int(input()).
#   - Si hay ValueError, imprime un mensaje y usa continue para
#     volver al inicio del bucle sin caerse.

while True:
    try:
        opcion = int(mostrar_menu())
    except ValueError:
        print("Error: Debes ingresar un número válido (1-5).")
        continue

# TODO 4: Dentro del bucle, usa if/elif para despachar cada opción
# a la función correspondiente:
#   - 1 → agregar_acreditacion()
#   - 2 → listar_acreditaciones()
#   - 3 → pedir nombre y nueva zona, llamar actualizar_zona(...)
#   - 4 → pedir nombre, llamar eliminar_acreditacion(...)
#   - 5 → imprime un mensaje de despedida y usa break para salir.
#   - Cualquier otra → mensaje de "opción no válida".

    if opcion == 1:
        agregar_acreditacion()
    elif opcion == 2:
        listar_acreditaciones()
    elif opcion == 3:
        nombre = input("Ingrese el nombre del periodista: ").title().strip()
        nueva_zona = input("Ingrese la nueva zona: ").title().strip()
        actualizar_zona(nombre, nueva_zona)
    elif opcion == 4:
        nombre = input("Ingrese el nombre del periodista: ").title().strip()
        eliminar_acreditacion(nombre)
    elif opcion == 5:
        print("Hasta luego.")
        break
    else:
        print("Opción no válida.")

# TODO 5: Después del bucle (sin indentación), imprime:
# "Sistema cerrado. SonidoLibre 2026 — gracias por todo."

print("Sistema cerrado. SonidoLibre 2026 — gracias por todo.")