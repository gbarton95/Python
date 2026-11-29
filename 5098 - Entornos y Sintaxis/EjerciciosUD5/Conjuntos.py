"""
1. Crear los conjuntos A = {1, 2, 3, 4, 5} y B = {4, 5, 6, 7, 8}.
2. Calcular y mostrar la unión de A y B.
3. Calcular y mostrar la intersección de A y B.
4. Calcular y mostrar la diferencia de A respecto de B (A − B).
"""

# Crear conjuntos
conjunto_a : set[int] = {1, 2, 3, 4, 5}
conjunto_b : set[int] = {4, 5, 6, 7, 8}

# Sumar conjuntos
suma_conjuntos = (conjunto_a | conjunto_b)
print("La suma de los conjuntos es:", suma_conjuntos)

# Intersección de conjuntos
inters_conjuntos = (conjunto_a & conjunto_b)
print("La intersección de los conjuntos es:", inters_conjuntos)

# Diferencia de conjuntos
difer_conjuntos = (conjunto_a - conjunto_b)
print("La diferencia de los conjuntos es:", difer_conjuntos)





