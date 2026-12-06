# Escribe un programa que solicite al usuario un número entero 
# n y calcule la suma de todos los números impares entre 1 y n.
num: int = int(input("Introduzca un número entero: "))
impares = []
suma_impares: int = 0

while num < 2:
    print("El número debe ser positivo y mayor que 1.")
    num = int(input("Introduzca un número entero: "))

for i in range(1, num+1):
    if i % 2 != 0:
        suma_impares += i
        impares.append(i)
            
# Para visualizarlo mejor, utilizo el método join mapeando los números a string:
print("La suma de los impares hasta el número", num, "es:")
print(" + ".join(map(str, impares)), "=", suma_impares)



