"""
Diseña un programa que muestre todos los números perfectos menores 
o iguales que n, donde n es un número entero positivo introducido por el usuario. 
Un número perfecto es igual a la suma de sus divisores propios positivos, 
excluyendo al propio número. Por ejemplo, el 6 es perfecto porque 1 + 2 + 3 = 6. 
"""
# Solicitar al usuario un número entero positivo n
while True:
    try:
        n = int(input("Introduzca un número entero: "))
        if n > 0:
            break
        else:
            print("Error de formato, inténtelo otra vez.")

    except ValueError:
        print("Error de formato, inténtelo otra vez.")
        
# Utilizar bucles para encontrar los divisores propios de cada número hasta n
for numero_invidual in range(1, n+1):
    divisores = [] # por cada numero_individual, un array nuevo
    for divisor in range(1, numero_invidual): # no sumo 1 porque estamos "excluyendo al propio número"
        if numero_invidual % divisor == 0:
            divisores.append(divisor)
    
    if sum(divisores)==numero_invidual:
        print(f">>> {numero_invidual} <<< es un número perfecto porque la suma de sus",
              f"divisores {str(divisores)} es {sum(divisores)}")