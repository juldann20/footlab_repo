#función donde se lee y abre el csv usando csv reader
import csv
import os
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
