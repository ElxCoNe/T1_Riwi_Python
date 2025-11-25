from utils.validation import validate_number
from menu.inventory_menu import inventory_menu
from menu.sales_menu import sales_menu
from menu.reports_menu import reports_menu


#Principal menu, here, it controls all the rest menus, 1.inventory, 2.sells, 3.Reports
def main_menu():

    while True:
        print("Bienvedi@ a nuestro  Sistema Integral de Gestión de Inventario y Ventas con Reportes Dinámicos")
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Gestión del inventario")
        print("2. Registro de ventas ")
        print("3. Reportes")
        print("4. Salir")
        #Valid the option with my function validate_number
        option = validate_number("Ingrese la opción a elegir: ", int)
        
        #Match with the menus
        match option:
            case 1:
                inventory_menu()
            case 2:
                sales_menu()
            case 3:
                reports_menu()
            case 4:
                print("Saliendo...")
                break
            case _:
                print("No existe la opción, por favor volver a ingresarla")
