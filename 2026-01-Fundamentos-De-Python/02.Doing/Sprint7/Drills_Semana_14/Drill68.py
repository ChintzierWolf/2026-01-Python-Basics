# DRILL 3: UPDATE — DANIELA REASIGNA UNA ZONA

# TODO 1: Reutiliza la lista 'acreditaciones' con tres diccionarios.

acreditaciones = [
    {
        "nombre": "Ana", "medio": "TV", 
        "zona": "A"
    }, 
    {
        "nombre": "Luis", 
        "medio": "Radio", 
        "zona": "B"
    }, 
    {
        "nombre": "Carla", 
        "medio": "Prensa", 
        "zona": "C"
    }]

# TODO 2: Define una función llamada 'actualizar_zona' que reciba dos parámetros:
# 'nombre_buscado' y 'nueva_zona'.
# Dentro:
#   - Recorre la lista con un for.
#   - En cada vuelta, compara persona["nombre"] con nombre_buscado.
#   - Si coincide, modifica persona["zona"] = nueva_zona, imprime un mensaje
#     de éxito y devuelve True con return.
#   - Si terminas el bucle sin encontrar, imprime un mensaje y devuelve False.

def actualizar_zona(nombre_buscado, nueva_zona):
    for persona in acreditaciones:
        if persona["nombre"] == nombre_buscado:
            persona["zona"] = nueva_zona
            print("Se actualizó la zona")
            return True
    print("No se encontro")
    return False

# TODO 3: Llama a la función con un nombre que SÍ existe en la lista.
# Verifica que la zona cambió listando la lista después.

actualizar_zona("Luis", "D")
print(acreditaciones)

# TODO 4: Llama a la función con un nombre que NO existe.
# Verifica que el mensaje de "no encontrado" aparece y la lista no se modifica.

actualizar_zona("Rosa", "E")
print(acreditaciones)