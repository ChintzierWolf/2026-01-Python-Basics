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
# Imprime el contador global cuando esta dentro de la función, al igual que fuera de la función
