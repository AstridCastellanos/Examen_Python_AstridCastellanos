from utils.helpers import *
from utils.env import *
from datetime import datetime


#Crea una nueva cuenta
def new_account():

    dpi = ""
    name = ""
    passw = ""

    #Ciclo para que el DPI ingresado sea mayor a cero, con solo números y un mínimo de 13 caracteres
    while True:
        tittles(" C R E A R  C U E N T A ")
        dpi = input("Ingrese su DPI o (S)alir: ")
        if dpi.upper() == "S":
            return -1
        if not dpi.isdigit():
            print("\nSolo puede ingresar números")
            input("\nPresione una tecla para continuar...")
            continue
        if len(dpi) == 13 and int(dpi) > 0: break
        print("\nÉl número DPI debe tener 13 caracteres y no puede ser menor a cero!")
        input("\nPresione una tecla para continuar...")
    dpi = int(dpi)
    
    #Ciclo para que el usuario no deje vacío el campo de nombre
    while True:
        name = input("Ingrese su nombre completo o (S)alir: ")
        if name.upper() == "S":
            return -1
        if name != "":
            break
        else:
            print("\nEl nombre no puede quedar vacío")
            input("\nPresione una tecla para continuar...")
            tittles(" C R E A R  C U E N T A ")
            print(f"Ingrese su DPI: {dpi}")

    #Ciclo para que el usuario no deje vacío el campo de contraseña
    while True:
        passw = input("Ingrese una contraseña o (S)alir: ")
        if passw.upper() == "S":
            return -1
        if passw != "":
            break
        else:
            print("\nLa contraseña no puede quedar vacía")
            input("\nPresione una tecla para continuar...")
            tittles(" C R E A R  C U E N T A ")
            print(f"Ingrese su DPI: {dpi}")
            print(f"Ingrese su nombre completo: {name}")
    id_user = next_number(USERS_FILE, "id_user")
    new_user = {
        "id_user": id_user,
        "dpi": dpi,
        "name": name,
    }
    
    account = next_number(ACCOUNTS_FILE, "account")
    new_acc = {
        "id_account": next_number(ACCOUNTS_FILE, "id_account"),
        "account": account,
        "password": passw,
        "balance": 0,
        "id_user": id_user,
    }
    
    #Enviar la info a los archivos
    data_user = read_file_json(USERS_FILE)
    data_user.append(new_user)
    write_file_json(USERS_FILE, data_user)
    
    data_account = read_file_json(ACCOUNTS_FILE)
    data_account.append(new_acc)
    write_file_json(ACCOUNTS_FILE, data_account)
    
    tittles(" D E T A L L E  D E  L A  C U E N T A ")
    print(f"\nNombre del titular: {name}")
    print(f"Su número de cuenta es: {account}")
    input("\nPresione una tecla para continuar...")

