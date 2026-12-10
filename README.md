# Sistema de Gestión de Mascotas

Estudiante: Luis David Vargas Cornejo.

## Descripción de los programas

Este repositorio contiene dos programas en Python que resuelven el mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
Usa solo variables y funciones, sin clases ni objetos.
- `registrar_mascota()`: pide por teclado el nombre, la especie y la edad, y valida que la edad sea un número.
- `mostrar_mascota()`: muestra los datos registrados de forma organizada.

Para ejecutarlo:
```bash
cd programacion_tradicional
python tradicional.py
```

### 2. Programación Orientada a Objetos (`programacion_poo/`)
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea dos objetos de la clase `Mascota` y ejecuta sus métodos.

Para ejecutarlo:
```bash
cd programacion_poo
python main.py
```

## Reflexión: diferencias entre Programación Tradicional y POO

En la **programación tradicional**, los datos (variables) y las acciones (funciones) están separados: las funciones reciben los datos como parámetros y los procesan. Para registrar una mascota más, tendría que crear nuevas variables (por ejemplo `nombre2`, `especie2`, `edad2`), y el código se vuelve repetitivo y difícil de mantener a medida que crece el programa.

En la **Programación Orientada a Objetos**, los datos y los comportamientos se agrupan dentro de una misma unidad: la clase. La clase `Mascota` funciona como un molde, y a partir de ella se pueden crear tantos objetos como se necesite, cada uno con sus propios atributos. Esto aplica la **abstracción**, porque solo se representan las características y acciones importantes de una mascota.

| Aspecto | Programación Tradicional | Programación Orientada a Objetos |
|---|---|---|
| Organización | Variables y funciones separadas | Atributos y métodos agrupados en una clase |
| Reutilización | Hay que repetir variables para cada mascota | Se crean varios objetos a partir de la misma clase |
| Mantenimiento | Más difícil cuando el programa crece | Más fácil de ampliar y modificar |
| Estructura | Un solo archivo | Separado en módulos (`main.py` y `mascota.py`) |

En conclusión, la programación tradicional sirve para problemas pequeños y sencillos, mientras que la POO permite construir programas mejor organizados, reutilizables y más fáciles de ampliar.