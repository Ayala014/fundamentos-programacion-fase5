# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Estudiante: Daniel Mauricio Villamil Ayala
# Fase 5 - Evaluación Final POA
# Problema 2: Menú de Restaurante

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un descuento del 15% 
    si cumple con la categoría objetivo y supera el umbral de precio base.
    
    Parámetros:
        producto (list): Lista con [Nombre, Categoría, Precio Base].
        categoria_objetivo (str): Categoría que tiene la promoción.
        umbral_precio (float): Precio mínimo para aplicar el descuento.
        
    Retorna:
        tuple: (Nombre del producto, Precio Base, Precio Final)
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: Validar categoría Y precio base mayor al umbral
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio base si no cumple las condiciones
        precio_final = precio_base
        
    return nombre, precio_base, precio_final


def main():
    # 1. Definición de la Matriz Inicial
    # Formato: [Nombre del Producto, Categoría, Precio Base]
    # Se requieren al menos 6 productos de diversas categorías
    matriz_menu = [
        ["Hamburguesa Sencilla", "Comidas Rápidas", 25000],
        ["Pizza Carnívora", "Pizzas", 35000],
        ["Jugo de Mora", "Bebidas", 7000],
        ["Pizza Champiñones", "Pizzas", 28000],
        ["Ensalada César", "Saludable", 22000],
        ["Lasaña Mixta", "Pastas", 32000]
    ]
    
    # Parámetros de la promoción definidos para el ejercicio
    categoria_promocion = "Pizzas"
    umbral_promocion = 30000
    
    print("="*60)
    print(f"   MENÚ DEL RESTAURANTE - PROMOCIÓN 15% EN {categoria_promocion.upper()}")
    print("="*60)
    
    # 2. Iteración sobre la matriz para calcular y mostrar resultados
    for item in matriz_menu:
        # Llamado al módulo para cada producto
        nombre_prod, precio_b, precio_f = calcular_precio_final(item, categoria_promocion, umbral_promocion)
        
        # 3. Salida de datos en consola
        if precio_b != precio_f:
            print(f"Producto: {nombre_prod:20} | Precio Base: ${precio_b} | Precio Final: ${precio_f} (-15%)")
        else:
            print(f"Producto: {nombre_prod:20} | Precio Base: ${precio_b} | Precio Final: ${precio_f}")
            
    print("="*60)

# Punto de inicio del programa
if __name__ == "__main__":
    main()
