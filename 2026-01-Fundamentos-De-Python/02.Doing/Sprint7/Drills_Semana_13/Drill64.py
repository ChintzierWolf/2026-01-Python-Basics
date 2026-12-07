# DRILL 4: EL FALSO BOOLEANO
# RESUELVE CADA UNO EN PAPEL ANTES DE EJECUTAR

# Expresión 1
print("Expresión 1")
print(True or False and False)
# Imprime True porque or tiene menor precedencia que and
# y False and False es False, entonces True or False es True

# Expresión 2
print("Expresión 2")
print(not True or False)
# Imprime False porque not True es False y False or False es False

# Expresión 3
print("Expresión 3")
print(True and False or True)
# Imprime True porque and tiene mayor precedencia que or
# y True and False es False, entonces False or True es True

# Expresión 4
print("Expresión 4")
print(not (True and False))
# Imprime True porque True and False es False y not False es True

# Expresión 5
print("Expresión 5")
edad = 17
dinero = 600
print(edad >= 18 or dinero >= 500 and edad >= 16)

# Pregunta 1: ¿Cuántas de las cinco acertaste sin ejecutar?
# 3 acerté

# Pregunta 2: ¿En cuál te confundiste? Identifica POR QUÉ.
# En la 2 y la 3, la lógica me falló

# Pregunta 3: Reescribe la Expresión 5 con paréntesis explícitos para que sea imposible equivocarse al leerla.
print("Expresión 5 con paréntesis explícitos")
print((edad >= 18) or ((dinero >= 500) and (edad >= 16)))
