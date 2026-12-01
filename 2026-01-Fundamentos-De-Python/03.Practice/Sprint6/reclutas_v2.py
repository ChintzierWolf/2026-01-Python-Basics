import os
import time

recluta = []

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def pedir_edad():
    while True:
        try:
            edad = int(input("Edad (numero entero): "))
            if edad > 16 or edad < 60:
                print("La edad debe de swer entre 17 y 59 años")
                continue
            return edad
        except ValueError:
            print("[ERROR] Ingresa solo números enteros")

def alta_recluta(recluta):
    limpiar()

    print("--- Altas de Reclutas ---")
    nombre = input("Nombre: ").strip().title()
    apellido = input("Apellido: ").strip().title()
    edad = pedir_edad()
    division = input("Divisiónn (Alfa/Beta/Gamma): ").strip().title()
    rango = input("Rango (Soldado/Cabo): ").strip().title()

    nuevo = {
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "division": division,
        "rango": rango
    }

    
    reclutas.append(nuevo)
    print(f'\n Recluta {nombre} {apellido} agregado exitosamente')
    time.sleep(2.5)

    def buscar_recluta(reclutas):
        limpiar()
        print("--- Busqueda de Reclutas ---")
        if not reclutas:
            print("[ERROR] No hay reclutas registrados. La base de datos esta vacia.")
            return

        buscar = input("Nombre de recluta: ").strip().title()
        encontrado = False

        for recluta in reclutas:
            if recluta["nombre"].lower() == buscar:
                print(f"\n Nombre: {recluta['nombre']} {recluta['apellido']}")
                print(f"Edad: {recluta['edad']}")
                print(f"Division: {recluta['division']}")
                print(f"Rango: {recluta['rango']}")

                encontrado = True
                break

        if not encontrado:
            print(f"\n [ERROR] Recluta {buscar} no encontrado.")
        
        time.sleep(3)

        input("\n Presiona Enter para continuar...")
        
def listar_reclutas():
    limpiar()
    print("--- Listado de Reclutas ---")
    if not reclutas:
        print("[ERROR] No hay reclutas registrados. La base de datos esta vacia.")
        return
    for i, recluta in enumerate(reclutas, start=1):
        print(f"\n {i}. Nombre: {recluta['nombre']} {recluta['apellido']} - {recluta['division']} - {recluta['rango']}")

    input("\n Presiona Enter para continuar...")

def mostrar_menu():
    limpiar()
    print("========= MENU PRINCIPAL =========")
    print("1. Dar de alta un recluta")
    print("2. Buscar un recluta")
    print("3. Listar todos los reclutas")
    print("4. Salir del sistema")

    while True:
        opcion = input("\nSeleccione una opcion (1-4): ")
        if opcion in ["1", "2", "3", "4"]:
            return opcion
        else:
            print("[ERROR] Opcion invalida. Intente nuevamente.")

def iniciar_programa():
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opcion (1-4): "))
        except ValueError:
            print("[ERROR] Opcion invalida. Intente nuevamente.")
            time.sleep(2.5)
            continue

        if opcion == 1:
            alta_recluta(reclutas)
        elif opcion == 2:
            buscar_recluta(reclutas)
        elif opcion == 3:
            listar_reclutas(reclutas)
        elif opcion == 0:
            limpiar()
            print("\nGRACIAS POR USAR EL SISTEMA")
            time.sleep(1.5)
            break
        else:
            print("[ERROR] Opcion invalida. Intente nuevamente.")
            time.sleep(2.5)
            continue

iniciar_programa()