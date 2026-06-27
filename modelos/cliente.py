class Cliente:
    """Representa un cliente del restaurante."""

    def __init__(self, nombre: str, edad: int, correo: str, vip: bool):
        self.nombre = nombre
        self.edad = edad
        self.correo = correo
        self.vip = vip

    def __str__(self):
        return (f"Cliente: {self.nombre} | Edad: {self.edad} | "
                f"Correo: {self.correo} | VIP: {self.vip}")