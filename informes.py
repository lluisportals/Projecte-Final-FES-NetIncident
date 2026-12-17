from analisi import calcular_estadistiques, calcular_recurrencies, calcular_prioritats


def generar_informe(incidencies, llindar, data_referencia, dies=30):
    estadistiques = calcular_estadistiques(incidencies)
    recurrencies = calcular_recurrencies(incidencies, llindar, data_referencia, dies)
    prioritats = calcular_prioritats(incidencies, data_referencia, dies)

    with open("informe.txt", "w", encoding="utf-8") as fitxer:
        fitxer.write("INFORME NETINCIDENT\n")
        fitxer.write("===================\n")
        fitxer.write(f"Data de referència: {data_referencia}\n")

        fitxer.write("\nESTADÍSTIQUES GENERALS\n")
        fitxer.write(f"Total d'incidències: {estadistiques['total']}\n")
        fitxer.write(f"Durada mitjana: {estadistiques['durada_mitjana']} min\n")

        fitxer.write("\nINCIDÈNCIES PER TIPUS\n")
        for tipus in estadistiques["per_tipus"]:
            fitxer.write(f"{tipus}: {estadistiques['per_tipus'][tipus]}\n")

        fitxer.write("\nINCIDÈNCIES PER EQUIP\n")
        for equip in estadistiques["per_equip"]:
            fitxer.write(f"{equip}: {estadistiques['per_equip'][equip]}\n")

        fitxer.write(f"\nRECURRENCIES (últims {dies} dies, llindar {llindar})\n")
        for equip in recurrencies:
            fitxer.write(f"{equip}: {recurrencies[equip]}\n")

        fitxer.write(f"\nPRIORITATS (últims {dies} dies)\n")
        for equip, punts in prioritats:
            fitxer.write(f"{equip}: {punts} punts\n")