import json

#funcion de cargar datos
def cargar_datos():
    try:
        with open('usuarios.json', 'r') as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}
    
#funcion para guardar datos
def guardar_datos(base_de_datos):
    with open('usuarios.json', 'w') as archivo:
        json.dump(base_de_datos, archivo, indent=4)