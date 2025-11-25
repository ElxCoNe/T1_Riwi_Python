from data.products import products
from utils.colors import green, reset, red
from utils.validation import validate_number


#This fuction ask for the quantity of products to enter. After that, does a for with that quantity and ask for the product's information to append in my list products
def register_product():
    quantity_products = validate_number("Ingrese la cantidad de productos que desea ingresar: ", int)
    for i in range(quantity_products):
        print(f"\nIngrese la siguiente información para el producto {i+1}")
        title = input("\nIngrese el título del producto: ").strip().lower()
        autor = input("Ingrese el nombre del autor: ").strip().lower()
        category = input("Ingrese la categoría: ").strip().lower()
        price = validate_number("Ingrese el precio: ", float)
        stock = validate_number("Ingrese la cantida de stock que tendra el producto: ", float)

        product = {"title":title, "autor":autor, "category":category, "price":price, "stock":stock}
        products.append(product)
        print(f"{green}El producto {i+1} ha sido añadido exitosamente!{reset}")



#This fuction list all the prodcts
def list_products():
    print("")
    for product in products:
        print(f"Título: {product["title"]} | Autor: {product["autor"]} | Categoría: {product["category"]} | Precio:{product["price"]} | Stock: {product["stock"]} ")


#Search a specific product with the title and the author. If the product does not exist, it do an early return. If the product exist print the information
def search_product():
    search_title = input("\nIngrese exactamente el título del producto a buscar: ").strip().lower()
    search_autor = input("Ingrese exactamente el autor del producto a buscar: ").strip().lower()
    product = find_product(search_title, search_autor)

    if not product:
        print(f"{red}El producto con el titulo {search_title} y el autor {search_autor} no se encuentra registrado, por favor verificar{reset}")
        return
    
    print(f"{green}\nProducto encontrado con exito: {reset}")
    print(f"Titulo: {product["title"]} | Autor: {product["autor"]} | Categoria: {product["category"]} | Precio: {product["price"]} | Stock: {product["stock"]}")


#Update the product, first ask for title and author to search. Then, a menu for the necesity to update. With the choice update that information
def update_product():
    search_title = input("\nIngrese extactamente el título del producto a actualizar: ")
    search_autor = input("Ingrese extactamente el autor del producto a actualizar: ")
    product = find_product(search_title, search_autor)

    if not product:
        print(f"{red}El producto con el titulo {search_title} y el autor {search_autor} no se encuentra registrado, por favor verificar{reset}")
        return   

    print("\n1. Actualizar título")
    print("2. Actualizar el nombre del autor")
    print("3. Actualizar la categoría")
    print("4. Actualizar el precio:")
    print("5. Actualizar el stock:")

    option = validate_number(f"\nIngresa la opción de actualización para {product["title"]}: ", int)
    while True:
        match option:

            case 1:
                new_title = input("Ingresa el nuevo título: ")
                product["title"] = new_title
                print(f"{green}Nuevo título: {new_title} asignado con exito{reset}")
                return

            case 2:
                new_autor = input("Ingresa el nuevo nombre de autor: ")
                product["autor"] = new_autor
                print(f"{green}Nuevo nombre de autor: {new_autor} asignado con exito{reset}")
                return

            case 3:
                new_category = input("Ingresa la nueva categoria del producto: ")
                product["category"] = new_category
                print(f"{green}Nueva categoria: {new_category} asignado con exito{reset}") 
                return
            case 4:
                new_price = validate_number("Ingresa el nuevo precio del producto: ", float)
                product["price"] = new_price
                print(f"{green}Nueva precio: {new_price} asignado con exito{reset}") 
                return
            case 5:
                new_stock = validate_number("Ingresa el nuevo precio del producto: ", int)
                product["stock"] = new_stock
                print(f"{green}Nuevo stock: {new_stock} asignado con exito{reset}")  
                return
            case _:
                print("Por favor seleccionar una opción valida")

#Search a product to delete
def delete_product():
    search_title = input("\nIngrese extactamente el título del producto a eliminar: ")
    search_autor = input("Ingrese extactamente el autor del producto a eliminar: ")
    product = find_product(search_title, search_autor)

    if not product:
        print(f"{red}El producto con el titulo {search_title} y el autor {search_autor} no se encuentra registrado, por favor verificar{reset}")
        return
    
    products.remove(product)
    print(f"{green}Producto eliminado con exito!{reset}")



#That function helps me to find if the product with the title and author exits, it returns the dict, if not return None
def find_product(title, autor):
    for product in products:
        if title == product["title"] and autor == product["autor"]:
            return product
    return None
