#función donde se lee y abre el csv usando csv reader
import csv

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
