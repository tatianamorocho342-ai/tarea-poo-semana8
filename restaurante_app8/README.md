# Proyecto: Restaurante App

**Estudiante:** Tatiana Morocho

## Descripción
Sistema de gestión para un restaurante desarrollado en Python, aplicando principios de Programación Orientada a Objetos y SOLID.

## Estructura
- `modelos/`: Contiene las clases entidad (Producto, Bebida, Cliente).
- `servicios/`: Contiene la lógica de negocio (Restaurante).
- `main.py`: Interfaz de consola.

## Principios Aplicados
- **SRP:** Cada clase tiene una única responsabilidad definida.
- **OCP:** Se añadió `Bebida` como extensión de `Producto` sin alterar la clase `Restaurante`.
- **LSP:** `Bebida` sustituye a `Producto` en la lista de productos sin causar errores.

## Instrucciones de ejecución
1. Asegúrate de tener Python instalado.
2. Ejecuta el archivo principal: `python main.py`

## Reflexión
El diseño modular es fundamental para mantener proyectos escalables y fáciles de depurar, permitiendo que cambios futuros no rompan la lógica existente.