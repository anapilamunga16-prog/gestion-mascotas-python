# Sistema de gestión de mascotas

**Estudiante:** Ana Elizabeth Pilamunga Agualsaca  
**Carrera:** Tecnologías de la Información  
**Nivel:**Segundo 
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

En el programa tradicional, los datos y las funciones están separados. El nombre, la especie y la edad son variables independientes que se deben pasar como parámetros a la función que los muestra. Para un problema tan pequeño, esta forma es directa y fácil de seguir, pero con más mascotas habría que manejar más variables y cuidar que no se mezclen sus datos.

En el programa orientado a objetos, la clase `Mascota` reúne los datos y las acciones. Cada objeto conserva sus propios atributos, por lo que `mascota1` y `mascota2` usan los mismos métodos sin confundir su información. También se aplica la abstracción, porque la clase incluye solo lo que el sistema necesita de una mascota real.

La POO requirió más estructura inicial, con una clase y dos archivos. A cambio, agregar otra mascota solo requiere crear otro objeto, y un cambio en su comportamiento se hace en un solo lugar. Por eso, la Programación Tradicional resulta práctica para programas cortos, mientras que la POO facilita organizar, reutilizar y ampliar sistemas más grandes.
