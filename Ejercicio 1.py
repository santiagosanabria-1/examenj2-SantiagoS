#Programa Resgistro de personas
while(True):
    nombre = input(f'Ingrese el nombre (Escribe Salir para irte del sistema) : ')  #nombre de la persona
    print('')
    if nombre == ('Salir'):#salir del sistema
        print('=' * 35)
        print('saliendo del sistema')
        print('=' * 35)
        break
    edad = int(input('Ingrese la edad del usurario : '))#edad del usuario
    if edad < 12:
        print('No puede Ingresar')
    if edad == 12 and edad <= 17:
        print('Puede ingresar con acompañante')
    if edad >= 18:
        print('Puede ingresar solo')
            
    


    
    
    
         
