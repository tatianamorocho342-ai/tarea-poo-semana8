from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante()
    
    while True:
        print("\n========================================")
        print("        SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("6. Salir")
        print("----------------------------------------")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cod = input("Código: ")
            nom = input("Nombre: ")
            cat = input("Categoría: ")
            pre = float(input("Precio: "))
            producto = Producto(cod, nom, cat, pre)
            if restaurante.registrar_producto(producto):
                print("Producto registrado correctamente.")
            else:
                print("Error: El código ya existe.")

        elif opcion == "2":
            cod = input("Código: ")
            nom = input("Nombre: ")
            cat = input("Categoría: ")
            pre = float(input("Precio: "))
            tam = input("Tamaño/Envase: ")
            bebida = Bebida(cod, nom, cat, pre, tam)
            if restaurante.registrar_producto(bebida):
                print("Bebida registrada correctamente.")
            else:
                print("Error: El código ya existe.")

        elif opcion == "3":
            ide = input("Identificación: ")
            nom = input("Nombre: ")
            cor = input("Correo: ")
            cliente = Cliente(ide, nom, cor)
            if restaurante.registrar_cliente(cliente):
                print("Cliente registrado correctamente.")
            else:
                print("Error: La identificación ya existe.")

        elif opcion == "4":
            print("\n--- Productos registrados ---")
            restaurante.listar_productos()
            input("\nPresiona Enter para continuar...") 

        elif opcion == "5":
            print("\n--- Clientes registrados ---")
            restaurante.listar_clientes()
            input("\nPresiona Enter para continuar...")

        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    main()