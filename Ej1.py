#Lista de usuarios fijos
Lista = [['nome1','contrasinal1'], ['nome2','contrasinal2'],['nome3','contrasinal3']]

#Funcion para añadir usuarios
def añadirUsuarioLista(lista):
    usuario = input('Añadir usuario: ')
    lista.append(usuario)
    print('Usuario añadido con exito')

#Funcion para añadir contraseñas
def añadirContraseñaLista(lista):
    contraseña = input('Añadir contraseña: ')
    lista.append(contraseña)
    print('Contraseña añadida con exito')

#Funcion para comprobar si los usuarios estan en la lista
def comprobarUsuarioLista(lista):
    nombreUsuario = input('Introduce el nombre del usuario: ')
    if nombreUsuario in lista:
        print('El usuario ya existe: ')
    else:
        print('El usuario no existe')

#Funcion para comprobar si las contraseñas estan en la lista
def comprobarContraseñaLista(lista):
    contraseñaUsuario = input('Introduce la contraseña del usuario: ')
    if contraseñaUsuario in lista:
        print('La contraseña es correcta')
    else:
        print('la contraseña es incorrecta')

#Menú de opciones
def menu():
    while True:
        print(''' Opciones: [1] Añadir un usuario a la lista [2] Añadir una contraseña a la lista [3] Comprobar si el usuario esta en la lista [4] Comprobar si la contraseña es correcta''')
        opcion = int(input('Elija una opcion: '))
        if opcion == 1: añadirUsuarioLista(Lista)
        elif opcion == 2: añadirContraseñaLista(Lista)
        elif opcion == 3: comprobarUsuarioLista(Lista)
        elif opcion == 4: comprobarContraseñaLista(Lista)
        break
menu()