from utils.validation import validate_number
from logic.inventory_logic import register_product, search_product, update_product, delete_product, list_products


#Inventory menu with its options
def inventory_menu():
    while True:
        print("\n=== MENÚ INVENTARIO ===")
        print("1. Registrar producto")
        print("2. Consultar producto")
        print("3. Listar productos")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Volver al menú principal")

        option = validate_number("Selecciona una opción: ", int)

        match option:
            case 1:
                register_product()
            case 2:
                search_product()
            case 3:
                list_products()
            case 4:
                update_product()
            case 5:
                delete_product()
            case 6:
                print("Volviendo al menú principal...")
                break
            case _:
                print("No existe la opción, por favor volver a ingresarla")   