"""
Diseña un programa para practicar operaciones matemáticas básicas (suma, resta y multiplicación). 
El programa generará aleatoriamente dos números entre 1 y 10 y seleccionará aleatoriamente una operación. 
El usuario deberá resolverla. Si responde correctamente, se presentará una nueva operación; si se equivoca, 
se repetirá la misma operación hasta que acierte. 
"""
import random

contador_correctas = 0
print("¡Practiquemos matemáticas!")

while contador_correctas < 4: # si llevamos 4 aciertos, ya no entramos al bucle
    # Generar dos números aleatorios entre 1 y 10
    primer_num: int = random.choice(range(1,11))
    segundo_num: int = random.choice(range(1,11))
    resultado: int = 0

    # Seleccionar aleatoriamente la operación: 1. suma (+), 2. resta (-) o 3. multiplicación (*)
    operacion: int = random.choice(range(1,4))
    simbolo: str = ""

    if operacion == 1:
        resultado = primer_num + segundo_num
        simbolo = "+"
    elif operacion == 2:
        resultado = primer_num - segundo_num
        simbolo = "-"
    else:
        resultado = primer_num * segundo_num
        simbolo = "*"

    # Comprobar si la respuesta introducida por el usuario es correcta
    # (repetir la misma pregunta mientras la respuesta sea incorrecta)
    while True:
        try:
            respuesta_usuario: int = int(input(f"{primer_num} {simbolo} {segundo_num} = "))
            while respuesta_usuario != resultado:
                print("Incorrecto, prueba otra vez: ")
                respuesta_usuario = int(input(f"{primer_num} {simbolo} {segundo_num} = "))
            
            # Continuar hasta completar correctamente cuatro operaciones
            contador_correctas+=1
            if contador_correctas < 4: print("¡Bien! Siguiente:")
            break
        except ValueError:
            print("Introduce un número entero.")
    
# Mostrar un mensaje de felicitación al finalizar
print("¡Felicidades! Has acertado", contador_correctas, "operaciones.")

