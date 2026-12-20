""""
Clase Producto: representa un plato, bebida o artículo disponible en el restaurante
"""

class Producto:
    # Constructor: inicializa los atributos del producto
    def __init__(self, nombre, precio, categoria, disponible=True):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria  # Ejemplo: "Plato principal", "Bebida", "Postre"
        self.disponible = disponible
    
    # Método para cambiar el estado de disponibilidad
    def cambiar_disponibilidad(self, estado):
        self.disponible = estado
    
    # Método especial __str__: devuelve la información del producto como texto
    def __str__(self):
        estado = " Disponible" if self.disponible else "❌ No disponible"
        return f"{self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | {estado}"