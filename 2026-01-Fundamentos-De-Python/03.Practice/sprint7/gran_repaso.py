# Ejercicio de Repaso Integral
# Integra TODOS los conceptos: variables, condicionales, bucles, listas,
# dicts, funciones y excepciones. Construye un Sistema de Perfiles.

# TODO 1: Define validar_edad(): con while True + try/except ValueError,
# pide la edad con int(input(...)). Si 0 < edad < 120, devuélvela con
# return; si no, imprime "Edad no válida (debe estar entre 1 y 119)".

def validar_edad():
    while True:
        try:
            edad = int(input("Introduce tu edad: "))
            if 0 < edad < 120:
                return edad
            else:
                print("Edad no válida (debe estar entre 1 y 119)")
        except ValueError:
            print("Edad no válida (debe ser un número)")

# TODO 2: Define crear_perfil():
#   - Pide el nombre con .strip() y repite hasta que tenga 3+ caracteres.
#   - Pide la edad con validar_edad().
#   - Con un for de range(3), pide 3 intereses y agrégalos a una lista.
#   - Arma y devuelve el diccionario:
#     {"nombre": ..., "edad": ..., "intereses": [...], "premium": False}

def crear_perfil():
    nombre = input("Introduce tu nombre: ").strip()
    while len(nombre) < 3:
        nombre = input("Introduce tu nombre (mínimo 3 caracteres): ").strip()
    edad = validar_edad()
    
    intereses = []
    
    for i in range(3):
        intereses.append(input("Introduce un interés: ").strip())
    return {"nombre": nombre, "edad": edad, "intereses": intereses, "premium": False}

# TODO 3: Define mostrar_perfil(perfil): imprime nombre, edad, los
# intereses unidos con ", ".join(...) y "Premium: Sí/No" usando un
# condicional en una línea.

def mostrar_perfil(perfil):
    print(f"Nombre: {perfil['nombre']}")
    print(f"Edad: {perfil['edad']}")
    print(f"Intereses: {', '.join(perfil['intereses'])}")
    print(f"Premium: {'Sí' if perfil['premium'] else 'No'}")

# TODO 4: Programa principal — crea la lista vacía 'perfiles' y un menú
# while True con las opciones:
#   1. Crear perfil  → llama crear_perfil(), agrégalo a la lista y muéstralo.
#   2. Ver perfiles  → si no hay, avisa; si hay, recórrelos con
#      enumerate(perfiles, 1) y muéstralos con mostrar_perfil().
#   3. Salir         → imprime "¡Hasta luego!" y break.
#   Cualquier otra cosa → "Opción inválida".

perfiles = []

while True:
    print("\n--- Menú ---")
    print("1. Crear perfil")
    print("2. Ver perfiles")
    print("3. Salir")
    opcion = input("Selecciona una opción: ")
    if opcion == "1":
        perfiles.append(crear_perfil())
        mostrar_perfil(perfiles[-1])
    elif opcion == "2":
        if not perfiles:
            print("No hay perfiles creados")
        else:
            for i, perfil in enumerate(perfiles, 1):
                mostrar_perfil(perfil)
    elif opcion == "3":
        print("¡Hasta luego!")
        break
    else:
        print("Opción inválida")

# TODO 5: Al salir del bucle, imprime cuántos perfiles se crearon en la sesión.

print(f"Se han creado {len(perfiles)} perfiles dentro de la sesión.")
