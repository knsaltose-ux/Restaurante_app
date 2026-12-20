# -*- coding: utf-8 -*-
"""
Clase Restaurante: gestiona los productos y clientes registrados en el sistema
"""

# Importamos las clases desde los módulos correspondientes
from modelos.producto import Producto
from modelos.clientes import Cliente

class Restaurante:
    # Constructor: inicializa las listas de productos y clientes
    def __init__(self, nombre_restaurante):
        self.nombre = nombre_restaurante
        self.productos = []  # Almacena todos los productos disponibles
        self.clientes = []   # Almacena todos los clientes registrados
    
    # ==== Gestión de Productos ====
    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.productos.append(producto)
            return f" Producto '{producto.nombre}' agregado correctamente."
        return " Error: el objeto no es de tipo Producto."
    
    def mostrar_menu(self):
        if not self.productos:
            return " El menú aún no tiene productos registrados."
        
        texto = f"\n===== MENÚ DE {self.nombre.upper()} =====\n"
        for prod in self.productos:
            texto += str(prod) + "\n"
        return texto
    
    # ==== Gestión de Clientes ====
    def registrar_cliente(self, cliente):
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)
            return f" Cliente '{cliente.nombre}' registrado correctamente."
        return " Error: el objeto no es de tipo Cliente."
    
    def mostrar_clientes(self):
        if not self.clientes:
            return "👤 No hay clientes registrados en el sistema."
        
        texto = f"\n===== 👤 CLIENTES DE {self.nombre.upper()} =====\n"
        for cli in self.clientes:
            texto += str(cli) + "\n"
        return texto