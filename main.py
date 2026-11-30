def main():

    print("====================================")
    print("   GESTOR D'INCIDENCIES INFORMÀTIQUES")
    print("====================================")

    while True:   ##permet que el menu es repeteixi fins que l'usuari decideixi sortir

        print("\n--- MENU PRINCIPAL ---")
        print("1. Consultar estadistiques generals")
        print("2. Detectar problemes recurrents")
        print("3. Consultar equips amb mes incidencies")
        print("4. Consultar equips prioritaris")
        print("5. Exportar informe")
        print("0. Sortir")

        opcio = input("\nSelecciona una opcio: ")

        if opcio == "1":
            print("Has seleccionat les estadistiques generals.")

        elif opcio == "2":
            print("Has seleccionat els problemes recurrents.")

        elif opcio == "3":
            print("Has seleccionat els equips amb mes incidencies.")

        elif opcio == "4":
            print("Has seleccionat els equips prioritaris.")

        elif opcio == "5":
            print("Has seleccionat exportar l'informe.")

        elif opcio == "0":
            print("Sortint del programa...")
            break

        else:
            print("Opcio no valida. Torna-ho a provar.")

if __name__ == "__main__":   ##permet que s'executi només si el fitxer s'executa directament, i no quan s'importa
    main()                   ##com a mòdul en un altre fitxer. Indica que quan executem main.py s'ha de cridar la funció main().