#Depositar
def new_deposit():
    while True:
        tittles(" D E P O S I T A R ")
        account = input("Ingrese el número de cuenta a depositar o (S)alir: ")
        if account.upper() == "S":
            break
        
        #Validar si el dato ingresado es numérico
        if validate_number(account, " de cuenta ") == "0":
            continue
        
        #Validar si la cuenta existe
        answer = validate_account(int(account))
        if  answer >= 0:
            while True:
                tittles(" C O N S I G N A R ")
                print("")
                accounts = read_file_json(ACCOUNTS_FILE)
                users = read_file_json(USERS_FILE)
                print(f'Nombre del titular: {users[answer]["name"]}')
                print(f"Número de cuenta: {account}")
                
                amount = input("\nIngrese el monto a consignar o (S)alir: ")
                if amount.upper() == "S":
                    break
                try:
                    amount = round(float(amount), 2)
                    if amount <= 0:
                        print("\nEl monto debe ser mayor a cero!")
                        input("Presione una tecla para continuar...")
                        continue
                    id_transaction = next_number(TRANSACTIONS_FILE, "id_transaction")

                    accounts[answer]["balance"] = accounts[answer]["balance"] + amount
                    date_trans = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    new_transaction =  { 
                        "id_transaction": id_transaction, 
                        "amount": amount, 
                        "type": "D", 
                        "description": "Depósito",
                        "date": date_trans,
                        "id_account": accounts[answer]["id_account"] 
                    } 
                    
                    #Enviar la info a los archivos
                    data_transactions = read_file_json(TRANSACTIONS_FILE)
                    data_transactions.append(new_transaction)
                    write_file_json(TRANSACTIONS_FILE, data_transactions)
                    write_file_json(ACCOUNTS_FILE, accounts)
                    tittles(" D E T A L L E  D E L  D E P Ó S I T O ")
                    print(f"\nDepósito a la cuenta: {account}")
                    print(f"Monto depositado: Q. {amount:.2f}")
                    print(f"Nombre del titular: {users[answer]['name']}")
                    print(f"Fecha y Hora de la transacción: {date_trans}")
                    input("\nPresione una tecla para continuar...")
                    break
                except ValueError:
                    print("\nSolo puede ingresar números")
                    input("Presione una tecla para continuar...")
                    continue
        else:        
            print("\nCuenta no encontrada!")     
            input("Presione una tecla para continuar...") 
            continue
        break

#Descontar dinero de una cuenta. Valida si tiene suficientes fondos y realiza los cambios
def discount_money(index, description, amount, type):
    while True:
        
        accounts = read_file_json(ACCOUNTS_FILE)
        balance = accounts[index]["balance"]
        amount = round(float(amount), 2)
        new_account = read_file_json(ACCOUNTS_FILE)
        limit = pay_limits("R", "limite_diario_retiro", new_account[index]["id_account"], amount)
        if limit == "1":
            if amount > balance:
                print("\nSu saldo es insuficiente")
                input("Presione una tecla para continuar...")
                return -1
            id_transaction = next_number(TRANSACTIONS_FILE, "id_transaction")

            accounts[index]["balance"] = balance - amount
            date_trans = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            new_transaction =  { 
                "id_transaction": id_transaction, 
                "amount": amount, 
                "type": type, 
                "description": description,
                "date": date_trans,
                "id_account": accounts[index]["id_account"] 
            } 
            account = accounts[index]["account"]
            #Enviar la info a los archivos
            data_transactions = read_file_json(TRANSACTIONS_FILE)
            data_transactions.append(new_transaction)
            write_file_json(TRANSACTIONS_FILE, data_transactions)
            write_file_json(ACCOUNTS_FILE, accounts)
            tittles(" D E T A L L E  D E L  M O V I M I E N T O ")
            print(f"\nNúmero de cuenta: {account}")
            print(f"Monto: Q. {amount:.2f}")
            print(f"Nuevo saldo: Q. {balance - amount}")
            print(f"Concepto: {description}")
            print(f"Fecha y Hora de la transacción: {date_trans}")
            input("\nPresione una tecla para continuar...")
        else:
                print("El monto indicado excede los retiros diarios!")
                input("Presione una tecla para continuar...")
        break

#Para retirar efectivo
def new_withdraw(index):

    description = "Retiro" 
    while True:
        tittles(" R E T I R A R ")
        amount = input("\nIngrese el monto a retirar o (S)alir: ")
        if amount.upper() == "S":
            break
        try:
            amount = round(float(amount), 2)
            if amount <= 0:
                print("\nEl monto debe ser mayor a cero!")
                input("Presione una tecla para continuar...")
                continue
            result = discount_money(index, description, amount, "R")
            #Si la función de descontar devuelve -1 (saldo insuficiente) se vuelve a pedir que ingrese el monto
            if result == -1:
                continue
            break
            
        except ValueError:
            print("\nSolo puede ingresar números con decimales")
            input("Presione una tecla para continuar...")
            continue
        
        

#Calcular el espacio en blanco que debe colocar en la tabla
def recalculate_space(data, space):
    len_data = len(data)
    new_space = space - len_data
    data = data+" "*new_space
    return data

