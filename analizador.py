
def buscar_registros(partidos, termino):
    encontrados = []
    termino = termino.lower().strip()

    for partido in partidos:
        local = partido.get(
            "Home Team", partido.get("HomeTeam", "")
        )
        visitante = partido.get(
            "AwayTeam", partido.get("Away Team", "")
        )

        if termino in local.lower() or termino in visitante.lower():
            encontrados.append(partido)

    return encontrados


def calcular_estadisticas(partidos, campo):
    valores = []

    for partido in partidos:
        valor = partido.get(campo, "")

        try:
            numero = float(valor)
            valores.append(numero)
        except ValueError:
            continue

    if len(valores) == 0:
        return None

    mayor = valores[0]
    menor = valores[0]
    suma = 0

    for numero in valores:
        if numero > mayor:
            mayor = numero

        if numero < menor:
            menor = numero

        suma += numero

    promedio = suma / len(valores)

    return mayor, menor, promedio


def filtrar_por_goles(partidos, minimo):
    encontrados = []

    for partido in partidos:
        try:
            goles_local = int(partido["FTHG"])
            goles_visitante = int(partido["FTAG"])
        except (ValueError, KeyError):
            continue

        total_goles = goles_local + goles_visitante

        if total_goles >= minimo:
            encontrados.append(partido)

    return encontrados


def informe_equipo(partidos, equipo_buscado):
    partidos_jugados = 0
    victorias = 0
    empates = 0
    derrotas = 0
    goles_favor = 0
    goles_contra = 0

    for partido in partidos:
        local = partido.get(
            "Home Team", partido.get("HomeTeam", "")
        )
        visitante = partido.get(
            "AwayTeam", partido.get("Away Team", "")
        )

        es_local = local.lower() == equipo_buscado.lower()
        es_visitante = visitante.lower() == equipo_buscado.lower()

        if not es_local and not es_visitante:
            continue

        try:
            goles_local = int(partido["FTHG"])
            goles_visitante = int(partido["FTAG"])
        except (ValueError, KeyError):
            continue

        if es_local:
            goles_favor_partido = goles_local
            goles_contra_partido = goles_visitante
        else:
            goles_favor_partido = goles_visitante
            goles_contra_partido = goles_local

        partidos_jugados += 1
        goles_favor += goles_favor_partido
        goles_contra += goles_contra_partido

        if goles_favor_partido > goles_contra_partido:
            victorias += 1
        elif goles_favor_partido == goles_contra_partido:
            empates += 1
        else:
            derrotas += 1

    if partidos_jugados == 0:
        return None

    diferencia = goles_favor - goles_contra
    promedio = goles_favor / partidos_jugados
    porcentaje_victorias = victorias / partidos_jugados * 100
    puntos = victorias * 3 + empates

    return {
        "partidos": partidos_jugados,
        "victorias": victorias,
        "empates": empates,
        "derrotas": derrotas,
        "goles_favor": goles_favor,
        "goles_contra": goles_contra,
        "diferencia": diferencia,
        "promedio": promedio,
        "porcentaje_victorias": porcentaje_victorias,
        "puntos": puntos
    }


def comparar_equipos(partidos, equipo1, equipo2):
    informe1 = informe_equipo(partidos, equipo1)
    informe2 = informe_equipo(partidos, equipo2)

    if informe1 is None or informe2 is None:
        return None

    comparacion = {
        "equipo1": equipo1,
        "equipo2": equipo2,
        "puntos1": informe1["puntos"],
        "puntos2": informe2["puntos"],
        "goles1": informe1["goles_favor"],
        "goles2": informe2["goles_favor"],
        "victorias1": informe1["victorias"],
        "victorias2": informe2["victorias"],
        "porcentaje1": informe1["porcentaje_victorias"],
        "porcentaje2": informe2["porcentaje_victorias"]
    }

    return comparacion