"""
1. Crear un diccionario llamado productos con cuatro productos: 
(Teclado, Ratón, Monitor y Webcam) con precios (libres).
2. Crear un nuevo diccionario llamado 'seleccionados' que contenga 
solamente los productos Teclado y Ratón usando los valores de diccionario.
3. Mostrar por pantalla ambos diccionarios.
"""

# Crear diccionario
diccionario = { 'Teclado': 10, 'Raton': 8, 'Monitor': 25, 'Webcam': 40}

# Crear seleccionados
seleccionados = { 'Teclado': diccionario['Teclado'], 'Raton': diccionario['Raton'] }

# Mostrar ambos conjuntos
print('El diccionario original: ', diccionario)
print('El diccionario parcial: ', seleccionados)


