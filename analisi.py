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
    pass

def calcular_prioritats(incidencies, data_referencia, dies=30):
    pass