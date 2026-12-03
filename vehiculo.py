class Vehiculo:
    """Representa un vehículo del mundo real con atributos básicos y acciones."""

    def __init__(self, marca: str, modelo: str, anio: int, combustible_litros: float):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.combustible_litros = combustible_litros
        self.encendido = False

    def encender(self) -> str:
        """Enciende el vehículo si tiene combustible disponible."""
        if self.combustible_litros > 0:
            self.encendido = True
            return f"El {self.marca} {self.modelo} ({self.anio}) se ha encendido."
        return f"No se puede encender el {self.marca} {self.modelo}: sin combustible."

    def cargar_combustible(self, litros: float) -> str:
        """Añade litros de combustible al tanque."""
        if litros <= 0:
            return "Ingrese una cantidad válida de litros para cargar."
        self.combustible_litros += litros
        return (
            f"Se cargaron {litros:.1f} L al {self.marca} {self.modelo}. "
            f"Combustible actual: {self.combustible_litros:.1f} L."
        )

    def mostrar_estado(self) -> str:
        """Devuelve un resumen del estado actual del vehículo."""
        estado_motor = "Encendido" if self.encendido else "Apagado"
        return (
            f"Vehículo: {self.marca} {self.modelo} | Año: {self.anio} | "
            f"Combustible: {self.combustible_litros:.1f} L | Estado: {estado_motor}"
        )


if __name__ == "__main__":
    # Creación de dos objetos distintos a partir de la clase Vehiculo
    auto_1 = Vehiculo("Toyota", "Corolla", 2022, 12.5)
    auto_2 = Vehiculo("Chevrolet", "Captiva", 2024, 0.0)

    print("--- ESTADO INICIAL ---")
    print(auto_1.mostrar_estado())
    print(auto_2.mostrar_estado())

    print("\n--- PRUEBA DE MÉTODOS ---")
    print(auto_1.encender())
    print(auto_1.cargar_combustible(10.0))
    print(auto_2.encender())
    print(auto_2.cargar_combustible(25.0))
    print(auto_2.encender())

    print("\n--- ESTADO FINAL ---")
    print(auto_1.mostrar_estado())
    print(auto_2.mostrar_estado())