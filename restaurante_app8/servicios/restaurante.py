from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos: List[Producto] = []
        self.clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        if any(p.codigo == producto.codigo for p in self.productos):
            return False
        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        if any(c.identificacion == cliente.identificacion for c in self.clientes):
            return False
        self.clientes.append(cliente)
        return True

    def listar_productos(self) -> None:
        for p in self.productos:
            p.mostrar_informacion()

    def listar_clientes(self) -> None:
        for c in self.clientes:
            c.mostrar_informacion()