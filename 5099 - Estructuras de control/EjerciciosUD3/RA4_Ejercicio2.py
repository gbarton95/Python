"""
Ejercicio 2: Cálculo del área de figuras geométricas. Funciones multiparámetros, estructuras.

Requisitos:
• Usa una función con múltiples parámetros.
• Calcula el área en función del tipo de figura y sus parámetros específicos.
• Crea un main que aplique la función con los siguientes parámetros:
    o “circulo”, radio=3
    o "rectangulo", base=5, altura=4
    o "triangulo", base=6, altura=4

"""
import math

def calcular_area(figura, valorA, valorB=None):
    """
    Calcula el área de diferentes figuras geométricas.
    Args:
        figura (str): "circulo", "rectangulo", "triangulo"
        valorA (float):
            - si se trata de circulo, es el RADIO
            - si se trata de polígono, es la BASE
        valorB (float): altura, opcional
    Returns:
        area (float): calculada en la misma unidad
    """
    area = 0
    
    if figura == "circulo":
        area = math.pi * valorA**2
    elif figura == "rectangulo":
         area = valorA * valorB
    elif figura == "triangulo":
        area = valorA * valorB / 2
    else:
        raise ValueError("Figura geométrica no válida.")

    return (figura, area)
    

def main():
    # Ejemplo 1
    fig, ar = calcular_area("circulo", 3)
    print(f"El área del {fig} es: {round(ar, 2)}")
    # Ejemplo 2
    fig, ar = calcular_area("rectangulo", 5, 4)
    print(f"El área del {fig} es: {round(ar, 2)}")
    # Ejemplo 3
    fig, ar = calcular_area("triangulo", 6, 4)
    print(f"El área del {fig} es: {round(ar, 2)}")
    # Ejemplo excepción
    try:
        calcular_area("cuadrado", 33, 33)
    except ValueError as err:
        print(f"Error: {err}")
    
# Main Guard
if __name__ == "__main__":
    main()