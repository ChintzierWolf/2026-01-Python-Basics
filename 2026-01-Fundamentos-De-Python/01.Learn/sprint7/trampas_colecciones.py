lotes = ["L-010",
         "L-011",
         "L-012",
         "L-013",
         "L-014",
         "L-015",
         "L-016"]

auditados = lotes[1:5:2]
print(f"Los lotes auditados son: {auditados}") #L-011, L-013, L-015
print(f"Cuantos lotes se auditaron? {len(auditados)}") #3

penultimo = lotes[-2]
print(f"El lote penultimo es: {penultimo}") #L-015

penultimo_reverso = lotes[1]
print(f"El lote penultimo enreverso es: {penultimo_reverso}") #L-011

lotes_completos = lotes[::]
print(f"Lotes completos: {lotes_completos}")
print(f"Cuantos lotes completos se auditaron? {len(lotes_completos)}") #7

lotes_negativos = lotes[::-1]
print(f"Lotes completos: {lotes_negativos}") #['L-016', 'L-015', 'L-014', 'L-013', 'L-012', 'L-011', 'L-010']
print(f"Cuantos lotes completos se auditaron? {len(lotes_negativos)}") #7

penultimo_reverso_negativo = lotes[-2]
print(f"El lote penultimo enreverso es: {penultimo_reverso_negativo}") #L-011

lotes_slice = lotes[2:-2]
print(f"Lotes completos: {lotes_slice}") #['L-012', 'L-013', 'L-014']
print(f"Cuantos lotes completos se auditaron? {len(lotes_slice)}") #3

sucursal = ("SUC-04", "Activo", [18500, 19200, 20100])
# sucursal[0]