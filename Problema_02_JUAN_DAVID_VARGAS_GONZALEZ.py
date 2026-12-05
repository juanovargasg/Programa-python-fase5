
# JUAN DAVID
# 271
# Ingenieria en sistemas
# autoria propia

CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 15000
DESCUENTO = 0.15

MENU = [
    ["Limonada", "Bebidas", 5000],
    ["Jugo de mora", "Bebidas", 7000],
    ["Bandeja paisa", "Platos fuertes", 28000],
    ["Pechuga a la plancha", "Platos fuertes", 22000],
    ["Sopa del día", "Platos fuertes", 12000],
    ["Brownie", "Postres", 9000],
    ["Almuerzo ejecutivo", "Platos fuertes", 15000]
]


def calcular_precio_final(producto):
    """Devuelve el precio final de un producto: aplica el descuento si cumple las dos condiciones."""
    categoria = producto[1]
    precio_base = producto[2]
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base - precio_base * DESCUENTO
    else:
        return precio_base


def mostrar_informe(menu):
    """Muestra el nombre, el precio base y el precio final de cada producto."""
    print("\n--- INFORME DE PRECIOS DEL MENÚ ---")
    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto)
        print(f"Producto: {nombre} | Precio base: {precio_base} | Precio final: {precio_final}")


if __name__ == "__main__":
    mostrar_informe(MENU)