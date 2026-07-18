from .producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str):
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano = tamano

    def mostrar_informacion(self) -> None:
        print(f"[{self.codigo}] {self.nombre} (Bebida - {self.tamano}) | Precio: ${self.precio:.2f}")