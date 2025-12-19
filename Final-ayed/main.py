from tabulate import tabulate
import json
import re
from typing import List

def importar_datos() -> List[dict]:
    """
    Abre un archivo csv e importa todos los juegos de las plataformas Wii, DS, PS2 Y PS3. Y que se encuentren entre los años 2006 y 2015.

    Post: devuelve una lista de diccionarios donde cada diccionario es un juego con todos sus datos.
    """
    juegos = []
    try:
        with open("vgsales.csv", "rt", encoding="utf-8-sig") as arch:
            encabezado = arch.readline().strip().split(",")
            encabezado_filtrado = encabezado[1:6]
            encabezado_filtrado.append(encabezado[-1])
            anios = tuple(str(i) for i in range(2006, 2016))
            while True:
                linea = arch.readline()
                if not linea:
                    break
                linea = linea.strip().split(",")
                juego = dict(zip(encabezado_filtrado, linea[1:6]))
                if juego["Platform"] == "DS" or juego["Platform"] == "Wii" or juego["Platform"] == "PS2" or juego["Platform"] == "PS3":
                    if juego["Year"] in anios:
                        juegos.append(juego)
        return juegos
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(e)

def buscar_por_nombre(juegos: list[dict], nombre:str) -> List[dict]:
    """
    Busca juegos que coincidan con el nombre que ingresó el usuario.

    PRE:
        - juegos: recibe una lista de dccionarios con todos los juegos importados.
        - nombre: recibe el nombre que ingreso el usuario que desea buscar.
    POST:
         devuelve una lista de diccionarios con todos los juegos filtrados. O una lista vacia si no se encontraron coincidencias.
    """
    juegos_filtrados = []
    for juego in juegos:
        if nombre in juego["Name"]:
            juegos_filtrados.append(juego)
    return juegos_filtrados

def exportar_juegos(juegos: list[dict], plataforma:str) -> None:
    """
    Exporta los juegos de acuerdo a una plataforma especifica, elegida por el usuario en un archivo json.

    Pre:
        -juegos: recibe una lista de diccionarios con todos los juegos importados.
        plataforma: recibe la plataforma en formato string que ingresa el usuario.
    """
    juegos_a_exportar = []
    for juego in juegos:
        if plataforma == 1:
            if juego["Platform"] == "Wii":
                nombre = juego["Platform"]
                juegos_a_exportar.append(juego)
        elif plataforma == 2:
            if juego["Platform"] == "PS3":
                nombre = juego["Platform"]
                juegos_a_exportar.append(juego)
        elif plataforma == 3:
            if juego["Platform"] == "PS2":
                nombre = juego["Platform"]
                juegos_a_exportar.append(juego)
        elif plataforma == 4:
            if juego["Platform"] == "DS":
                nombre = juego["Platform"]
                juegos_a_exportar.append(juego)
    try:
        with open(f"{nombre}.json", "wt", encoding="utf-8") as archivo:
            json.dump(juegos_a_exportar, archivo, indent= 4, ensure_ascii=False)
            print("Archivo creado con éxito!")
    except PermissionError as e:
        print(e)
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(e)

def ventas_globales(juegos: list[dict]) ->List[tuple[str, int]]:
    """
    Guarda en una lista ordenada de manera descendente, el nombre y el valor de los global sales de los juegos de pokemon.

    Pre: 
        juegos: recibe una lista de diccionarios con todos los juegos importados.
    
    Post: 
        devuelve la lista de tuplas con todos los nombres de los juegos de pokemon y el sale, ordenado de manera descendente
    """
    totales = {}
    patron = r"p[oó]k[eé]m[oó]n"
    for juego in juegos:
        nombre = juego["Name"]
        if re.match(patron, nombre):
            nombre = juego["Name"]
        try:
            sales = float(juego["Global_Sales"])
        except ValueError as e:
            print(f"No se pudo castear a flotante: {e}")
        
        if nombre in totales:
            totales[nombre] += sales
        else:
            totales[nombre] = sales
    ordenada = sorted(totales.items(), key=lambda x: x[1], reverse=True)
    return ordenada

def salir(juegos: list[dict]) -> None:
    """
    Guarda todos los datos importados en un archivo csv.

    Pre:
        juegos: recibe una lista de diccionarios con todos los datos importados.
    """
    try:
        with open("juegos_filtrados.csv", "wt", encoding="utf-8") as arch:
            arch.write("Name,Platform,Year,Genre,Publisher,Global_Sales\n")

            for juego in juegos:
                linea = (f"{juego["Name"]},{juego["Platform"]},{juego["Year"]},{juego["Genre"]},{juego["Publisher"]},{juego["Global_Sales"]}\n")
                arch.write(linea)
    except PermissionError as e:
        print(e)
    except Exception as e:
        print(e)

def opciones_menu() -> str:
    """
    Crea un diccionario con todas las opciones del menu. Donde todas las claves son las opciones, y el valor la descripcion de la opción.

    Post:
        retorna las opciones en formato tabla usando tabulate.
    """
    opciones = {
        "a": "Importar Datos",
        "b": "Buscar juegos por nombre de plataforma",
        "c": "Exportar juegos por plataforma filtrados",
        "d": "Precio de ventas globales de Pokemon",
        "z": "Salir",
    }
    tabla = [[op, dec]for op, dec in opciones.items()]

    return tabulate(tabla, headers=["Opción", "Descripción"], tablefmt="fancy_grid")

def menu() -> None:
    """
    Menu principal del programa.
    """
    juegos = []
    while True:
        opciones = opciones_menu()
        print(opciones)
        op = input("Ingrese una opción: ").strip().lower()
        if op == "z":
            if juegos:
                salir(juegos)
                print("Archivo Guardado con éxito!")
            else:
                print("Aún no hay datos cargados.")
            print("Saliendo...")
            break
        if op == "a":
            juegos = importar_datos()
            if juegos:
                print(juegos)
                print(f"Se cargaron {len(juegos)} juegos")
            else:
                print("No hay datos a mostrar.")
        elif op == "b":
            nombre_juego = input("Ingrese el nombre de un juego: ").strip().lower()
            juegos_filtrados = buscar_por_nombre(juegos, nombre_juego)
            if juegos_filtrados:
                print(juegos_filtrados)
            else:
                print("No hay datos a mostrar")
        elif op == "c":
            if juegos:
                plataformas = set()
                for juego in juegos:
                    plataformas.add(juego["Platform"])
                plataformas = list(plataformas)
                for i, z in enumerate(plataformas):
                    print(f"{i+1} - {z}")
                plataforma = int(input("Ingrese la plataforma que desee: "))
                exportar_juegos(juegos, plataforma)
            else:
                print("Aún no hay datos cargados")
        elif op == "d":
            ventas_globales(juegos)
        else:
            print("Opción incorrecta. Vuelva a intentarlo.")

def main() -> None:
    """
    Función principal del programa.
    """
    menu()

if __name__ == "__main__":
    main()