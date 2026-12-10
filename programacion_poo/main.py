# ============================================================
# Archivo main.py
# Programa principal: crea objetos de la clase Mascota
# ============================================================

# Se importa la clase Mascota desde el archivo mascota.py
from mascota import Mascota


def main():
    # Creación de objetos (instancias) de la clase Mascota
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Lista con los objetos creados para recorrerlos
    mascotas = [mascota1, mascota2]

    # Se ejecutan los métodos de cada objeto
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


# Punto de inicio del programa
if __name__ == "__main__":
    main()