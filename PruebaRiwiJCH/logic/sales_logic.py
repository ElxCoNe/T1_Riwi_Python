from data.sales import sales
from data.products import products
from utils.validation import validate_number
from utils.colors import green, reset, red
from logic.inventory_logic import find_product

#This fuction ask for the quantity of sales to enter. After that, does a for with that quantity and ask for the product's information to append in my sales products. After that, controls that can't sell more than the stock and when it correct, minus the stock
def register_sale():

    quantity_sells = validate_number("Ingrese la cantidad de ventas que desea registrar: ", int)
    for i in range(quantity_sells):
        print(f"\nIngrese la siguiente información de la venta #{i+1}")
        search_title = input("\nIngrese exactamente el título del producto: ").strip().lower()
        search_autor = input("Ingrese exactamente el autor del producto: ").strip().lower()
        product = find_product(search_title, search_autor)

        if not product:
            print(f"{red}El producto con el titulo {search_title} y el autor {search_autor} no se encuentra registrado, por favor verificar{reset}")
            return
        
        client = input("\nIngrese el nombre del cliente: ").strip().lower()
        
        quantity = validate_number("Ingrese la cantidad del producto vendido: ", int)
        if quantity > product["stock"]:
            print(f"{red}La cantidad de la venta es mayor al stock que se tiene de dicho producto, por favor revisar{reset}")
            return

        product["stock"] -= quantity
        date = input("Ingrese la fecha de la venta: ")
        discount = input("Aplica el descuento?(si/no): ").strip().lower()
        
        sale = {"client":client, "product":search_title, "author":search_autor, "quantity":quantity, "date":date,"unit_price":product["price"], "discount":discount}
        sales.append(sale)

        print(f"{green}La venta {i+1} ha sido añadida exitosamente!{reset}")
