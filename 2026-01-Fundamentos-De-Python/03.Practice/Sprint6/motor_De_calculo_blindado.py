# MOTOR DE CÁLCULO BLINDADO — SonidoLibre
# Calcula indicadores financieros sin romperse ante inputs inválidos.

# TODO 0 (arranque): import os al inicio. Muestra os.getcwd() y reporta
# con os.path.exists() si "bitacora_calculos.txt" ya existe antes del menú.

import os

print("directorio actual:", os.getcwd())

if os.path.exists("bitacora_calculos.txt"):
    print("La bitácora ya existe.")
else:
    print("La bitácora no existe.")

# TODO 1: Define calcular_razon_endeudamiento(pasivos, patrimonio)
# Retorna pasivos / patrimonio.
# Si patrimonio == 0, retorna None e imprime "[ERROR] Patrimonio no puede ser cero."

def calcular_razon_endeudamiento(pasivos, patrimonio):
    if patrimonio == 0:
        print("[ERROR] Patrimonio no puede ser cero.")
        return None
    else:
        return pasivos / patrimonio

# TODO 2: Define calcular_margen_nomina(utilidad, costo_nomina)
# Retorna utilidad / costo_nomina.
# Si costo_nomina == 0, retorna None e imprime "[ERROR] Costo de nómina no puede ser cero."

def calcular_margen_nomina(utilidad, costo_nomina):
    if costo_nomina == 0:
        print("[ERROR] Costo de nómina no puede ser cero.")
        return None 
    else:
        return utilidad / costo_nomina

# TODO 3: Define pedir_numero(mensaje) usando el loop de acero:
# while True -> try float(input(mensaje)) -> break si ok
# except ValueError -> imprime "[ERROR] Ingresa un número válido."

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("[ERROR] Ingresa un número válido.")

# TODO 4: Construye el menú while True con estas opciones:
# 1) Calcular razón de endeudamiento
# 2) Calcular margen sobre nómina
# 3) Salir
# Usa pedir_numero() para leer los inputs.
# Muestra el resultado con 4 decimales si no es None.

def menu():
    while True:
        print("\nMenú de cálculos financieros")
        print("1) Calcular razón de endeudamiento")
        print("2) Calcular margen sobre nómina")
        print("3) Salir")
        opcion = pedir_numero("Selecciona una opción: ")
        if opcion == 1:
            pasivos = pedir_numero("Ingresa los pasivos: ")
            patrimonio = pedir_numero("Ingresa el patrimonio: ")
            resultado = calcular_razon_endeudamiento(pasivos, patrimonio)
            if resultado is not None:
                print("Razón de endeudamiento: {:.4f}".format(resultado))
        elif opcion == 2:
            utilidad = pedir_numero("Ingresa la utilidad: ")
            costo_nomina = pedir_numero("Ingresa el costo de nómina: ")
            resultado = calcular_margen_nomina(utilidad, costo_nomina)
            if resultado is not None:
                print("Margen sobre nómina: {:.4f}".format(resultado))
        elif opcion == 3:
            print("¡Hasta luego!")
            break
        else:
            print("[ERROR] Opción inválida.")

# Salida esperada para razón de endeudamiento (pasivos=50000, patrimonio=200000):
# Razón de endeudamiento: 0.2500
# Salida esperada para margen sobre nómina (utilidad=30000, nómina=120000):
# Margen sobre nómina: 0.2500
