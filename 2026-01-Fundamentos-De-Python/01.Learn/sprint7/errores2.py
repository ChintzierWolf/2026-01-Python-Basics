# Programa con 3 errores sutiles
# Encuéntralos leyendo el código

def calcular_promedio(numeros):
  """Calcula el promedio de una lista"""
  # FALLA 3: Faltaba validar si la lista está vacía; sin esto, len(numeros) == 0 lanza ZeroDivisionError.
  if len(numeros) == 0:
    return 0
    total = 0
  for num in numeros:
      total += num
  promedio = total / len(numeros)
  # ¿Falta algo?
  return promedio

def validar_edad(edad):
  """Valida que la edad sea válida"""
  # FALLA 2: Esta función estaba definida pero nunca se llamaba en el programa principal (y requiere recibir un int, no un str).
  if edad >= 0 and edad <= 120:
      return True
  else:
      return False

# Programa principal
edades = []

print("Ingresa 3 edades:")
for i in range(3):
  # FALLA 1 y 2: input() devuelve str (causaba TypeError en total += num al no convertir a int) y no se validaba con validar_edad().
  while True:
    edad_str = input(f"Edad {i+1}: ")
    # ¿Qué pasa aquí?
    try:
      if validar_edad(int(edad_str)):
        edades.append(int(edad_str))
        break
      else:
        print("Error: La edad debe estar entre 0 y 120.")
    except ValueError:
      print("Error: Ingresa un número entero válido.")

resultado = calcular_promedio(edades)
print(f"Promedio: {resultado}")