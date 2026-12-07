# DRILL 3: LA TRAMPA DE LAS TUPLAS
# PRIMERO PREDICE EN PAPEL — DESPUÉS EJECUTA

config_audio = (440, 8, 2000)
print(f"Frecuencia inicial: {config_audio[0]}")

config_audio[0] = 880
print("Frecuencia actualizada")

# Pregunta 1: ¿Qué se imprime ANTES del error?
# Imprime Frecuencia inicial: 440

# Pregunta 2: ¿Cuál es el NOMBRE EXACTO del error que se lanza?
# TypeError: 'tuple' object does not support item assignment

# Pregunta 3: ¿Qué cambio mínimo permite que el código funcione?
# Cambiar config_audio de tupla () a lista [] porque las tuplas no se pueden modificar
#config_audio = [440, 8, 2000]
