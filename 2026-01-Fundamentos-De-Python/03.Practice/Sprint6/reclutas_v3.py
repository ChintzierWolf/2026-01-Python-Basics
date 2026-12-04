# GESTOR DE TAREAS v3.0 — Entregable Sprint 6
# Construye el sistema completo TÚ. Sigue los TODOs por secciones.

import os
import random

# ========================================
# FUNCIONES DE VALIDACIÓN (Input Robusto)
# ========================================

# TODO 1: Define obtener_numero(mensaje, minimo=None, maximo=None):
# while True → try int(input(mensaje)) → except ValueError imprime error
# y continue → else valida el rango (si minimo/maximo no son None) y,
# si todo está bien, return numero.

# NOTA (construcción): Se agregan valores por defecto (=None) en minimo y maximo para que puedan omitirse al llamar la función.
def obtener_numero(mensaje, minimo=None, maximo=None):
    while True:
        try:
            # NOTA (construcción): Es necesario guardar int(input(mensaje)) en la variable 'numero'; sin asignarlo, usar 'numero' abajo lanza NameError.
            numero = int(input(mensaje))
        except ValueError:
            print("[ERROR] Ingrese solo numeros enteros. Intente nuevamente.")
            continue
        else:
            if minimo is not None and numero < minimo:
                print(f"[ERROR] El número debe ser mayor o igual a {minimo}")
                continue
            if maximo is not None and numero > maximo:
                print(f"[ERROR] El número debe ser menor o igual a {maximo}")
                continue
            return numero

# TODO 2: Define obtener_texto(mensaje, min_length=1): pide input con
# .strip() y repite hasta que tenga al menos min_length caracteres.

def obtener_texto(mensaje, min_length=1):
    while True:
        texto = input(mensaje).strip()
        if len(texto) < min_length:
            print(f"[ERROR] El texto debe tener al menos {min_length} caracteres.")
        else:
            return texto

# TODO 3: Define limpiar_pantalla():
# os.system('clear' if os.name == 'posix' else 'cls')

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

# ========================================
# FUNCIONES DE LÓGICA DE NEGOCIO
# ========================================

# TODO 4: Define crear_tarea(descripcion) que devuelva un diccionario con:
#   "id" → random.randint(1000, 9999)
#   "descripcion" → el parámetro
#   "completada" → False

def crear_tarea(descripcion):
    return {
        "id": random.randint(1000, 9999),
        "descripcion": descripcion,
        "completada": False
    }

# TODO 5: Define agregar_tarea(lista_tareas): pide la descripción con
# obtener_texto(min_length=3), crea la tarea con crear_tarea(), agrégala
# con .append() y confirma imprimiendo el ID.

def agregar_tarea(lista_tareas):
    descripcion = obtener_texto("Ingrese la descripcion de la tarea: ", min_length=3)
    tarea = crear_tarea(descripcion)
    lista_tareas.append(tarea)
    print(f"[OK] Tarea agregada con ID {tarea['id']}")

# TODO 6: Define ver_tareas(lista_tareas): si está vacía avisa
# "No hay tareas registradas"; si no, recórrela con enumerate(..., 1)
# mostrando ✅ si está completada o ⬜ si no, la descripción y el ID.

def ver_tareas(lista_tareas):
    if not lista_tareas:
        print("[INFO] No hay tareas registradas.")
    else:
        for i, tarea in enumerate(lista_tareas, 1):
            estado = "✅" if tarea["completada"] else "⬜"
            print(f"{i}. {estado} {tarea['descripcion']} (ID: {tarea['id']})")

# TODO 7: Define marcar_completada(lista_tareas): si no hay tareas avisa y
# return. Si hay, muéstralas, pide el número con obtener_numero(minimo=1,
# maximo=len(lista_tareas)) y cambia "completada" a True en esa tarea.

def marcar_completada(lista_tareas):
    if not lista_tareas:
        print("[INFO] No hay tareas registradas.")
    else:
        ver_tareas(lista_tareas)
        numero = obtener_numero("Ingrese el número de la tarea a marcar como completada: ", minimo=1, maximo=len(lista_tareas))
        lista_tareas[numero - 1]["completada"] = True
        print(f"[OK] Tarea {numero} marcada como completada.")

