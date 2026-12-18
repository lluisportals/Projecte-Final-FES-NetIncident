from analisi import calcular_estadistiques, calcular_prioritats, calcular_recurrencies
from dades import llegir_incidencies
from informes import generar_informe
from datetime import datetime


def main():

    print("=================================================")
    print(" NETINCIDENT - GESTOR D'INCIDENCIES INFORMÀTIQUES")
    print("=================================================")

    incidencies = []

    while True:   ##permet que el menu es repeteixi fins que l'usuari decideixi sortir

        print("\n--- MENU PRINCIPAL ---")
        print("1. Importar incidències des d'un fitxer CSV")
        print("2. Consultar estadístiques generals")
        print("3. Detectar incidències recurrents")
        print("4. Consultar la classificació de prioritats")
        print("5. Generar informe")
        print("0. Sortir")

        opcio = input("\nSelecciona una opció: ")

        if opcio in ["2", "3", "4", "5"] and not incidencies:
            print("Primer has de carregar un fitxer CSV amb incidències vàlides.")
            continue

        if opcio == "1":
            print("Has seleccionat importar incidències des d'un fitxer CSV.")
            fitxer = input("Ruta del fitxer CSV: ")
            incidencies = llegir_incidencies(fitxer)
            print(f"Incidències carregades: {len(incidencies)}")

        elif opcio == "2":
            print("Has seleccionat les estadístiques generals.")
            estadistiques = calcular_estadistiques(incidencies)
            print("Estadístiques generals:")
            for clau, valor in estadistiques.items():
                print(f"  {clau}: {valor}")

        elif opcio == "3":
            print("Has seleccionat les incidències recurrents.")
            try:
                llindar = int(input("Introdueix el llindar de recurrència: "))
                if llindar <= 0:
                    print("El llindar ha de ser positiu.")
                    continue
            except ValueError:
                print("Has d'introduir un nombre enter.")
                continue
            data_text = input("Introdueix la data de referència (AAAA-MM-DD): ")
            try:
                data_referencia = datetime.strptime(data_text, "%Y-%m-%d").date()
            except ValueError:
                print("La data introduïda no és vàlida.")
                continue
            incidencies_recurrents = calcular_recurrencies(incidencies, llindar, data_referencia, dies=30)
            print("Incidències recurrents:")
            for equip, nombre in incidencies_recurrents.items():
                print(f"  {equip}: {nombre} incidències")

        elif opcio == "4":
            print("Has seleccionat la classificació de prioritats.")
            data_text = input("Introdueix la data de referència (AAAA-MM-DD): ")
            try:
                data_referencia = datetime.strptime(data_text, "%Y-%m-%d").date()
            except ValueError:
                print("La data introduïda no és vàlida.")
                continue
            prioritats = calcular_prioritats(incidencies, data_referencia, dies=30)
            print("Classificació de prioritats:")
            for equip, punts in prioritats:
                print(f"  {equip}: {punts} punts")
        

        elif opcio == "5":
            print("Has seleccionat generar l'informe.")
            try:
                llindar = int(input("Introdueix el llindar de recurrència: "))
                if llindar <= 0:
                    print("El llindar ha de ser positiu.")
                    continue
            except ValueError:
                print("Has d'introduir un nombre enter.")
                continue
            data_text = input("Introdueix la data de referència (AAAA-MM-DD): ")
            try:
                data_referencia = datetime.strptime(data_text, "%Y-%m-%d").date()
            except ValueError:
                print("La data introduïda no és vàlida.")
                continue
            generar_informe(incidencies, llindar, data_referencia, dies=30)
            print("Informe generat.")

        elif opcio == "0":
            print("Sortint del programa...")
            break

        else:
            print("Opcio no valida. Torna-ho a provar.")

if __name__ == "__main__":   ##permet que s'executi només si el fitxer s'executa directament, i no quan s'importa
    main()                   ##com a mòdul en un altre fitxer. Indica que quan executem main.py s'ha de cridar la funció main().
