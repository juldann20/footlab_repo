#importar las funciones de los otros archivos .py y json

import json

from almacenamiento import (
    cargar_datos,
    registrar_consulta,
    cargar_historial,
    guardar_resultado,
    cargar_resultado
)

from analizador import (
    buscar_registros,
    calcular_estadisticas,
    filtrar_por_goles,
    informe_equipo,
    comparar_equipos
)

#función principal del menú
def mostrar_menu(partidos):
    ultimo_resultado = None
    nombre_ultimo_resultado = ""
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
        print("6. Consultar historial")
        print("7. Guardar último resultado")
        print("8. Recuperar resultado guardado")
        print("9. Salir")
        print("-" * 40)

        opcion = input("Elige una opción: ")
        #opcion 1 del menu, registro de partidos de un equipo, la funcion puede buscar equipos por semejanza de caracteres, por ejemplo, si se introduce "Bar", buscará los resultados del barcelona, o en caso de escribir "Ath" buscará los resultados tanto de Ath Bilbao como Ath Madrid
        if opcion == "1":
            termino = input("Equipo que quieres buscar: ")
            resultados = buscar_registros(partidos, termino)
            ultimo_resultado = {
            "tipo": "Busqueda por equipo",
            "criterio": termino,
            "datos": resultados
            }
            nombre_ultimo_resultado = "busqueda_" + termino
            registrar_consulta(termino, len(resultados))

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
            ultimo_resultado = {
            "tipo": "Estadisticas",
            "criterio": campo,
            "datos": estadisticas
            }
            nombre_ultimo_resultado = "estadisticas_" + campo
            cantidad = 0

            for partido in partidos:
                try:
                    float(partido.get(campo, ""))
                    cantidad += 1
                except (ValueError, TypeError):
                    continue

            registrar_consulta("Estadísticas: " + campo, cantidad)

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
            ultimo_resultado = {
            "tipo": "Informe de equipo",
            "criterio": equipo,
            "datos": informe
            }
            nombre_ultimo_resultado = "informe_" + equipo
            cantidad = informe["partidos"] if informe is not None else 0
            registrar_consulta("Informe: " + equipo, cantidad)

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
                ultimo_resultado = {
                "tipo": "Filtro por goles",
                "criterio": minimo,
                "datos": resultados
                }

                nombre_ultimo_resultado = "filtro_goles_" + str(minimo)
                registrar_consulta(
                "Filtro: mínimo " + str(minimo) + " goles",
                len(resultados)
                )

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
            ultimo_resultado = {
            "tipo": "Comparacion de equipos",
            "criterio": equipo1 + " vs " + equipo2,
            "datos": comparacion
            }
            nombre_ultimo_resultado = "comparacion_" + equipo1 + "_vs_" + equipo2
            cantidad = 0

            if comparacion is not None:
                informe1 = informe_equipo(partidos, equipo1)
                informe2 = informe_equipo(partidos, equipo2)
                cantidad = informe1["partidos"] + informe2["partidos"]

            registrar_consulta(
            "Comparación: " + equipo1 + " vs " + equipo2,
            cantidad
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
        #opcion 6, consultar historial de busqueda           
        elif opcion == "6":
            historial = cargar_historial()

            if len(historial) == 0:
                print("Todavía no hay consultas registradas.")
            else:
                print("\n--- HISTORIAL DE CONSULTAS ---")

                for registro in historial:
                    print(
                        registro["Fecha y hora"],
                        "|",
                        registro["Termino buscado"],
                        "| Resultados:",
                        registro["Cantidad de resultados"]
                    )
        #opcion 7, cerrar el programa con un break
        elif opcion == "7":
            if ultimo_resultado is None:
                print("Primero debes realizar una consulta.")
            else:
                guardar_resultado(
                    nombre_ultimo_resultado + ".json",
                    ultimo_resultado
                )

        elif opcion == "8":
            nombre_archivo = input(
                "Nombre del archivo que deseas recuperar (sin .json): "
            )

            resultado = cargar_resultado(nombre_archivo + ".json")

            if resultado is not None:
                print("\n--- RESULTADO RECUPERADO ---")
                print("Tipo:", resultado["tipo"])
                print("Criterio:", resultado["criterio"])
                datos = resultado["datos"]

                if resultado["tipo"] in ["Busqueda por equipo", "Filtro por goles"]:
                    print("\nPARTIDOS ENCONTRADOS:\n")

                    for partido in datos:
                        local = partido.get("Home Team", partido.get("HomeTeam", "?"))
                        visitante = partido.get("AwayTeam", partido.get("Away Team", "?"))
                        goles_local = partido.get("FTHG", "?")
                        goles_visitante = partido.get("FTAG", "?")

                        print(
                            local,
                            goles_local,
                            "-",
                            goles_visitante,
                            visitante
                        )
                else:
                    print(json.dumps(
                        datos,
                        indent=4,
                        ensure_ascii=False
                    ))

        elif opcion == "9":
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
