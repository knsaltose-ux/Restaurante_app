# -*- coding: utf-8 -*-
"""
Clase Cliente: representa una persona que realiza pedidos en el restaurante
"""

class Cliente:
    # Constructor: inicializa los datos del cliente
    def __init__(self, nombre, telefono, correo=""):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.historial_pedidos = []  # Lista para almacenar los pedidos realizados
    
    # Método para registrar un pedido en el historial del cliente
    def registrar_pedido(self, nombre_pedido, total):
        self.historial_pedidos.append({
            "pedido": nombre_pedido,
            "total": total
        })
    
    # Método para mostrar el historial de pedidos del cliente
    def mostrar_historial(self):
        if not self.historial_pedidos:
            return f" {self.nombre} aún no ha realizado pedidos."
        
        texto = f"\n Historial de pedidos de {self.nombre}:\n"
        for i, pedido in enumerate(self.historial_pedidos, 1):
            texto += f"  {i}. {pedido['pedido']} — Total: ${pedido['total']:.2f}\n"
        return texto
    
    # Método especial __str__: devuelve los datos del cliente como texto
    def __str__(self):
        return f"👤 Cliente: {self.nombre} | Teléfono: {self.telefono} | Correo: {self.correo}"