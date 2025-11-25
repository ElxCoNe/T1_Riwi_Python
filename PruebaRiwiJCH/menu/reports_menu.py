from utils.validation import validate_number
from logic.reports_logic import top_products,sale_author

#report menu with it options
def reports_menu():
    while True:
        print("\n=== MENÚ REPORTES ===")
        print("1. Mostrar el top 3 de productos más vendidos")
        print("2. Generar reporte de ventas totales agrupado por autor")
        print("3. Calcular ingreso neto y bruto (con y sin descuento)")
        print("4. Volver al menú principal")

        option = validate_number("Selecciona una opción: ", int)

        match option:
            case 1:
                top_products()
            case 2:
                sale_author()
            case 3:
                ...
            case 4:
                print("Volviendo al menú principal...")
                break               
            case _:
                print("No existe la opción, por favor volver a ingresarla")   