# Programa que llegeix les dades d'un .CSV i verifica si són correctes
import csv
from datetime import datetime
from incidencia import Incidencia, PUNTS_GRAVETAT

COLUMNES = ["id", "data", "equip", "tipus", "gravetat", "durada", "estat"]
TIPUS_VALIDS = ["Desconnexió", "Lentitud", "Pèrdua de paquets", "Caiguda de servei", "Error de configuració"]
ESTATS_VALIDS = ["resolta", "pendent", "en curs"]


def validar_fila(fila):
    errors = []
    for columna in COLUMNES:
        valor = fila[columna] or ""
        if columna != "durada" and valor.strip() == "":
            errors.append(f"El camp '{columna}' no té dades.")

    # Això assegura que el format de la data sigui correcte (AAAA-MM-DD)
    try:
        datetime.strptime(fila["data"], "%Y-%m-%d")
    except (ValueError, TypeError):
        errors.append(f"Data no vàlida: '{fila['data']}' (format AAAA-MM-DD)")

    if fila["tipus"] not in TIPUS_VALIDS:
        errors.append(f"Tipus no vàlid: '{fila['tipus']}'")

    if fila["gravetat"] not in PUNTS_GRAVETAT:
        errors.append(f"Gravetat no vàlida: '{fila['gravetat']}'")

    if fila["estat"] not in ESTATS_VALIDS:
        errors.append(f"Estat no vàlid: '{fila['estat']}'")

    # La durada pot estar buida, però si hi ha alguna cosa ha de ser un número
    durada = (fila["durada"] or "").strip()
    if durada != "":
        try:
            float(durada)
        except ValueError:
            errors.append(f"Durada no vàlida: '{durada}' (ha de ser un número)")

    return errors


def llegir_incidencies(fitxer):
    incidencies = []

    try:
        with open(fitxer, encoding="utf-8") as f:
            lector = csv.DictReader(f)

            if lector.fieldnames != COLUMNES:
                print(f"Les columnes del CSV han de ser: {COLUMNES}")
                return incidencies

            # La fila 1 és la capçalera, així que les dades comencen a la 2
            for num_fila, fila in enumerate(lector, start=2):
                errors = validar_fila(fila)

                if errors:
                    print(f"Fila {num_fila} ignorada:")
                    for error in errors:
                        print(f"  - {error}")
                else:
                    durada = fila["durada"].strip()
                    incidencia = Incidencia(
                        fila["id"],
                        datetime.strptime(fila["data"], "%Y-%m-%d").date(),
                        fila["equip"],
                        fila["tipus"],
                        fila["gravetat"],
                        float(durada) if durada != "" else None,
                        fila["estat"],
                    )
                    incidencies.append(incidencia)

    except FileNotFoundError:
        print(f"No s'ha trobat el fitxer '{fitxer}'.")

    return incidencies