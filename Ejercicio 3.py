cantidad = int(input('Cuantos estudiantes va a registrar : '))#cantidad de estudiantes a registrar
contador = 1#variable para el contador de while
while(contador) <= cantidad:
    nombre = input('Nombre del estudiante : ')#nombre del estudiante
    nota1 = float(input('Ingrese nota 1 : '))#nota 1
    nota2 = float(input('Ingrese nota 2 : '))#nota 2
    nota3 = float(input('Ingrese nota 3 : '))#nota 3

    promedio = (nota1 + nota2 + nota3) / 3#pomredio final del estudiante

    if promedio >= 4.5:
        calificacion = 'Excelente'
    elif promedio >= 3.8:
        calificacion = 'Bueno'
    elif promedio >= 3.0:
        calificacion = 'Aceptable'
    else:
        calificacion = 'Reprobado'

    print(f'Estudiante {nombre}')
    print(f'Promedio', round(promedio, 2))
    print(f'Calificacion {calificacion}')
    contador += 1
               
    
