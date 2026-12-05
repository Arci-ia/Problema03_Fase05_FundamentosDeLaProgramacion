# ==============================================================================
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (Código: 213022)
#
# Nombre del estudiante: Jeison Fabian Arciniegas Torres
# Grupo: 449
# Programa: Ingeniería Electrónica
# Fase 5: Evaluación Final POA
# Problema 3: Gestión de Inventario y Reabastecimiento de Artículos
# ==============================================================================

"""Determina qué artículos del inventario requieren reabastecimiento."""

# ==============================================================================
# 1. MATRIZ DE INVENTARIO INICIAL (Al menos 5 artículos)
# Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo]
# ==============================================================================
INVENTARIO = [
    ["ART-001", "Teclado Mecánico USB", 4, 10],
    ["ART-002", "Mouse Inalámbrico Óptico", 15, 12],
    ["ART-003", "Monitor LED 24 Pulgadas", 6, 6],
    ["ART-004", "Cable HDMI 2.0 (2m)", 2, 15],
    ["ART-005", "Diadema con Micrófono", 9, 8],
]


# ==============================================================================
# 2. MÓDULO DE CÁLCULO DE REABASTECIMIENTO
# ==============================================================================
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad exacta a pedir según el stock actual y el mínimo.

    Args:
        stock_actual (int): Unidades disponibles actualmente en bodega.
        stock_minimo (int): Umbral mínimo requerido para operar.

    Returns:
        int: Cantidad exacta de unidades a solicitar (0 si hay suficiente).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ==============================================================================
# 3. MÓDULO DE GENERACIÓN DE INFORME
# ==============================================================================
def generar_reporte_pedidos(matriz_inventario):
    """Recorre la matriz de inventario e imprime los pedidos requeridos."""
    print("=" * 62)
    print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)

        print(f"Artículo: {nombre:<26} | Cantidad a pedir: {cantidad_pedir}")

    print("=" * 62)


# ==============================================================================
# 4. PUNTO DE ENTRADA PRINCIPAL
# ==============================================================================
if __name__ == "__main__":
    generar_reporte_pedidos(INVENTARIO)