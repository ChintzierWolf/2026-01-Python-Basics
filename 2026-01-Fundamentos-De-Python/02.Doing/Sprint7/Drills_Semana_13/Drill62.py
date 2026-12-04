# DRILL 2: LA TRAMPA DEL ÍNDICE
# PRIMERO PREDICE EN PAPEL — DESPUÉS EJECUTA

bandas = ["Los Granados", "Cardumen", "La Sierra", "Espuma Fría"]

for i in range(len(bandas) + 1):
  print(bandas[i])

# Pregunta 1: ¿Cuántas líneas se imprimen ANTES del error?
# Imprime las 4 bandas

# Pregunta 2: ¿En qué valor exacto de i ocurre el IndexError?
# En i = 4

# Pregunta 3: ¿Cuál sería la corrección mínima para que el código funcione?
# Cambiar range(len(bandas) + 1) por range(len(bandas))
