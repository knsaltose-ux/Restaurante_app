# -*- coding: utf-8 -*-
"""
Archivo principal: punto de arranque del programa
Crea objetos, utiliza los servicios y muestra información en consola
"""

# Importamos las clases necesarias
from modelos.producto import Producto
from modelos.clientes import Cliente
from servicios.restaurante import Restaurante

# ===== INICIO DEL PROGRAMA =====
if __name__ == "__main__":
    print("=" * 50)
    print("🍽️  SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("=" * 50)
    
    # 1. Creamos la instancia del restaurante (servicio principal)
    mi_restaurante = Restaurante("Delicioso Hogar")
    print(f"\n Restaurante '{mi_restaurante.nombre}' creado con éxito.\n")
    
    # 2. Creamos productos y los agregamos al restaurante
    print("--- Agregando productos al menú ---")
    plato1 = Producto("Bandeja Paisa", 12.50, "Plato principal")
    bebida1 = Producto("Jugo de Naranja", 2.50, "Bebida")
    postre1 = Producto("Helado de Vainilla", 3.75, "Postre")
    
    print(mi_restaurante.agregar_producto(plato1))
    print(mi_restaurante.agregar_producto(bebida1))
    print(mi_restaurante.agregar_producto(postre1))
    
    # Mostramos el menú completo
    print(mi_restaurante.mostrar_menu())
    
    # 3. Creamos clientes y los registramos en el restaurante
    print("\n--- Registrando clientes ---")
    cliente1 = Cliente("Karina Saltos", "0987654321", "karina@email.com")
    cliente2 = Cliente("Luis Pérez", "0912345678")
    
    print(mi_restaurante.registrar_cliente(cliente1))
    print(mi_restaurante.registrar_cliente(cliente2))
    
    # Mostramos todos los clientes
    print(mi_restaurante.mostrar_clientes())
    
    # 4. Registramos un pedido para un cliente y mostramos su historial
    print("\n--- Registrando pedido ---")
    cliente1.registrar_pedido("Bandeja Paisa + Jugo", 15.00)
    print(cliente1.mostrar_historial())
    
    print("\n" + "=" * 50)
    print("✅ Programa ejecutado con éxito.")
    print("=" * 50)