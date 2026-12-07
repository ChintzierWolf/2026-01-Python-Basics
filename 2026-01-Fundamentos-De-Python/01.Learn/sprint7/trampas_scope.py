limite_credito = 50000

def evaluar_aumento(limite_credito):
    limite_credito = limite_credito + 10000
    return limite_credito * 0.05

comision = evaluar_aumento(80000)
print(f"La comisión es: ${comision}")
print(f"El límite de crédito es: ${limite_credito}")

proveedores = ["acme", "norte_sa", "logix"]

def registrar_proveedor(lista_destino):
    lista_destino.append("delta_mx")

registrar_proveedor(proveedores)
print(f"Proveedores registrados: {proveedores}")
# Los elementos mutables se modifican en todas las referencias
# lista resultante: ["acme", "norte_sa", "logix", "delta_mx"]

tickets_resueltos = 12

def cerrar_tickets():
    tickets_resueltos = 0
    tickets_resueltos += tickets_resueltos 
    print(f"Tickets resueltos: {tickets_resueltos}")
# Se crea una nueva variable local, no afecta la global

cerrar_tickets()
print(f"Tickets resueltos: {tickets_resueltos}")
# 0