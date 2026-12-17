"""
Programa 1: Sistema de gestión de mascotas (Programación Tradicional).

Enfoque procedimental usando únicamente variables y funciones,
sin utilizar clases ni objetos personalizados.
"""


def solicitar_texto(mensaje: str) -> str:
    """Solicita un texto no vacío al usuario."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: Este campo no puede estar vacío. Intente nuevamente.")


def solicitar_edad(mensaje: str) -> int:
    """Solicita una edad válida (número entero mayor o igual a 0)."""
    while True:
        entrada = input(mensaje).strip()
        try:
            edad = int(entrada)
            if edad >= 0:
                return edad
            print("Error: La edad no puede ser negativa.")
        except ValueError:
            print("Error: Ingrese un número entero válido para la edad.")


def registrar_mascota() -> dict:
    """Solicita por teclado los datos de una mascota y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = solicitar_texto("Ingrese el nombre de la mascota: ")
    especie = solicitar_texto("Ingrese la especie (ej. Perro, Gato): ")
    edad = solicitar_edad("Ingrese la edad (en años): ")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_mascota(mascota: dict) -> None:
    """Muestra en consola la información registrada de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} año(s)")
    print("---------------------------------")


def main() -> None:
    """Función principal del programa tradicional."""
    mascota = registrar_mascota()
    mostrar_mascota(mascota)


if __name__ == "__main__":
    main()
