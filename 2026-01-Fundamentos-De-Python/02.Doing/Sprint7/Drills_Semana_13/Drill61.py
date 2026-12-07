# DRILL 1: LA TRAMPA DEL SCOPE
# PRIMERO PREDICE EN PAPEL — DESPUÉS EJECUTA

contador = 5

def actualizar():
  contador = 100
  print(contador)

actualizar()
print(contador)

# Pregunta 1: ¿Qué número imprime el print de DENTRO de la función?
# Imprime 100

# Pregunta 2: ¿Qué número imprime el print de FUERA de la función?
# Imprime 5

# Pregunta 3: ¿Cuál es la regla mental para saberlo sin ejecutar?
# Dentro de la función imprime el número que se asigna en la variable local, fuera de la función imprime el valor global
