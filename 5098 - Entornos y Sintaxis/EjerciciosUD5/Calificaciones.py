"""
1. Crear diccionario 'calificaciones' con nombre y lista.
2. Mostrar por pantalla el diccionario completo.
3. Mostrar únicamente las calificaciones de Alicia.
4. Mostrar la nota de la segunda actividad de Bruno.
5. Modificar la tercera calificación de Diego, sustituyendo su valor por 7.
6. Añadir una nueva estudiante llamada Elena con las calificaciones [8, 7, 9].
7. Eliminar del diccionario al estudiante Bruno.
8. Mostrar el diccionario actualizado, los nombres de los estudiantes 
mediante keys(), las listas de calificaciones mediante values()
y el número total de estudiantes.
"""

#1 Crear 'calificaciones'
calificaciones = {
    'Alicia': [7, 8, 6],
    'Bruno': [5, 4, 6],
    'Celia': [9, 8, 9],
    'Diego': [6, 6, 5]
}

#2 Mostrar diccionario completo
print("Todas las calificaciones:", calificaciones)

#3 Mostrar calificaciones Alicia
print("Calificaciones de Alicia:", calificaciones['Alicia'])

#4 Mostrar segunda nota de Bruno
print("Segunda nota de Bruno:", calificaciones['Bruno'][1])

#5 Modificar calificación Diego
calificaciones['Diego'][2] = 7

#6 Añadir estudiante Elena
calificaciones['Elena'] = [8, 7, 9]

#7 Eliminar estudiante Bruno
del calificaciones['Bruno'] #por clave

#8 Mostrar diccionario, keys() y values()
print('Diccionario actualizado',calificaciones)
print("Nombres de los alumnos: ", list(calificaciones.keys()))
print("Notas de los alumnos: ", list(calificaciones.values()))
#PD: casteo a 'list' para evitar el dict_ impreso

