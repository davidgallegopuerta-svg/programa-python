# ==========================================
# Nombre del estudiante: Ederson Gallego Puerta
# Grupo: 213022A_2201
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# ==========================================


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

matriz_inventario = [
    ["ART01", "Cuadernos Universitarios", 5, 12],
    ["ART02", "Bolígrafos Negros", 25, 15],
    ["ART03", "Borradores de Nata", 3, 10],
    ["ART04", "Marcadores Borrables", 8, 8],
    ["ART05", "Reglas Plásticas 30cm", 2, 6]
]

print("========================================")
print("   AUDITORÍA DE INVENTARIO Y PEDIDOS    ")
print("========================================")

for articulo in matriz_inventario:
    nombre = articulo[1]
    stock_act = articulo[2]
    stock_min = articulo[3]
    
    cantidad_pedir = calcular_cantidad_a_pedir(stock_act, stock_min)
    
    print(f"Artículo: {nombre}")
    print(f" -> Cantidad exacta a solicitar: {cantidad_pedir}")
    print("-" * 40)
    
    
     
        
