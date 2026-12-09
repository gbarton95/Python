"""
Dada la siguiente lista, crear directamente una list comprehension 
que contenga únicamente los elementos de tipo str:
"""
mezcla = [1, "hola", 3.14, "mundo", True, "python"]
print("La mezcla original:", mezcla)

# list comprehension: ["expresión" for "elemento" in "iterable" if "condición"]
    # expresión > qué quiero guardar (transformando o sin transformar)
    # elemento in iterable > qué elemento saco de qué colección
    # condición > cumpliendo qué condición

filtro_strings = [elemento for elemento in mezcla if type(elemento)==str]
print("Filtrando solo los strings, quedaría:", filtro_strings)





