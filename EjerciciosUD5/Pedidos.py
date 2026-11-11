"""
1. Crear una lista llamada pedidos con los tres diccionarios proporcionados.
2. Mostrar por pantalla la lista completa de pedidos.
3. Mostrar únicamente el nombre del producto correspondiente al primer pedido.
4. Mostrar el número de unidades del segundo pedido.
5. Modificar las unidades del tercer pedido, estableciendo su valor en 5.
6. Añadir código «A4», producto «Teclado», unidades 4 y precio 25.
7. Eliminar de la lista el segundo pedido.
8. Mostrar por pantalla la lista de pedidos actualizada.
9. Mostrar el número total de pedidos almacenados en la lista.
"""

#1 Crear lista
pedidos = [
 {"codigo": "A1", "producto": "SSD", "unidades": 2, "precio": 58},
 {"codigo": "A2", "producto": "RAM", "unidades": 3, "precio": 32},
 {"codigo": "A3", "producto": "SSD", "unidades": 1, "precio": 58}
]

#2 Mostrar lista completa
print("Lista completa:", pedidos)

#3 Mostrar nombre primer pedido
print("Nombre del 1º pedido:", pedidos[0]['producto'])

#4 Mostrar cantidad de segundo producto
print("Número de unidades de 2º pedido:", pedidos[1]['unidades'])

#5 Modificar unidades de tercer pedido
pedidos[2]['unidades'] = 5

#6 Añadir pedido a lista
pedidos.append({"codigo": "A4", "producto": "Teclado", "unidades": 4, "precio": 25})

#7 Eliminar segundo pedido de lista
del pedidos[1]

#8 Mostrar lista actualizada
print("Lista actualizada:", pedidos)

#9 Mostrar total pedidos
print("Cantidad total de pedidos:", len(pedidos))