# TODO 8: Define eliminar_tarea(lista_tareas): igual que la anterior pero
# eliminando con .pop(indice - 1) y confirmando qué se eliminó.

def eliminar_tarea(lista_tareas):
    if not lista_tareas:
        print("[INFO] No hay tareas registradas.")
    else:
        ver_tareas(lista_tareas)
        numero = obtener_numero("Ingrese el número de la tarea a eliminar: ", minimo=1, maximo=len(lista_tareas))
        tarea = lista_tareas.pop(numero - 1)
        print(f"[OK] Tarea {numero} eliminada: {tarea['descripcion']}")

# TODO 9: Define mostrar_estadisticas(lista_tareas): imprime total,
# completadas y pendientes. BONUS: porcentaje de progreso con :.1f

def mostrar_estadisticas(lista_tareas):
    total = len(lista_tareas)
    completadas = sum(1 for tarea in lista_tareas if tarea["completada"])
    pendientes = total - completadas
    porcentaje = (completadas / total * 100) if total > 0 else 0
    print(f"Total de tareas: {total}")
    print(f"Completadas: {completadas} ({porcentaje:.1f}%)")
    print(f"Pendientes: {pendientes}")

# ========================================
# FUNCIÓN DE MENÚ (UI)
# ========================================

# TODO 10: Define mostrar_menu() que imprima las 6 opciones:
# 1. Agregar tarea / 2. Ver todas / 3. Marcar completada /
# 4. Eliminar / 5. Estadísticas / 6. Salir

def mostrar_menu():
    print("\n" + "=" * 30)
    print("GESTIÓN DE TAREAS — MENÚ PRINCIPAL")
    print("=" * 30)
    print("1. Agregar tarea")
    print("2. Ver todas las tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Mostrar estadísticas")
    print("6. Salir")
    print("=" * 30)

# TODO 11: Define ejecutar_opcion(opcion, tareas): con if/elif llama a la
# función correspondiente. Si opcion == 6 devuelve False (señal de salir);
# en cualquier otro caso devuelve True para seguir en el menú.

def ejecutar_opcion(opcion, tareas):
    if opcion == 1:
        agregar_tarea(tareas)
    elif opcion == 2:
        ver_tareas(tareas)
    elif opcion == 3:
        marcar_completada(tareas)
    elif opcion == 4:
        eliminar_tarea(tareas)
    elif opcion == 5:
        mostrar_estadisticas(tareas)
    elif opcion == 6:
        return False
    return True

# ========================================
# FUNCIÓN PRINCIPAL (Main)
# ========================================

# TODO 12: Define main():
#   - Crea la lista tareas y agrega 2 tareas de ejemplo con crear_tarea().
#   - Bucle while True dentro de un try:
#       muestra el menú, pide la opción con obtener_numero(minimo=1, maximo=6),
#       llama ejecutar_opcion() y si devuelve False imprime la despedida y break.
#   - except KeyboardInterrupt: avisa que se interrumpió y break.

def main():
    tareas = [
        crear_tarea("Comprar leche"),
        crear_tarea("Sacar la basura")
    ]
    # NOTA (interpretación): Al colocar while True dentro de try, el bloque except queda fuera del bucle.
    try:
        while True:
            mostrar_menu()
            opcion = obtener_numero("Ingrese una opcion: ", minimo=1, maximo=6)
            if not ejecutar_opcion(opcion, tareas):
                # NOTA (construcción): Imprimir la despedida antes del break cuando el usuario elige salir (opción 6).
                print("¡Hasta luego!")
                break
    except KeyboardInterrupt:
        # NOTA (interpretación): Como este except está fuera del while True, la excepción ya sacó el flujo del ciclo y no debe usarse 'break' (daría SyntaxError).
        print("\n[INFO] Programa interrumpido por el usuario.")

# TODO 13: Punto de entrada — ejecuta main() solo si el archivo corre directo:
# if __name__ == "__main__":
#     main()

if __name__ == "__main__":
    main()