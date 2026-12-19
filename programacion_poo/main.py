# Sistema de gestión de mascotas - Programación Orientada a Objetos
# Archivo principal: crea los objetos y ejecuta sus métodos.

from mascota import Mascota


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


def registrar_mascota(numero):
    """Pide los datos por teclado y devuelve un objeto Mascota."""
    print(f"\n--- Registro de la mascota {numero} ---")
    nombre = pedir_texto("Nombre: ")
    especie = pedir_texto("Especie: ")
    edad = pedir_edad()
    return Mascota(nombre, especie, edad)


# Se crean dos objetos distintos a partir de la misma clase.
mascota1 = registrar_mascota(1)
mascota2 = registrar_mascota(2)

# Cada objeto ejecuta los métodos usando sus propios atributos.
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
