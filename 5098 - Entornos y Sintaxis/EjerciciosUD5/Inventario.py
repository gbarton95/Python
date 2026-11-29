"""
1. Crear un diccionario para cada producto 
con las claves nombre, cantidad y precio.
2. Almacenar los tres diccionarios en una lista llamada inventario.
3. Mostrar por pantalla la lista completa de productos.
4. Mostrar únicamente el nombre del segundo producto de la lista.
5. Modificar la cantidad de monitores, estableciendo su valor en 4.
6. Añadir a la lista un nuevo producto: 2 "Webcam", precio 39.90.
7. Eliminar de la lista el producto correspondiente al ratón.
8. Mostrar el inventario actualizado y el número total de productos.
"""

#1 Crear diccionario para CADA producto
teclado = { 'nombre': 'Teclado', 'cantidad': 3, 'precio': 24.50  }
raton = { 'nombre': 'Ratón', 'cantidad': 2, 'precio': 13.75  }
monitor = { 'nombre': 'Monitor', 'cantidad': 1, 'precio': 169.90  }

#2 Lista inventario
inventario = [teclado, raton, monitor]

#3 Mostrar lista completa
print("Inventario original:", inventario)

#4 Nombre del segundo producto de lista
print("Segundo producto:", inventario[1]['nombre'])

#5 Modificar cantidad de monitores
inventario[2]['cantidad'] = 4

#6 Añadir webcam a inventario
inventario.append({ 'nombre': 'Webcam', 'cantidad': 2, 'precio': 39.90 })

#7 Eliminar ratón (posición 1)
inventario.pop(1)

#8 Mostrar inventario actualizado
print("Inventario final:", inventario)