"""
Programa 2: Sistema de gestión de mascotas (Programación Orientada a Objetos).

Crea objetos de la clase Mascota y ejecuta sus métodos definidos.
"""

from mascota import Mascota


def main() -> None:
    """Función principal que instancia objetos Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    mascotas = [mascota1, mascota2]

    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()
