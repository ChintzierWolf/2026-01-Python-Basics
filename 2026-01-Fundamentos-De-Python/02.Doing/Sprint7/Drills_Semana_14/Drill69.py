# DRILL 4: DELETE — MATEO ELIMINA UNA BANDA QUE NO SE PRESENTÓ

# TODO 1: Reutiliza la lista 'acreditaciones' con tres diccionarios.

acreditaciones = [
    {"nombre": "Luis", "zona": "A"},
    {"nombre": "Rosa", "zona": "B"},
    {"nombre": "Ana", "zona": "C"}
]

# TODO 2: Define una función llamada 'eliminar_acreditacion' que reciba
# un parámetro 'nombre_buscado'.
# Dentro:
#   - Recorre la lista con un for.
#   - Si encuentras una coincidencia, usa acreditaciones.remove(persona)
#     para borrar ese diccionario, imprime un mensaje y devuelve True.
#   - Si no encuentras nada, imprime un mensaje y devuelve False.

def eliminar_acreditacion(nombre_buscado):
    for persona in acreditaciones:
        if persona["nombre"] == nombre_buscado:
            acreditaciones.remove(persona)
            print("Se eliminó la acreditación")
            return True
    print("No se encontró la acreditación")
    return False

# TODO 3: Imprime la lista ANTES de borrar para ver el estado inicial.
# Llama a la función con un nombre que SÍ existe.
# Imprime la lista DESPUÉS para confirmar que el diccionario desapareció.

print(acreditaciones)
eliminar_acreditacion("Luis")
print(acreditaciones)

# TODO 4: Intenta llamar la función con un nombre que ya no existe
# (porque acabas de borrarlo). Verifica que devuelve False sin romperse.

eliminar_acreditacion("Luis")
print(acreditaciones)
