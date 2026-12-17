"""
Módulo que define la clase Mascota aplicando Programación Orientada a Objetos.
"""


class Mascota:
    """
    Representa una mascota mediante abstracción de sus datos y comportamientos.

    Atributos:
        nombre (str): Nombre de la mascota.
        especie (str): Especie a la que pertenece (ej. Perro, Gato).
        edad (int): Edad de la mascota en años.
    """

    _SONIDOS_POR_ESPECIE = {
        "perro": "¡Guau, guau!",
        "gato": "¡Miau!",
        "ave": "¡Pío, pío!",
        "pajaro": "¡Pío, pío!",
        "pájaro": "¡Pío, pío!",
        "vaca": "¡Muuu!",
        "pato": "¡Cuac, cuac!",
    }

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los atributos de la mascota de forma organizada."""
        print("--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print("---------------------------------")

    def hacer_sonido(self) -> None:
        """Emite el sonido característico según la especie de la mascota."""
        sonido = self._SONIDOS_POR_ESPECIE.get(
            self.especie.strip().lower(),
            "*hace un sonido característico*",
        )
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
