# Sistema de gestión de mascotas

**Estudiante:** Ana Elizabeth Pilamunga Agualsaca  

**Carrera:** Tecnologías de la Información  

**Nivel:** Segundo 

**Docente:** Ing. Edwin Fernández 

**Asignatura:** Programación Orientada a Objetos  

**Tarea:** Semana 3 - Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

## Descripción de los programas

Los dos programas resuelven el mismo problema: registrar y mostrar el nombre, la especie y la edad de una mascota.

- **Programación Tradicional** (`programacion_tradicional/tradicional.py`): pide los datos por teclado, los guarda en variables y los muestra mediante funciones. No define clases ni objetos.
- **Programación Orientada a Objetos** (`programacion_poo/`): `mascota.py` define la clase `Mascota`, con sus atributos y los métodos `mostrar_informacion()` y `hacer_sonido()`. `main.py` pide los datos por teclado, crea dos objetos y ejecuta sus métodos.

## Estructura

```
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Ejecución

Se necesita Python 3. Desde la carpeta principal del proyecto:

```
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Reflexión

Me resultó más fácil entender el programa orientado a objetos, porque solicita los datos en orden, como mascota 1 y mascota 2, y al final indica qué sonido hace cada animal.

Noté que ambos programas solicitan los mismos datos: nombre, especie y edad. La diferencia es que el programa tradicional registra una mascota y muestra su información, mientras que el de POO devuelve más resultados, porque crea dos objetos de la clase `Mascota` y cada uno ejecuta los métodos `mostrar_informacion()` y `hacer_sonido()`.

Si tuviera que registrar muchas mascotas, usaría la Programación Orientada a Objetos, porque es más organizada: los datos y las acciones de cada mascota están juntos en una misma clase.
