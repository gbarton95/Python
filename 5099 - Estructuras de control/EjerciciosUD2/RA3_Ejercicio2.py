# Diseña un programa que indique todos los números primos 
# hasta un número n introducido por el usuario.
num: int = 0
primos = []

# Empiezo a utilizar control de excepciones
while num < 2:
    try:
        num = int(input("Introduzca un número entero: "))
        for i in range(1, num+1):
            # De cada número tenemos que hacer otro bucle
            # y, si no hay coincidencias, lo guardo
            for y in range(2, i):
                if i % y == 0:
                    break
            else:
                primos.append(str(i))
    except ValueError:
        print("Debe ser un número mayor que 1.")
        num = int(input("Introduzca un número entero:"))

# Impresión ordenada de los primos
print("Hasta el número", num, "los primos son:", ", ".join(primos))


