from utils.colors import red, reset



#That helps me to validate if the number is positive or it does not a number
def validate_number(message, data_type):
    while True:
        try:
            number = data_type(input(message))
            if number > 0:
                return number
            else:
                print(f"{red}Número ingresado es invalido, debe ser mayor a 0{reset}")
        except ValueError:
            print(f"{red}Número ingresado es invalido, volver a ingresarlo{reset}")

