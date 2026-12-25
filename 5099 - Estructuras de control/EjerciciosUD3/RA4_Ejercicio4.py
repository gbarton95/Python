"""
Ejercicio 4: Cálculo de potencia.
Funciones lambda, cálculo matemático. 

Requisitos:
• Usa una función lambda para realizar el cálculo.
• Calcula la potencia usando los parámetros ingresados por el usuario. 

"""

def main():
    # Usar función lambda para calcular potencia sobre el número de usuario
    potencia = lambda base, exponente: base ** exponente
    
    while True:
        try:
            base = int(input("Introduzca un número entero: "))
            exponente = int(input("Introduzca a qué potencia quiere elevarlo: "))
            
            print(f"{base} elevado a {exponente} es igual a: {potencia(base, exponente)}")
            break
        except ValueError:
            print("Error: No se ha introducido un número entero.")


# Main Guard
if __name__ == "__main__":
    main()