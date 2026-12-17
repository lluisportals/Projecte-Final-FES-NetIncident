from datetime import timedelta

def calcular_estadistiques(incidencies):
    total_incidencies = len(incidencies)

    per_tipus = {}
    per_equip = {}
    durada_total = 0
    num_resoltes = 0

    for incidencia in incidencies:
        tipus = incidencia.tipus
        if tipus not in per_tipus:
            per_tipus[tipus] = 1
        else:
            per_tipus[tipus] += 1

        equip = incidencia.equip
        if equip not in per_equip:
            per_equip[equip] = 1
        else:
            per_equip[equip] += 1

        # Calculem la durada total de les incidències resoltes
        if incidencia.estat.lower() == "resolta" and incidencia.durada is not None:
            durada_total += incidencia.durada
            num_resoltes += 1

    # Calculem la mitjana evitant dividir entre zero
    if num_resoltes > 0:
        durada_mitjana = durada_total / num_resoltes
    else:
        durada_mitjana = None

    return {
        "total": total_incidencies,
        "per_tipus": per_tipus,
        "per_equip": per_equip,
        "durada_mitjana": durada_mitjana
    }


def calcular_recurrencies(incidencies, llindar, data_referencia, dies=30):
    data_inici = data_referencia - timedelta(days=dies)
    per_equip = {}
    recurrencies = {}

    # Comptem les incidències per equip dins del període
    for incidencia in incidencies:
        if data_inici <= incidencia.data <= data_referencia:
            equip = incidencia.equip
            if equip not in per_equip:
                per_equip[equip] = 1
            else:
                per_equip[equip] += 1

    # Seleccionem els equips que arriben al llindar
    for equip in per_equip:
        if per_equip[equip] >= llindar:
            recurrencies[equip] = per_equip[equip]

    return recurrencies


def calcular_prioritats(incidencies, data_referencia, dies=30):
    data_inici = data_referencia - timedelta(days=dies)
    prioritats = {}

    # Sumem les puntuacions de gravetat per equip
    for incidencia in incidencies:
        if data_inici <= incidencia.data <= data_referencia:
            equip = incidencia.equip
            if equip not in prioritats:
                prioritats[equip] = incidencia.puntuacio()
            else:
                prioritats[equip] += incidencia.puntuacio()

    # Ordenem els equips de major a menor puntuació
    return sorted(prioritats.items(), key=lambda x: x[1], reverse=True)