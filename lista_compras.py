import numpy as np
import pandas as pd
from colorama import Fore, init

init(autoreset=True)
productos_guardados = []

def registrar_producto():
    nombre_producto = input("Nombre del producto: ").strip()
    try:
        cantidad_producto = int(input("Cantidad: "))
        precio_producto = float(input("Precio por unidad: "))
    except ValueError:
        print(Fore.RED + "Escribe una cantidad y un precio validos.")
        return

    if cantidad_producto < 1 or precio_producto < 0:
        print(Fore.RED + "La cantidad debe ser mayor que cero y el precio no puede ser negativo.")
        return

    productos_guardados.append(
        {
            "producto": nombre_producto,
            "cantidad": cantidad_producto,
            "precio": precio_producto,
            "subtotal": cantidad_producto * precio_producto,
        }
    )
    print(Fore.GREEN + "Producto guardado.")

def ver_productos():
    if productos_guardados:
        tabla_productos = pd.DataFrame(productos_guardados)
        print(tabla_productos.to_string(index=False))
    else:
        print(Fore.YELLOW + "Todavia no hay productos guardados.")

def ver_total():
    if productos_guardados:
        lista_subtotales = []
        for producto_guardado in productos_guardados:
            lista_subtotales.append(producto_guardado["subtotal"])
        total_compra = np.sum(lista_subtotales)
        print(Fore.CYAN + f"Total de la compra: {total_compra:.2f}")
    else:
        print(Fore.YELLOW + "Primero agrega un producto.")

while True:
    print(Fore.YELLOW + "\n=== Mi lista de compras ===")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Ver total")
    print("4. Salir")
    opcion_menu = input("Elige una opcion: ").strip()

    if opcion_menu == "1":
        registrar_producto()
    elif opcion_menu == "2":
        ver_productos()
    elif opcion_menu == "3":
        ver_total()
    elif opcion_menu == "4":
        print(Fore.GREEN + "Hasta luego.")
        break
    else:
        print(Fore.RED + "Opcion no valida.")