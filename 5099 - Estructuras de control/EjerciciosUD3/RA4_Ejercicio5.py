"""
Ejercicio 5: Creación de listas con funciones.
Funciones que generan listas, recursión. 

Requisitos:
• Usa una función recursiva para generar la lista.
• Evitar recursión infinita.

Apuntes de recursividad: Necesitamos
    1. Caso base: condición que detiene la recursividad.
    2. Caso recursivo: llamada a la propia función con un problema más pequeño.

"""

def generar_lista(numero):
    # Caso base (cero)
    if numero <= 0:
        return []
    # Caso recursivo (añade el número y vuelve a iterar)
    else:
        return generar_lista(numero - 1) + [numero] 

def main():
    while True:
        try:
            user_num = int(input("Introduzca un número entero: "))
            if user_num <= 0:
                raise ValueError()
        except ValueError:
            print("Error: No se puede generar el listado.")
        else:
            print(generar_lista(user_num))
            break

# Main Guard
if __name__ == "__main__":
    main()