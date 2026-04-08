## Task Manager CLI (Python)

Aplicación de gestión de tareas en consola desarrollada en Python, enfocada en aplicar buenas prácticas de programación, organización del código y manejo de datos persistentes.

## Descripción

Este proyecto es un gestor de tareas por consola que permite a múltiples usuarios:

- Registrarse e iniciar sesión
- Crear tareas
- Editar tareas
- Eliminar tareas
- Filtrar tareas por estado y prioridad
- Persistir la información en archivos JSON

El enfoque principal no fue solo que funcione, sino cómo construir un sistema estructurado, escalable y robusto.

## Estructura del Proyecto

task_manager/
│
├── inicio.py                # Punto de entrada del programa
├── funcion_principal.py    # Control del flujo principal (menú)
├── funciones_tareas.py     # Lógica de negocio de tareas
├── historial.py            # Manejo de persistencia (JSON)
├── validaciones.py         # Validaciones básicas
└── usuarios.json           # Base de datos local

## Tecnologías usadas

- Python 3
- JSON (persistencia de datos)
- uuid (IDs únicos)
- datetime (timestamps)

## Conceptos aplicados

Este proyecto está basado en principios clave de programación:

- Dividir y vencer
- Pensamiento algorítmico (input → proceso → output)
- Separación de responsabilidades
- Persistencia de datos
- Manejo de errores (try/except)
- Edge cases básicos
- Uso de identificadores únicos (UUID)
- Flujo de ejecución controlado

## Limitaciones actuales

Este proyecto representa una etapa de aprendizaje, por lo que aún puede mejorar en:

- Separación completa entre lógica y entrada de usuario (input/output)
- Validaciones más estrictas (estado y prioridad)
- Uso completo de IDs en lugar de nombres
- Mejor arquitectura (ej: servicios más desacoplados)

## Posibles mejoras (roadmap)

- Separar completamente lógica de negocio y UI
- Implementar clases (Programación Orientada a Objetos)
- Validaciones más robustas
- Búsqueda por ID en lugar de nombre
- Sistema de logs
- Migración a interfaz gráfica o API

## Evolución del proyecto

Este proyecto no solo representa una solución funcional, sino una evolución en la forma de pensar como desarrollador:

- Primero hacer que funcione
- Luego entenderlo profundamente (ingeniería inversa)
- Finalmente optimizar y estructurar mejor

## Nota personal

Este proyecto forma parte de mi proceso de crecimiento como desarrollador.
Mi enfoque no es solo escribir código, sino aprender a diseñar soluciones reales, robustas y escalables.

## Cómo ejecutar

python inicio.py

## Futuro

Este proyecto puede evolucionar hacia:

- Uso de clases (POO)
- API REST (Flask / FastAPI)
- Base de datos real (SQLite / PostgreSQL)
- Interfaz web

## Conclusión

Más que un simple gestor de tareas, este proyecto representa el inicio de una transición de escribir código… a pensar como ingeniero de software.

## Desarrollador

Emmanuel Pesantes