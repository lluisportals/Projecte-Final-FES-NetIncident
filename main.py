def main():

    print("=================================================")
    print(" NETINCIDENT - GESTOR D'INCIDENCIES INFORMÀTIQUES")
    print("=================================================")

    while True:   ##permet que el menu es repeteixi fins que l'usuari decideixi sortir

        print("\n--- MENU PRINCIPAL ---")
        print("1. Importar incidències des d'un fitxer CSV")
        print("2. Consultar estadístiques generals")
        print("3. Detectar incidències recurrents")
        print("4. Consultar la classificació de prioritats")
        print("5. Generar informe")
        print("0. Sortir")

        opcio = input("\nSelecciona una opció: ")

        if opcio == "1":
            print("Has seleccionat importar incidències des d'un fitxer CSV.")
              fitxer = input("Ruta del fitxer CSV: ")
              incidencies = llegir_incidencies(fitxer)

        elif opcio == "2":
            print("Has seleccionat les estadístiques generals.")

        elif opcio == "3":
            print("Has seleccionat les incidències recurrents.")

        elif opcio == "4":
            print("Has seleccionat la classificació de prioritats.")

        elif opcio == "5":
            print("Has seleccionat generar l'informe.")

        elif opcio == "0":
            print("Sortint del programa...")
            break

        else:
            print("Opcio no valida. Torna-ho a provar.")

if __name__ == "__main__":   ##permet que s'executi només si el fitxer s'executa directament, i no quan s'importa
    main()                   ##com a mòdul en un altre fitxer. Indica que quan executem main.py s'ha de cridar la funció main().
