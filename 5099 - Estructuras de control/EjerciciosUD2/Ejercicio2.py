# Cálculo del número más cercano
ref_number: int
num_2: int
num_3: int
num_4: int
num_5: int
closest_num: int # el más cercano a ref_number

# Pedir todos los números
print("Introduzca cinco números enteros de uno en uno.")
ref_number: int = int(input("Número 1 (el de referencia):"))
num_2: int = int(input("Número 2: "))
# de momento, a falta de más números,
# este segundo número será el más cercano
closest_num = num_2

# Ahora iremos comparando y sustituyendo el closest_num si procede
# para ello, usamos abs() que resuelve la diferencia absoluta
num_3: int = int(input("Número 3: "))
if abs(ref_number - num_3) < abs(ref_number - closest_num):
    closest_num = num_3
num_4: int = int(input("Número 4: "))
if abs(ref_number - num_4) < abs(ref_number - closest_num):
    closest_num = num_4
num_5: int = int(input("Número 5: "))
if abs(ref_number - num_5) < abs(ref_number - closest_num):
    closest_num = num_5

# Imprimimos el resultado: el número con menor diferencia
print(f"El número más cercano a {ref_number} es {closest_num}")