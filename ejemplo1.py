# Nombre del estudiante: Juan David Alvarez Valderrama
# Grupo:213022A_2202
# Programa: Fundamentos de Programación
# Código Fuente: autoría propia
# profesor: victor fernando canon rodriguez



# Matriz de inventario: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Lapiceros", 10, 15],
    ["A002", "Cuadernos", 25, 20],
    ["A003", "Borradores", 5, 10],
    ["A004", "Reglas", 12, 12],
    ["A005", "Marcadores", 8, 15]
]

# Función para calcular la cantidad a pedir
def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Generar lista de pedidos
def generar_pedidos(inventario):
    pedidos = []
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = cantidad_a_pedir(stock_actual, stock_minimo)
        pedidos.append([nombre, cantidad])
    return pedidos

# Mostrar lista de pedidos
pedidos = generar_pedidos(inventario)
print("Lista de pedidos:")
for nombre, cantidad in pedidos:
    print(f"- {nombre}: {cantidad} unidades")

