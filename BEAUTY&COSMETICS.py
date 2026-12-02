# BEAUTY AND COSMETICS

# Diccionarios para almacenar la informacion
productos = {}
categorias = []
inventario = {}

def menuCosmeticos():
    print("Bienvenido a Beauty and Cosmetics")
    print("\nSelecciona una opción:")
    print("1. Agregar producto")
    print("2. Ver precio del producto")
    print("3. Eliminar producto")
    print("4. Buscar categoría")
    print("5. Agregar categoría")
    print("6. Eliminar categoría")
    print("7. Ver inventario")
    print("8. Agregar al inventario")
    print("9. Eliminar del inventario")
    print("10. Listar productos")
    print("11. Salir del programa Beauty and cosmetics")

def agregarProducto():
    nombre = input("Nombre del producto: ").lower()

    if nombre in productos:
        print("El producto ya existe.")
    else:
        try:
            precio = float(input("Precio del producto: $"))
            productos[nombre] = precio
            print("Producto agregado correctamente.")
        except ValueError:
            print("Error: Ingresa un precio valido.")


def verPrecio():
    nombre = input("Nombre del producto: ").lower()

    if nombre in productos:
        print("El precio es: $", productos[nombre])
    else:
        print("El producto no existe.")


def eliminarProducto():
    nombre = input("Nombre del producto: ").lower()

    if nombre in productos:
        del productos[nombre]
        print("Producto eliminado correctamente.")
    else:
        print("El producto no existe.")


def buscarCategoria():
    categoria = input("Nombre de la categoria: ").lower()

    if categoria in categorias:
        print("La categoria existe.")
    else:
        print("La categoria no existe.")


def agregarCategoria():
    categoria = input("Nombre de la categoria: ").lower()

    if categoria not in categorias:
        categorias.append(categoria)
        print("Categoria agregada correctamente.")
    else:
        print("La categoria ya existe.")


def eliminarCategoria():
    categoria = input("Categoria que deseas eliminar: ").lower()

    if categoria in categorias:
        categorias.remove(categoria)
        print("Categoria eliminada correctamente.")
    else:
        print("La categoria no existe.")


def verInventario():
    print("\n===== INVENTARIO =====")

    if inventario:
        for producto, cantidad in inventario.items():
            print(producto, "- Cantidad:", cantidad)
    else:
        print("El inventario esta vacio.")


def agregarInventario():
    nombre = input("Nombre del producto: ").lower()

    if nombre in productos:
        try:
            cantidad = int(input("Cantidad que deseas agregar: "))

            if cantidad > 0:
                inventario[nombre] = inventario.get(nombre, 0) + cantidad
                print("Producto agregado al inventario.")
            else:
                print("La cantidad debe ser mayor que cero.")
        except ValueError:
            print("Ingresa una cantidad valida.")
    else:
        print("Primero debes registrar el producto.")


def eliminarInventario():
    nombre = input("Nombre del producto: ").lower()

    if nombre in inventario:
        try:
            cantidad = int(input("Cantidad que deseas eliminar: "))

            if cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
            elif cantidad <= inventario[nombre]:
                inventario[nombre] -= cantidad

                if inventario[nombre] == 0:
                    del inventario[nombre]

                print("Cantidad eliminada correctamente.")
            else:
                print("No hay suficientes productos en inventario.")
        except ValueError:
            print("Ingresa una cantidad valida.")
    else:
        print("El producto no esta en el inventario.")

def Listarproducto():
    print("\n===== LISTA PRODUCTOS =====")

    if productos:
        for producto, precio in productos.items():
            print(producto, "- Precio: $", precio)
    else:
        print("El inventario esta vacio.")


# PROGRAMA PRINCIPAL

while True:
    menuCosmeticos()
    try:
        opcion = int(input("\nSelecciona una opcion: "))
        if opcion == 1:
            agregarProducto()
        elif opcion == 2:
            verPrecio()
        elif opcion == 3:
            eliminarProducto()
        elif opcion == 4:
            buscarCategoria()
        elif opcion == 5:
            agregarCategoria()
        elif opcion == 6:
            eliminarCategoria()
        elif opcion == 7:
            verInventario()
        elif opcion == 8:
            agregarInventario()
        elif opcion == 9:
            eliminarInventario()
        elif opcion == 10:
             Listarproducto()

        elif opcion == 11:
            print("Gracias por visitar Beauty and Cosmetics.")
            break
        else:
            print("Opcion no valida. Selecciona del 1 al 10.")
    except ValueError:
        print("Error: Debes ingresar un numero.")