# Sistema de gestión de mascotas - Programación Tradicional
# La solución usa solo variables y funciones, sin definir clases ni objetos.


def pedir_texto(mensaje):
    """Solicita un texto por teclado y no permite dejarlo vacío."""
    texto = input(mensaje).strip()
    while texto == "":
        print("Este dato es obligatorio.")
        texto = input(mensaje).strip()
    return texto


def pedir_edad():
    """Solicita la edad hasta que se ingrese un número entero válido."""
    while True:
        try:
            edad = int(input("Edad (años): "))
            if edad >= 0:
                return edad
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Ingrese la edad con un número entero.")


def registrar_mascota():
    """Pide los datos de la mascota y los devuelve por separado."""
    print("--- Registro de mascota ---")
    nombre = pedir_texto("Nombre: ")
    especie = pedir_texto("Especie: ")
    edad = pedir_edad()
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra los datos, que deben recibirse como parámetros."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")


# Programa principal: los datos se guardan en variables independientes
# y se pasan de una función a otra.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
