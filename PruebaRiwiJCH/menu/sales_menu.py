from utils.validation import validate_number
from logic.sales_logic import register_sale

#sales menu with its options
def sales_menu():
    while True:
        print("\n=== MENÚ VENTAS ===")
        print("1. Registrar venta de producto")
        print("2. Volver al menú principal")

        option = validate_number("Selecciona una opción: ", int)

        match option:
            case 1:
                register_sale()
            case 2:
                print("Volviendo al menú principal...")
                break
            case _:
                print("No existe la opción, por favor volver a ingresarla")   