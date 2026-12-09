"""
Convertir el siguiente programa a una list comprehension equivalente 
y comprobar que el resultado es el mismo. La solución final deberá crear 
la lista "divisibles" mediante una comprensión de listas, sin utilizar 
un bucle for convencional para construirla. 
"""

# Bloque tradicional
divisibles = []  
for i in range(1, 101):  
    if i % 5 ==0: 
        divisibles.append(i)  
print("Resultado bloque tradicional:",divisibles) 

# list comprehension: ["expresión" for "elemento" in "iterable" if "condición"]
    # expresión > qué quiero guardar (transformando o sin transformar)
    # elemento in iterable > qué elemento saco de qué colección
    # condición > cumpliendo qué condición
divisibles = [divisor_cinco for divisor_cinco in range(1,101) if divisor_cinco % 5 == 0]
print("Resultado list comprehension:",divisibles) 




