# Juego de adivinar el número
numero_secreto: int = 69
numero_actual: int = 0
intentos_validos: int = 0
intentos_totales: int = 0
jugadas = []

print("=== ADIVINA EL NÚMERO ")
print("Estoy pensando en un número entre 1 y 100...")

while numero_actual != numero_secreto:
    intentos_totales += 1 # contaremos todas las vueltas
    try:
        numero_actual = int(input(f"Jugadas anteriores: {jugadas} Intento {intentos_validos + 1}: "))
        # control de errores
        if numero_actual > 100 or numero_actual < 1:
            print("→ Error: Fuera de rango")
        else:
            # solamente llegamos aquí si el número es válido
            intentos_validos += 1
            jugadas.append(numero_actual)
            if numero_actual < numero_secreto:
                print("→ Demasiado bajo")
            elif numero_actual > numero_secreto:
                print("→ Demasiado alto")
            else:
                print("→ ¡Correcto!")
    except ValueError:
        print("→ Error: no es un número entero")
    
print("--- Resultado ---")
if intentos_validos > 1:
    print("Adivinaste en", intentos_validos, "intentos")
else: print("¡Adivinaste a la primera!")
print("Jugadas realizadas:", jugadas)

if intentos_validos <= 3:
    print("Valoración: Increíble")
elif intentos_validos <= 6:
    print("Valoración: Muy bien")
elif intentos_validos <= 10:
    print("Valoración: Bien")
else:
    print("Valoración: Sigue practicando")