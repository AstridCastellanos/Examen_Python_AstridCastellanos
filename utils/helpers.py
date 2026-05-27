import os
from json import load, dump
from utils.env import *
from csv import DictReader, DictWriter 

#Limpiar pantalla
def clean_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

#Imprimir títulos para cada una de las opciones del menú
def tittles(tittle):
    clean_screen()
    print(f"=========  {tittle}  =========\n")
    
def menu(options, tittle):
    clean_screen()
    print(f"="*43)
    print(f"{tittle}")
    print(f"="*43)
    print("")
    for opt in options:
        print(opt)
    return input("\n\nSeleccione una opción: ")
    
#Obtiene el seguiente número de cuenta o de ID de un diccionario
def next_number(file_json, key):
    list = read_file_json(file_json)
    if len(list) == 0:
        return 1 
    len_list = len(list) - 1
    return list[len_list][key] + 1
    
#Escribir en los json pasando el archivo, la lista y el número de fila
def write_file_json(fileName, data):
    try:
        #Tratar de crear la carpeta (Por si no existe) y volver a llamar la función para que se inserte la transacción
        os.mkdir("dbs")
        write_file_json(fileName, data)
        
    except FileExistsError:
        with open(fileName, 'w', encoding='utf-8') as f:
            return dump(data, f, indent=4, ensure_ascii=False)   
    
#Leer datos de los json
def read_file_json(fileName):  
    try:
        with open(fileName, 'r', encoding='utf-8') as f:
            return load(f)
    except FileNotFoundError:
        return []

#Validar si el número de cuenta es correcto y si existe
def validate_account(account):

    accounts = read_file_json(ACCOUNTS_FILE)
    i = -1
    for ac in accounts:
        i = i + 1
        if ac["account"] == int(account): 
            return i
    return -1


#Validar si es número
def validate_number(num,message):
    if not num.isdigit():
        print(f"\nIngrese un número{message}válido!")
        input("Presione una tecla para continuar...")
        return "0"
    if num == "0":
        print("\nEl número no puede ser cero!")
        input("Presione una tecla para continuar...")
        return "0"
    return "1"

def export_data(data_file, name_file, headers):  
    try:
        #Tratar de crear la carpeta (Por si no existe) y volver a llamar la función para que se inserte la transacción
        os.mkdir("exports")
        export_data(data_file, name_file, headers)
        
    except FileExistsError:  
        with open(name_file, 'w', encoding='utf-8') as f:
            writer = DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for file in data_file:
                writer.writerow(file)
        