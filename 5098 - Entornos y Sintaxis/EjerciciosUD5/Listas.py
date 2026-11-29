"""
1. Crear una lista que contenga los números enteros del 1 al 10.
2. Modificar el quinto elemento de la lista por '99'.
3. Añadir el número 11 al final de la lista.
4. Eliminar de la lista el elemento cuyo valor sea 7.
5. Mostrar por pantalla la lista resultante 
    y el número total de elementos que contiene.
"""


# Crear lista
lista : list[int] = list(range(1,11))

# Modificar elemento
lista[4] = 99

# Añadir elemento
lista.append(11)

# Eliminar elemento
lista.remove(7)

# Mostrar por pantalla
print(lista)
print("El número de elementos es ", len(lista))






