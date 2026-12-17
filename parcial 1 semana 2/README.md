# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

Esta carpeta contiene la actividad correspondiente a la **Tarea Semana 3** de la asignatura **Programación Orientada a Objetos (POO)**. Su objetivo es comparar de forma práctica dos paradigmas para resolver el mismo problema: un sistema básico de gestión de mascotas que maneja **nombre**, **especie** y **edad**.

## Estructura de la carpeta

```text
parcial 1 semana 2/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

---

## 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)

Resuelve el problema mediante un enfoque procedimental usando únicamente **variables y funciones**, sin definir clases ni instanciar objetos.

- **`solicitar_texto(mensaje)` y `solicitar_edad(mensaje)`**: validan los datos ingresados por teclado (texto no vacío y edad entera mayor o igual a `0`).
- **`registrar_mascota()`**: solicita al usuario el nombre, la especie y la edad, y los devuelve agrupados en un diccionario.
- **`mostrar_mascota(mascota)`**: imprime en consola la información registrada de forma organizada.
- **`main()`**: coordina el flujo principal del programa.

### Ejecución

```bash
cd programacion_tradicional
python tradicional.py
```

---

## 2. Programación Orientada a Objetos (`programacion_poo/`)

Resuelve el problema modelando una mascota como una entidad con estado y comportamiento propios, aplicando conceptos de **clase**, **objeto**, **atributos**, **métodos** y **abstracción**.

- **`mascota.py`**:
  - Define la clase `Mascota`.
  - **Atributos**: `nombre`, `especie` y `edad` (inicializados en `__init__`).
  - **Métodos**:
    - `mostrar_informacion()`: muestra los datos de la mascota de forma organizada.
    - `hacer_sonido()`: emite un sonido característico según la especie.
- **`main.py`**:
  - Importa la clase `Mascota`.
  - Instancia dos objetos (`mascota1` y `mascota2`).
  - Ejecuta los métodos `mostrar_informacion()` y `hacer_sonido()` sobre cada objeto.

### Ejecución

```bash
cd programacion_poo
python main.py
```

---

## 3. Comparación entre ambos enfoques

| Aspecto | Programación Tradicional | Programación Orientada a Objetos (POO) |
| :--- | :--- | :--- |
| **Unidad principal** | Funciones y estructuras de datos independientes (como diccionarios). | Clases y objetos que agrupan datos y comportamiento. |
| **Gestión de la información** | Los datos se pasan como argumentos entre funciones. | Los datos viven dentro de cada objeto como atributos (`self.nombre`, `self.especie`, `self.edad`). |
| **Comportamiento** | Operaciones separadas de los datos. | Métodos definidos dentro de la clase (`mostrar_informacion()`, `hacer_sonido()`). |
| **Organización** | Todo en un solo archivo secuencial (`tradicional.py`). | Separación modular por responsabilidades (`mascota.py` y `main.py`). |
| **Escalabilidad** | Al crecer el sistema, mantener múltiples entidades y funciones se vuelve más complejo. | Facilita crear múltiples instancias y extender comportamientos sin duplicar lógica. |
