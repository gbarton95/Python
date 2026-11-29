# Cálculo del valor máximo de cinco números
print("Introduzca 5 números enteros: ")
biggest: int = 0
# NO SE PUEDE USAR FOR NI WHILE
# for i in range(1,6):
#     current = int(input(f"Número {i}:"))
#     if current > biggest: 
#         biggest = current
    
# Primer número
current_num: int = int(input("Número 1: "))
biggest = current_num # guardamos el primero como el mayor

current_num: int = int(input("Número 2: "))
if current_num > biggest: biggest = current_num # si el nuevo es mayor, reemplazamos

# y repito el proceso las 3 veces restantes:
current_num: int = int(input("Número 3: "))
if current_num > biggest: biggest = current_num
current_num: int = int(input("Número 4: "))
if current_num > biggest: biggest = current_num
current_num: int = int(input("Número 5: "))
if current_num > biggest: biggest = current_num

# Imprimimos el resultado
print("El mayor número introducido es:", biggest)