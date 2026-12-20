# Sistema de Gestión de Restaurante

## Autor
Karina Natividad Saltos Estrada

## Descripción
Aplicación desarrollada en Python con Programación Orientada a Objetos para gestionar el menú, clientes y pedidos de un restaurante.
Permite agregar productos, registrar clientes y realizar pedidos de forma organizada.

## Estructura del Proyecto

- **main.py** — Archivo principal para ejecutar el programa
- **modelos/producto.py** — Clase Producto con nombre, precio y categoría
- **modelos/cliente.py** — Clase Cliente con nombre y número de mesa
- **servicios/restaurante.py** — Clase Restaurante que gestiona productos, clientes y pedidos

## Cómo usar
Ejecuta el archivo principal con el comando:
`python main.py`

## Funcionalidades
- Agregar productos al menú
- Registrar clientes
- Realizar pedidos
- Mostrar historial de pedidos

## Importancia de la Modularización
Organizar el código en módulos y carpetas ayuda a que el proyecto sea más claro y fácil de entender. 
Al separar las responsabilidades —los modelos con sus atributos y métodos por un lado, y los servicios con la lógica de gestión por otro
el código se vuelve más fácil de mantener, modificar y reutilizar. Si necesito cambiar algo de un producto, solo reviso el archivo
 correspondiente sin afectar el resto del sistema. Esto es fundamental en el desarrollo de software.