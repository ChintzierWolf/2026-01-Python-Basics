lotes = ["L-010","L-011","L-012","L-013","L-014","L-015","L-016"]

auditados = lotes[1:5:2]
print(f"Auditados: {auditados}") # ["L-011","L-013"]
print(f"Total de lotes auditados: {len(auditados)}") # 2
print(f"Primer lote auditado: {auditados[0]}") # "L-011"
print(f"Ultimo lote auditado: {auditados[-1]}") # "L-013"

# reverse e indices negativos
historial = lotes[::-1]
reversed_lotes = lotes.reverse()

print(f"F1. lotes en reverso: {historial}")
print(f"F2. lotes en reverso: {reversed_lotes}")

print("Penúlitmo original: {lotes[-2]}") # "L-014"
print(f"Penúltimo de reverso: {historial[-2]}") # "L-011"

sucursal = ("SUC-04", "Activo", [18500, 19200, 20100])
#sucursal[0] = "SUC-05" # TypeError porque una tupla no es mutable

sucursal[2].append(21000)
print(f"Registro actualizado: {sucursal}")

config_a = (8)
print(type(config_a)) # int

config_b = (8,)
print(type(config_b)) # tuple

for i in range(len(lotes) +1):
    print(f"lotes[{i}]: {lotes[i]}")
    # IndexError: tuple index out of range
