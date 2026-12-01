#importar las funciones de los otros archivos .py
from almacenamiento import cargar_datos

from analizador import (
    buscar_registros,
    calcular_estadisticas,
    filtrar_por_goles,
    informe_equipo,
    comparar_equipos
)

#función principal del menú
def mostrar_menu(partidos):
    while True:
        print("\n" + "-" * 40)
        print("       FOOTLAB SCOUT & DETECTIVE")
        print("-" * 40)
        print("[ SCOUT ]")
        print("1. Buscar partidos por equipo")
        print("2. Consultar estadisticas")
        print("3. Informe completo de equipo")
        print()
        print("[ DETECTIVE ]")
        print("4. Filtrar partidos por goles")
        print("5. Comparar dos equipos")
        print("6. Salir")
        print("-" * 40)

        opcion = input("Elige una opción: ")
        #opcion 1 del menu, registro de partidos de un equipo, la funcion puede buscar equipos por semejanza de caracteres, por ejemplo, si se introduce "Bar", buscará los resultados del barcelona, o en caso de escribir "Ath" buscará los resultados tanto de Ath Bilbao como Ath Madrid
        if opcion == "1":
            termino = input("Equipo que quieres buscar: ")
            resultados = buscar_registros(partidos, termino)

            print("Registros encontrados:", len(resultados))

            for partido in resultados:
                print(
                    partido.get("Home Team", partido.get("HomeTeam", "?")),
                    partido.get("FTHG", "?"),
                    "-",
                    partido.get("FTAG", "?"),
                    partido.get("AwayTeam", partido.get("Away Team", "?"))
                )
        #opcion 2 del menu, estadísticas
        elif opcion == "2":
            campo = input(
                "Campo numérico (por ejemplo, FTHG, FTAG o HS) (Más opciones en el glosario): "
            )

            estadisticas = calcular_estadisticas(partidos, campo)

            if estadisticas is None:
                print("No se encontraron valores numéricos para ese campo.")
            else:
                mayor, menor, promedio = estadisticas
                print("Máximo:", mayor)
                print("Mínimo:", menor)
                print("Promedio:", round(promedio, 2))
        #opcion 3, aqui si se debe poner el nombre exacto del equipo, listado de equipos en el glosario
        elif opcion == "3":
            equipo = input("Nombre exacto del equipo: ")
            informe = informe_equipo(partidos, equipo)

            if informe is None:
                print("No se encontraron partidos para ese equipo.")
            else:
                print("\n--- INFORME DEL EQUIPO ---")
                print("Equipo:", equipo)
                print("Partidos jugados:", informe["partidos"])
                print("Victorias:", informe["victorias"])
                print("Empates:", informe["empates"])
                print("Derrotas:", informe["derrotas"])
                print("Puntos:", informe["puntos"])
                print("Goles a favor:", informe["goles_favor"])
                print("Goles en contra:", informe["goles_contra"])
                print("Diferencia de goles:", informe["diferencia"])
                print("Promedio de goles:", round(informe["promedio"], 2))
                print(
                    "Porcentaje de victorias:",
                    round(informe["porcentaje_victorias"], 2),
                    "%"
                )
        #opcion 4 del menú, filtro de partidos con mayor cantidad de goles a la introducida
        elif opcion == "4":
            try:
                minimo = int(input("Mínimo de goles totales: "))
                resultados = filtrar_por_goles(partidos, minimo)

                print("Partidos encontrados:", len(resultados))

                for partido in resultados:
                    print(
                        partido.get("Home Team", partido.get("HomeTeam", "?")),
                        partido.get("FTHG", "?"),
                        "-",
                        partido.get("FTAG", "?"),
                        partido.get("AwayTeam", partido.get("Away Team", "?"))
                    )

            except ValueError:
                print("Debes escribir un número entero.")

        #opcion 5, comparador de equipos
        elif opcion == "5":
            equipo1 = input("Primer equipo: ")
            equipo2 = input("Segundo equipo: ")

            comparacion = comparar_equipos(
                partidos, equipo1, equipo2
            )

            if comparacion is None:
                print("No se encontraron datos de uno o ambos equipos.")
            else:
                print("\n--- COMPARACION DE EQUIPOS ---")
                print(
                    comparacion["equipo1"],
                    "vs",
                    comparacion["equipo2"]
                )

                print("\nPuntos:")
                print(comparacion["equipo1"] + ":",
                      comparacion["puntos1"])
                print(comparacion["equipo2"] + ":",
                      comparacion["puntos2"])

                print("\nGoles a favor:")
                print(comparacion["equipo1"] + ":",
                      comparacion["goles1"])
                print(comparacion["equipo2"] + ":",
                      comparacion["goles2"])

                print("\nVictorias:")
                print(comparacion["equipo1"] + ":",
                      comparacion["victorias1"])
                print(comparacion["equipo2"] + ":",
                      comparacion["victorias2"])

                print("\nPorcentaje de victorias:")
                print(comparacion["equipo1"] + ":",
                      round(comparacion["porcentaje1"], 2), "%")
                print(comparacion["equipo2"] + ":",
                      round(comparacion["porcentaje2"], 2), "%")
        #opcion 6, cerrar el programa con un break
        elif opcion == "6":
            print("Gracias por usar FOOTLAB.")
            break


        else:
            print("Opción no válida. Intenta nuevamente.")


#pantalla inicial de presentación del programa FOOTLAB, usando .center para centrar el texto
partidos = cargar_datos("laliga.csv")
print()
print("*" * 48)
print("*" + " " * 46 + "*")
print("*" + "   FOOTLAB SCOUT & DETECTIVE".center(46) + "*")
print("*" + " " * 46 + "*")
print("*" + "  TU FUTBOL. TUS DATOS. TUS DESCUBRIMIENTOS.".center(46) + "*")
print("*" + " " * 46 + "*")
print("*" * 48)

print()
print("  COMPETICION:", "LaLiga espanola 2024/25")
print("  PARTIDOS CARGADOS:", len(partidos))
print()
print("  Sistema de exploracion y analisis futbolistico")
print()

mostrar_menu(partidos)
