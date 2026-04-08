import uuid
from datetime import datetime
from validaciones import validar_contenido

#funcion para agregar tarea
def agregar_tarea(nombre_usuario, tarea, estado, prioridad, base_de_datos):
    actual = datetime.now()
    formateo = actual.strftime("%Y-%m-%d %H:%M")
    formateo = formateo.split(" ")
    resultado = f"Fecha: {formateo[0]} - Hora: {formateo[1]}"
    nueva_tarea = {
        'id': str(uuid.uuid4()),
        'tarea': tarea,
        'prioridad': prioridad,
        'estado': estado,
        'fecha_de_creacion': resultado
    }
    base_de_datos[nombre_usuario].append(nueva_tarea)
    

#funcion para mostrar tareas
def mostrar_tareas(nombre, base_de_datos):
    print(f"Tus tareas {nombre} son: ")
    tareas = base_de_datos[nombre]
    if not tareas:
        print("No tienes tareas aun")
        return

    for i, tarea in enumerate(tareas):
        print(f"{i+1}. Nombre: {tarea['tarea']} - Estado: {tarea['estado']} - Prioridad: {tarea['prioridad']}")

#funcion para encontrar tareas
def encontrar_tareas(nombre_usuario, nombre, base_de_datos):
    tareas = base_de_datos[nombre_usuario]
    for i, tarea in enumerate(tareas):
        if tarea['tarea'].lower() == nombre:
            return True, i
    return False, None

#funcion para actualizar una tarea
def actualizar_tarea(diccionario, nombre, indice):
    nuevo_nombre = input("Ingresa el nuevo nombre: ")
    nuevo_estado = input("Ingresa el nuevo estado: ")
    cambiar_prioridad = input("Ingresa el nuevo nivel de prioridad que tiene la tarea: ")
    if not nuevo_nombre or not nuevo_estado:
        print("Campos vacios")
        return
    diccionario[nombre][indice]["tarea"] = nuevo_nombre
    diccionario[nombre][indice]["estado"] = nuevo_estado
    diccionario[nombre][indice]["prioridad"] = cambiar_prioridad

#funcion para reutilizar al ver las tareas en los filtros
def ver_tareas_filtradas(tareas_filtradas):
    for tarea in tareas_filtradas:
        print(f"Nombre: {tarea['tarea']} || Prioridad: {tarea['prioridad']} || Estado: {tarea['estado']}")
        

#funcion para filtrar tareas segun el estado
def filtrar_estado(diccionario, nombre):
    if not validar_contenido(diccionario, nombre):
        print("No tienes tareas aún")
    print("Ingresa tu opcion: \n1. Tareas completadas \n2. Tareas pendientes ")
    try:
        usuario_interaccion_estado = int(input("Tú opcion: "))

        if usuario_interaccion_estado == 1:
            tareas_completas = list(filter(lambda tarea: tarea['estado'] == 'completada', diccionario[nombre]))
            if not tareas_completas:
                print("No tienes tareas completadas")
            ver_tareas_filtradas(tareas_completas)
        elif usuario_interaccion_estado == 2:
            tareas_pendientes = list(filter(lambda tarea: tarea['estado'] == "pendiente", diccionario[nombre]))
            if not tareas_pendientes:
                print("No tienes tareas pendientes")
            ver_tareas_filtradas(tareas_pendientes)
        else:
            print("Opcion fuera del rango")
            
    except ValueError as e:
        print(f"Error: {e}. \nEl valor ingresado no es valido.")

#funcion para filtrar por prioridad
def filtrar_prioridad(diccionario, nombre):
    if not validar_contenido(diccionario, nombre):
        print("No tienes tareas aún.")
    print("Puedes ver las tareas segun su prioridad (1.baja - 2.media - 3.alta)")
    try:
        usuario_interaccion_prioridad = int(input("Tú opcion: "))
            
        if usuario_interaccion_prioridad == 1:
            prioridad_baja = list(filter(lambda tarea: tarea['prioridad'] == "baja", diccionario[nombre]))
            if not prioridad_baja:
                print("No cuentas con tareas con prioridad baja")
            ver_tareas_filtradas(prioridad_baja)

        elif usuario_interaccion_prioridad == 2:
            prioridad_media = list(filter(lambda tarea: tarea['prioridad'] =="media", diccionario[nombre]))
            if not prioridad_media:
                print("No cuentas con tareas con prioridad media")
            ver_tareas_filtradas(prioridad_media)

        elif usuario_interaccion_prioridad == 3:
            prioridad_alta = list(filter(lambda tarea: tarea['prioridad'] == "alta", diccionario[nombre]))
            if not prioridad_alta:
                print("No cuentas con tareas con prioridad alta")
            ver_tareas_filtradas(prioridad_alta)

        else:
            print("Opcion invalida")

    except ValueError as e:
        print(f"Error: {e} \nValor ingresado en opciones invalido")