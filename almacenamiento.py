#función donde se lee y abre el csv usando csv reader
import csv
import os
import json 
from datetime import datetime

def cargar_datos(nombre_archivo):
    partidos = []

    with open(nombre_archivo, "r", encoding="utf-8-sig") as archivo:
        lector = csv.reader(archivo, delimiter=";")

        encabezados = next(lector)

        for fila in lector:
            if len(fila) == len(encabezados):
                partido = dict(zip(encabezados, fila))
                partidos.append(partido)

    return partidos

def registrar_consulta(termino, cantidad_resultados):
    archivo_historial = "historial.csv"

    existe = os.path.exists(archivo_historial)

    with open(archivo_historial, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        if not existe:
            escritor.writerow(["Fecha y hora", "Termino buscado", "Cantidad de resultados"])

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        escritor.writerow([fecha, termino, cantidad_resultados])


def cargar_historial():
    archivo_historial = "historial.csv"

    if not os.path.exists(archivo_historial):
        return []

    historial = []

    with open(archivo_historial, "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for registro in lector:
            historial.append(registro)

    return historial


def guardar_resultado(nombre_archivo, datos):
    os.makedirs("resultados_guardados", exist_ok=True)

    ruta = os.path.join("resultados_guardados", nombre_archivo)

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    print(f"Resultado guardado correctamente en {ruta}")


def cargar_resultado(nombre_archivo):
    ruta = os.path.join("resultados_guardados", nombre_archivo)

    if not os.path.exists(ruta):
        print("No existe un resultado guardado con ese nombre.")
        return None

    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos