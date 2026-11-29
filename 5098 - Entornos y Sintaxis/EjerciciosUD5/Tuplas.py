"""
1. Solicitar al usuario los nombres de los días de la semana.
2. Almacenar ordenadamente los siete nombres introducidos en una tupla.
3. Solicitar al usuario un número entero comprendido entre 1 y 7.
4. Mostrar por pantalla el día de la semana correspondiente.
"""

# Solicitar datos a usuario
print("Introduce el nombre del día 1")
dia_1 : str = input()
print("Introduce el nombre del día 2")
dia_2 : str = input()
print("Introduce el nombre del día 3")
dia_3 : str = input()
print("Introduce el nombre del día 4")
dia_4 : str = input()
print("Introduce el nombre del día 5")
dia_5 : str = input()
print("Introduce el nombre del día 6")
dia_6 : str = input()
print("Introduce el nombre del día 7")
dia_7 : str = input()

# Almacenar en orden
dias_semana : tuple[str] = (dia_1, dia_2, dia_3, dia_4, dia_5, dia_6, dia_7)

# Solicitar número
print("Introduzca un número del 1 al 7")
num : int = int(input())

# Imprimir día correspondiente
print(dias_semana[num - 1])