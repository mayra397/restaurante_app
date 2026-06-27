from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante()

# Crear productos
producto1 = Producto("Hamburguesa", 5.50, 20, True)
producto2 = Producto("Jugo Natural", 2.00, 30, True)

# Crear clientes
cliente1 = Cliente("Maria Lopez", 21, "maria@gmail.com", True)
cliente2 = Cliente("Carlos Perez", 25, "carlos@gmail.com", False)

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
restaurante.mostrar_productos()
restaurante.mostrar_clientes()