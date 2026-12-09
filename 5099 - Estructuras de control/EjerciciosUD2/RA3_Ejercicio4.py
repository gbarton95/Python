"""
Diseña un programa que permita al usuario introducir n 
números enteros y cuente cuántos de ellos son positivos, 
cuántos son negativos y cuántos son ceros.
El valor de n será proporcionado por el usuario.
"""
n: int = 0

# Solicitar al usuario la cantidad de números que desea introducir
# Validar que los valores introducidos sean numéricos enteros
while n == 0:
    try:
        user_n = int(input("Introduzca un número del 1 al 50: "))
        if 0 < user_n < 51:
            n = user_n
        else:
            print("Error de formato, inténtelo otra vez.")
    except ValueError:
        n = 0
        print("Error de formato, inténtelo otra vez.")
        
# Utilizar tres variables para contar positivos, negativos y ceros
positivos: int = 0
negativos: int = 0
ceros: int = 0

# Utilizar un bucle para solicitar y clasificar los números introducidos
for i in range(1, n + 1):
    while True:
        try:
            num = int(input(f"Número {i}: "))
            #Comparar cada número introducido para clasificarlo correctamente
            if num > 0:
                positivos+=1
            elif num < 0:
                negativos+=1
            else:
                ceros+=1
            break
        except ValueError:
            print("Error de formato, inténtelo otra vez.")

# Mostrar al finalizar las cantidades de números positivos, negativos y ceros
print(f"Ha introducido {positivos} números positivos, {negativos} números negativos y {ceros} ceros.")
    
