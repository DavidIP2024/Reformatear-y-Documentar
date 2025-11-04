Lista = [['nome1','contrasinal1'], ['nome2','contrasinal2'],['nome3','contrasinal3']]

def añadirUsuarioLista(lista):
    usuario = input('Añadir usuario: ')
    lista.append(usuario)
    print('Usuario añadido con exito')


def añadirContraseñaLista(lista):
    contraseña = input('Añadir contraseña: ')
    lista.append(contraseña)
    print('Contraseña añadida con exito')

def comprobarUsuarioLista(lista):
    nombreUsuario = input('Introduce el nombre del usuario: ')
    if nombreUsuario in lista:
        print('El usuario ya existe: ')
    else:
        print('El usuario no existe')