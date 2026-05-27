from utils.helpers import *
from operations import *

#Poder acceder de forma global a la posición de la cuenta logeada
index = -1

items_sub_menu = (
    "1. Retirar dinero",
    "2. Pagar servicio",
    "3. Mostrar movimientos bancarios",
    "4. Volver al menú principal"
)

items_services_menu = (
    "1. Agua (EMPAGUA)",
    "2. Energía eléctrica (EEGSA)",
    "3. Energía eléctrica (ENERGUATE)",
    "4. Gas",
    "5. Volver al menú anterior"
)

#Iniciar sesión
def session():
    while True:
        tittles(" I N I C I A R  S E S I Ó N ")
        account = input("Ingrese su número de cuenta o (S)alir: ")
        if account.upper() == "S":
            return -1
        
        #Validar si el dato ingresado es numérico
        if validate_number(account, " de cuenta ") == "0":
            continue
        
        #Validar si la cuenta existe
        index = validate_account(int(account))
        if index  >= 0:
            while True:
                tittles(" I N I C I A R  S E S I Ó N ")
                print(f"Ingrese su número de cuenta: {account}")
                passw = input("Ingrese su contraseña o (S)salir: ")
                if passw.upper() == "S":
                    return -1
                if passw != "":
                    accounts = read_file_json(ACCOUNTS_FILE)
                    if passw == accounts[index]["password"]:
                        return index
                    else:
                        print("\nContraseña incorrecta!")
                        input("Presione una tecla para continuar...")
                        continue
                else:
                    print("\nDebe ingresar una contraseña!")
                    input("Presione una tecla para continuar...")
                    continue
        else:
            print("\nCuenta no encontrada!")      
            input("Presione una tecla para continuar...")
            continue

def pay_services(service, identifier, description, tittle):
    global index
    while True:
        tittles(tittle)
        ident = input(f"\nIngrese el número de {identifier} o (S)alir: ")
        #Validar si quiere salir
        if ident.upper() == "S":
            return -1
        
        #Validar si el dato ingresado es numérico
        if service != 1:
            if validate_number(ident, " ") == "0":
                continue
        elif ident == "":
            print("\nDebe ingresar un contador!")
            input("Presione una tecla para continuar...")
            continue
        while True:
            tittles(tittle)
            print(f"\nIngrese el número de {identifier}: {ident}")
            amount = input(f"Ingrese el monto a pagar o (S)alir: ")
            #Validar si quiere salir
            if amount.upper() == "S":
                return -1
            new_account = read_file_json(ACCOUNTS_FILE)
            limit = pay_limits("P", "limite_diario_pagos", new_account[index]["id_account"], amount)
            input("Presione una tecla para continuar...")
            if limit == 1:
                try:
                    amount = round(float(amount), 2)
                    if amount <= 0:
                        print("\nEl monto debe ser mayor a cero!")
                        input("Presione una tecla para continuar...")
                        continue
                    des = description+" al "+identifier+" No. "+ident 
                    result = discount_money(index, des, amount, "P")
                    #Si la función de descontar devuelve -1 (saldo insuficiente) se vuelve a pedir que ingrese el monto
                    if result == -1:
                        continue
                    
                    break
                except ValueError:
                    print("\nSolo puede ingresar números")
                    input("Presione una tecla para continuar...")
                    continue
            else:
                print("El monto indicado excede el pago diario!")
                input("Presione una tecla para continuar...")
        break

    
#Menu para pago de servicios
def services_menu():
    
    while True:
        opt = menu(items_services_menu, "==== P A G O  D E  S E R V I C I O S ======")

        match opt:
            case "1":
                pay_services(1,"contador", "Pago de agua (EMPAGUA)", " P A G O  D E  A G U A ( E M P A G U A ) ")
            case "2":
                pay_services(2,"NIS", "Pago de energía eléctrica (EEGSA)", " P A G O  D E  E N E R G Í A  E L É C T R I C A (  E E G S A ) ")
            case "3":
                pay_services(3,"NIS", "Pago de energía eléctrica (ENERGUATE)", " P A G O  D E  E N E R G Í A  E L É C T R I C A (  E N E R G U A T E ) ")
            case "4":
                pay_services(4,"cliente", "Pago de gas", " P A G O  D E  G A S ")
            case "5":
                break
            case _:
                print("\nOpción no válida")
                input("Presione una tecla para continuar...")


def sub_menu():
    global index
    index = session()
        
    if index >= 0:
        while True:
            opt = menu(items_sub_menu, "==== O T R A S  O P E R A C I O N E S ======")

            match opt:
                case "1":
                    new_withdraw(index)
                case "2":
                    services_menu()
                case "3":
                    bank_transactions(index)
                case "4":
                    break
                case _:
                    print("\nOpción no válida")
                    input("Presione una tecla para continuar...")