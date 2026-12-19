# Definición de la clase Mascota - Programación Orientada a Objetos


class Mascota:
    """Representa una mascota.

    Abstracción: de una mascota real solo se toman los datos y las acciones
    que el sistema necesita (nombre, especie, edad, mostrarse y hacer sonido).
    """

    def __init__(self, nombre, especie, edad):
        # Atributos: cada objeto guarda sus propios valores.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de la mascota de forma organizada."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra el sonido de la mascota según su especie."""
        especie = self.especie.lower()
        if especie in ("perro", "perra"):
            print(f"{self.nombre} dice: ¡Guau!")
        elif especie in ("gato", "gata"):
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido propio de su especie.")