#Mostrar los movimientos realizados
def bank_transactions(index):
    data_transactions = read_file_json(TRANSACTIONS_FILE)
    data_account = read_file_json(ACCOUNTS_FILE)
    account = data_account[index]["account"]
    a = 0
    #Validar si hay movimientos realizados en la cuenta y obtener el número mayor de caracteres en las descripciones para ajustar el espacio en la tabla
    for d in data_transactions:
        print(f"Cuenta en transacción: {d['id_account']}")
        if d["id_account"] == account:
            len_d = len(d["description"]) 
            if len_d > a:
                a = len_d
            else: 
                a = a
    if a == 0:
        print("\nNo se han realizado movimientos en esta cuenta")
        input("Presione una tecla para continuar...")
        return -1
    
    #Obtener el número mayor de caracteres en descripciones
    s_id =9
    s_amount = 11
    s_type = 9
    s_descript = a + 1
    s_date = 21
    
    total_space = s_id + s_amount + s_type + s_descript + s_date + 14

    tittles(" M O V I M I E N T O S  B A N C A R I O S ")
    print("\n")
    print(F"SALDO: Q. {data_account[index]['balance']}")
    print(f"="*total_space)
    no = recalculate_space("NO.", s_id)
    monto = recalculate_space("MONTO", s_amount+3)
    tipo = recalculate_space("TIPO", s_type)
    descripcion = recalculate_space("DESCRIPCIÓN", s_descript)
    fecha_hora = recalculate_space("FECHA Y HORA", s_date)
    print(f"| {no}| {fecha_hora}| {tipo}| {descripcion}| {monto}|")
    print(f"="*total_space)
    new_trans = []
    for data in data_transactions:
        if data["id_account"] == account:
            type_trans = ""
            opt = data["type"]
            match opt:
                case "D":
                    type_trans = "Depósito"
                case "R":
                    type_trans = "Retiro"
                case "P":
                    type_trans = "Pago"
            new_data = {
                "NO": data["id_transaction"],
                "FECHA Y HORA": data["date"],
                "TIPO": type_trans,
                "DESCRIPCIÓN": data["description"],
                "MONTO": data["amount"]
            }
            new_trans.append(new_data)

            id = recalculate_space(str(data["id_transaction"]), s_id)
            #Hacer que al monto sea impreso con dos decimales.
            amount = f'{float(data["amount"]):.2f}'
            type_trans = recalculate_space(type_trans, s_type)
            descript = recalculate_space(data["description"], s_descript)
            date = recalculate_space(data["date"], s_date)
            
            print(f'| {id}| {date}| {type_trans}| {descript}| Q. {amount.rjust(s_amount)}|') #RJUST es para que el monto se alinie a la izquierda
            print(f"-"*total_space)
    while True:
        exp = input("\n¿Desea exportar sus movimientos a un archivo CSV? (S/N): ")
        if exp.upper() == "S":
            headers = ["NO", "FECHA Y HORA", "TIPO", "DESCRIPCIÓN", "MONTO"]
            export_data(new_trans, EXPORTS_TRANSACTIONS_FILE, headers)
            print("\nMovimientos exportados exitosamente a movimientos.csv")    
            break
        elif exp.upper() == "N":
            break
        else:
            print("\nOpción no válida") 
            continue
    input("\nPresione una tecla para salir...")

#Función para calcular el total de retiros o pagos diarios
def pay_limits(service, key, account, amount):
    limit_data = read_file_json(LIMITS_FILE)
    limit = limit_data[0][key]
    data_transactions = read_file_json(TRANSACTIONS_FILE)
    total = 0
    today = datetime.now().strftime("%Y-%m-%d")
    print(type(today))
    for data in data_transactions:
        date = data["date"]
        fecha = date[0:10]
        print(f"Fecha: {fecha}")
        if account == data["id_account"] and data["type"] == service:
            if date[0:10] == today:
                total = total + data["amount"]
        if total+int(amount) <= int(limit):
            return 1
        return -1
