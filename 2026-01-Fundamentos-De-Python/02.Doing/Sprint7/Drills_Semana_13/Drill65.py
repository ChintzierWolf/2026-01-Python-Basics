# DRILL 5: REPASO DE LA CAJA DE HERRAMIENTAS
# PRIMERO PREDICE EN PAPEL — DESPUÉS EJECUTA

import math
import random

# Pregunta 1: ¿Qué imprime?
# Imprime 5
print(math.ceil(4.1))

# Pregunta 2: ¿Qué imprime?
# Imprime 4
print(math.floor(4.9))

# Pregunta 3: ¿Qué imprime?
# Imprime 9
print(math.sqrt(81))

# Pregunta 4: ¿Qué imprime EXACTAMENTE? (¿Es función o atributo?)
# Imprime 3.141592653589793 (es un atributo)
print(math.pi)

# Pregunta 5 (trampa de PCEP):
#  random.randint(1, 5) ¿puede devolver 5?  ¿Por qué?
# Si, porque randint es inclusivo en ambos extremos
print(random.randint(1, 5))

# Pregunta 6:
# Imprime aleatoriamente uno de los elementos dentro la lista
escenarios = ["Principal", "Secundario", "Acústico"]
print(random.choice(escenarios))