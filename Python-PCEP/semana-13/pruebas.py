# While
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# For con range
for i in range(5):        # 0, 1, 2, 3, 4
    print("rango de 5")
    for k, i in enumerate(range(5), 1):
        print(k,".- ", i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print("rango de 1 a 5")
    for k, i in enumerate(range(1, 6), 1):
        print(k,".-", i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print("rango de 0 a 10, con paso de 2")
    for k, i in enumerate(range(0, 10, 2), 1):
        print(k,".-", i)

# Break y continue
for i in range(10):
    if i == 5:
        break             # Sale del bucle
    if i % 2 == 0:
        continue          # Salta a la siguiente iteración
    print(i)              # Solo imprime impares hasta el 5