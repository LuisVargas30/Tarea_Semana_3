# ============================================================
# Sistema de gestión de mascotas - Programación Tradicional
# ============================================================

def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Se valida que la edad sea un número entero positivo
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ")
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("Error: la edad debe ser un número entero. Intente de nuevo.")

    # La función devuelve los tres datos como variables independientes
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información de la mascota."""
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=================================")


# Punto de inicio del programa
if __name__ == "__main__":
    # Se registran los datos y se guardan en variables
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Se muestran los datos registrados
    mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)