# DRILL 1: ALTA (CREATE) — OMAR REGISTRA UN PERIODISTA

# TODO 1: Crea una lista global vacía llamada 'acreditaciones'.

acreditaciones = []

# TODO 2: Define una función llamada 'agregar_acreditacion' sin parámetros.
# Dentro de la función:
#   - Pide el nombre con input(), aplica .strip() y .title().
#   - Pide el medio con input(), aplica .strip().
#   - Pide la zona con input(), aplica .strip().
#   - Construye un diccionario con las claves "nombre", "medio", "zona".
#   - Agrega el diccionario a la lista 'acreditaciones' con .append().
#   - Imprime un mensaje de confirmación con el nombre.

def agregar_acreditacion():
    nombre = input("Ingrese el nombre del periodista: ").strip().title()
    medio = input("Ingrese el medio del periodista: ").strip()
    zona = input("Ingrese la zona del periodista: ").strip()
    acreditaciones.append({"nombre": nombre, "medio": medio, "zona": zona})
    print(f"Acreditación agregada para {nombre}")
    return nombre

# TODO 3: Llama a la función dos veces para registrar dos personas.
agregar_acreditacion()
agregar_acreditacion()

# TODO 4: Imprime la lista completa al final para verificar que ambos
# diccionarios quedaron guardados.

print(acreditaciones)     