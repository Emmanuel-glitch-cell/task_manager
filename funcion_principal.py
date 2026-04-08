from historial import guardar_datos
from funciones_servicio_tareas import agregar_tarea, mostrar_tareas, actualizar_tarea, encontrar_tareas, filtrar_estado, filtrar_prioridad
from validaciones import validar_contenido

def funcion_principal(nombre, diccionario):
    print(f"¿Que deseas hacer el dia de hoy {nombre}?")
    while True:
        try:
            opciones = int(input("Menu principal: \n1. Agregar tarea \n2. Ver tareas \n3. Eliminar tarea \n4. Editar tarea \n5. Filtrar por estado \n6. Filtrar por prioridad \n7. Salir \nTú: "))
            match opciones:
                case 1:
                    while True:
                        tarea = input("Ingresa el nombre de la tarea: ").strip().lower()
                        if not tarea:
                            print("El campo del nombre de la tarea no puede quedar vacio.")
                            continue
                        if any(t.get("tarea") == tarea.strip() for t in diccionario[nombre]):
                            print("Tarea ya registrada")
                            break
                        prioridad = input("Ingresa la prioridad que tiene tu tarea (baja, media o alta): ").lower()
                        if not prioridad:
                            print("El campo del prioridad no puede quedar vacio.")
                            continue
                        if prioridad.strip().lower() not in ["baja", "media", "alta"]:
                            print("El contenido ingresado en el campo de prioridad no es valido, ingresar solo 'baja, media o alta'. ")
                            continue
                        estado = input("Ingresa el estado de la tarea (completo/pendiente): ").lower()
                        if not estado:
                            print("El campo de estado no puede quedar vacio.")
                            continue
                        if estado.strip().lower() not in ["completada", "pendiente"]:
                            print("El contenido ingresado en el campo de estado no es valido, ingresar solo 'completada o pendiente'. ")
                            continue

                        agregar_tarea(nombre, tarea, estado, prioridad, diccionario)
                        pregunta = input("¿Deseas agregar otra tarea? (si/no): ").lower()
                        if pregunta == "no":
                            break
                    guardar_datos(diccionario)


                case 2:
                    mostrar_tareas(nombre, diccionario)


                case 3:
                    while True:
                        if not validar_contenido(diccionario, nombre):
                            print("No tienes tareas aun")
                            break
                        else:
                            tarea_eliminar = input("Ingresa el nombre de la tarea a eliminar").lower()
                            if not tarea_eliminar:
                                print("No puede quedar el campo de nombre vacio")
                                continue
                            validacion, resultado = encontrar_tareas(nombre, tarea_eliminar, diccionario)
                            if validacion:
                                diccionario[nombre].pop(resultado)
                                print("Tarea eliminada.")
                            else:
                                print("No se encontro la tarea")
                            pregunta_eliminar = input("¿Deseas eliminar otra tarea? (si/no): ").lower()
                            if pregunta_eliminar == "no":
                                print("Entendido")
                                break
                    guardar_datos(diccionario)


                case 4:
                    while True:
                        if not validar_contenido(diccionario, nombre):
                            print("No tienes tareas agregadas aun")
                            break
                        else:
                            tarea_editar = input("Ingresa el nombre de la tarea a editar: ").lower()
                            if not tarea_editar:
                                print("El campo del nombre de la tarea a editar no puede quedar vacia.")
                                continue
                            validacion, resultado = encontrar_tareas(nombre, tarea_editar, diccionario)
                            if validacion:
                                actualizar_tarea(diccionario, nombre, resultado)
                                print("Tarea actualizada correctamente.")
                            else:
                                print("Tarea no encontrada.")
                                continue
                            pregunta_editar = input("¿Deseas editar otra tarea? (si/no): ").lower()
                            if pregunta_editar == "no":
                                print("Entendido")
                                break
                    guardar_datos(diccionario)
                
                case 5:
                    filtrar_estado(diccionario, nombre)

                case 6:
                    filtrar_prioridad(diccionario, nombre)

                case 7:
                    print("Gracias por usar mi programa")
                    guardar_datos(diccionario)
                    break

                case _:
                    print("Opcion ingresada fuera del rango.")
                    continue

        except ValueError:
            print("Valor ingresado invalido.")