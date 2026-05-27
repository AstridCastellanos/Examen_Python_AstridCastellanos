import time
from operations import *
from more_operations import sub_menu
from utils.helpers import *


#Tupla de opciones para el menú
items_main_menu = (
    "1. Crear cuenta",
    "2. Consignar dinero a una cuenta",
    "3. Otras operaciones",
    "0. Salir"
)


def main():
    while True:
        opt = menu(items_main_menu, "================  A C M E  ================")

        match opt:
            case "1":
                new_account()
            case "2":
                new_deposit()
            case "3":
                sub_menu()
            case "0":
                clean_screen()
                print("Gracias por su preferencia!")
                time.sleep(2)
                clean_screen()
                break
            case _:
                print("\nOpción no válida")
                input("Presione una tecla para continuar...")
                
                
main()