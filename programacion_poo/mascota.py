# ============================================================
# Archivo mascota.py
# Contiene la definición de la clase Mascota.
# ============================================================

class Mascota:
    """Clase que representa a una mascota."""

    def __init__(self, nombre, especie, edad):
        """Constructor: inicializa los atributos del objeto."""
        self.nombre = nombre      # Atributo: nombre de la mascota
        self.especie = especie    # Atributo: especie (perro, gato, etc.)
        self.edad = edad          # Atributo: edad en años

    def mostrar_informacion(self):
        """Método que muestra la información de la mascota."""
        print("\n=== INFORMACIÓN DE LA MASCOTA ===")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Método que muestra el sonido según la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau guau!",
            "gato": "¡Miau!",
            "pájaro": "¡Pío pío!",
            "pajaro": "¡Pío pío!",
            "vaca": "¡Muuu!",
        }
        # Si la especie no está en el diccionario, se muestra un sonido genérico
        sonido = sonidos.get(self.especie.lower(), "...hace un sonido")
        print(f"{self.nombre} dice: {sonido}")