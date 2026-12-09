"""
Crea un programa que pida a un usuario una tabla de multiplicar (1-10), 
le pregunte aleatoriamente *cada* número de la tabla y compruebe si 
la respuesta es correcta. 
Si acierta, el programa formulará la siguiente pregunta. 
Si falla, volverá a preguntar sobre ese mismo número hasta que acierte. 
El programa finalizará cuando haya respondido todo correctamente.
"""
import random

num: int = 0
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
fin_programa = False

print("¡Practique las tablas de multiplicar!")
while not fin_programa:
    try:
        num = int(input("Introduzca un número del 1 al 10: "))
        if num > 10 or num < 1: continue
        
        while (len(numeros) > 0):
            multiplo: int = random.choice(numeros)
            resultado = int(input((f"{num} x {multiplo} = ")))
            while resultado != num*multiplo:
                resultado = int(input("Incorrecto, inténtelo de nuevo: "))
            print("¡Correcto!")
            numeros.remove(multiplo) #Evitamos que reaparezca este múltiplo

        fin_programa = True
        print("Fin del programa")
                
    except ValueError:
        print("Error de formato.")
        numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] #porque volverá a empezar
    
