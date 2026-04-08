from funcion_principal import funcion_principal
from historial import cargar_datos


diccionario = {}

diccionario = cargar_datos()
while True:
    try:
        opcion = int(input("¿Como deseas ingresar? \n1. Inicio de sesion \n2. Registrarse \n3. Salir \nTú: "))
        match opcion:
            case 1:
                nombre = input("Ingresa tu nombre: ")
                if nombre in diccionario:
                    print(f"Bievenido {nombre} a tu gestor de tareas.")
                    funcion_principal(nombre, diccionario)
                else:
                    print("No te encuentras registrado.")
            case 2:
                nuevo_usuario = input("Ingresa tu nombre de usuario: ")
                if nuevo_usuario not in diccionario:
                    diccionario[nuevo_usuario] = []
                    print(f"Bievenido {nuevo_usuario} a tu gestor de tareas.")
                    funcion_principal(nuevo_usuario, diccionario)
                else:
                    print("Usuario existente.")
            case 3:
                print("Gracias por usar mi programa.")
                break
            case _:
                print("Opcion fuera del rango")
                continue
    except ValueError:
        print("Valor ingresado invalido")
        continue
