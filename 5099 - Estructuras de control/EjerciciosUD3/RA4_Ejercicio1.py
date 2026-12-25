"""
Ejercicio 1: Conversión de grados. Definición de funciones, parámetros, conversión de unidades.

Requisitos:
• Usa una función con dos parámetros, uno de ellos con un valor por defecto.
• La función devolverá el resultado de la conversión y la dirección ('CtoF' o 'FtoC').
• Se creará un main que llamará a la función y mostrará por pantalla la respuesta.
"""
# Función
def convertir_grados(temp, dir="CtoF"):
    """ 
    Convierte entre grados Celsius y Fahrenheit.
    Por defecto, la dirección es CtoF.
    Args: 
        temp (float): temperatura en grados (con o sin decimales).
        dir (string): dirección de la conversión. Valores permitidos:
            - "CtoF" (Celsius to Farenheit)
            - "FtoC" (Farenheit to Celsius)
    Returns:
        Temperatura (float) convertida a la unidad correspondiente. 
    """
    if dir == "CtoF":
        temp_convertida: float = temp * 9/5 + 32      
        return print(f"{temp} grados Celsius son {round(temp_convertida, 2)} grados Farenheit")
    else:
        temp_convertida: float = (temp - 32) * 5/9
        return print(f"{temp} grados Farenheit son {round(temp_convertida, 2)} grados Celsius")
    
    
# Main (punto de entrada)
def main():
    print("~~~~~~~~~~~~~~~~ CONVERTIDOR DE TEMPERATURAS ~~~~~~~~~~~~~~~~")
    direccion = "CtoF"
    
    # Validar la unidad de temperatura
    while True:
        unidad = input("Indique la unidad de temperatura (C / F): ").upper()
        if unidad in ("C", "F"):
            if unidad == "F": direccion = "FtoC"
            break
        print("Error: debe introducir C (Celsius) o F (Fahrenheit).")
    
    # Validar la temperatura
    while True:
        try:
            temperatura = float(input(f"Introduzca una temperatura en grados {unidad}: "))
            break

        except ValueError:
            print(">> Error: debe introducir un valor numérico válido. Los decimales se indican con '.'")

    # Empleo de la función convertidora
    convertir_grados(temperatura, direccion)
    
    
    # Pensándolo luego, me he dado cuenta de que
    #   1. No necesitaba pedir nada al usuario, podría haberlo hecho directo.
    #   2. La conversión debería retornar las unidades y hacer el print fuera.


# Main Guard
if __name__ == "__main__":
    main()