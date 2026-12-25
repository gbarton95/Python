"""
Ejercicio 3: Cálculo de números pares e impares.
Funciones que devuelven varios valores, manejo de listas. 

Requisitos:
• Usa una función que devuelva múltiples valores.
• Usa una lista y recorre sus elementos para contar pares e impares. 

"""

def contar_pares_impares(lista_numeros):
    pares: int = 0
    impares: int = 0
    
    for numero in lista_numeros:
        if not isinstance(numero, int):
            raise ValueError(f"El valor {numero} no es un número entero")
        elif numero % 2 == 0:
            pares += 1
        elif numero % 2 != 0:
            impares += 1    
    return (pares, impares)

def main():
    lista_numeros = []    
    print("Introduce un listado de números. Para terminar la lista, introduce 0")
    
    while True:
        try:
            user_input = int(input("Nuevo número: "))
        except ValueError:
            print("No es un número entero, intente de nuevo.")
        else:
            if user_input == 0:
                break
            lista_numeros.append(user_input)
    
    pares, impares = contar_pares_impares(lista_numeros)
    print("El listado es: ", sorted(lista_numeros))
    print(f'En la lista hay {pares} números pares y {impares} números impares.')
    

# Main Guard
if __name__ == "__main__":
    main()