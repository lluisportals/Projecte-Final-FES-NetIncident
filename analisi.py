def calcular_estadistiques(incidencies):
    total_incidencies = len(incidencies)

    per_tipus = {}
    per_equip = {}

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

     




def calcular_recurrencies(incidencies, llindar, data_referencia, dies=30):

def calcular_prioritats(incidencies, data_referencia, dies=30):