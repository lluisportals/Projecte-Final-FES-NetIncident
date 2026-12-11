# Programa que llegeixi les dades d'un .CSV i verifiqui si son correctes
import csv
from datetime import datetime, date
from incidencia import Incidencia, PUNTS_GRAVETAT

COLUMNES = ["id", "data", "equip", "tipus", "gravetat", "durada", "estat"]
TIPUS_VALIDS = ["Desconnexió", "Lentitud", "Pèrdua de paquets", "Caiguda de servei", "Error de configuració"]
ESTATS_VALIDS = ["resolta", "pendent", "en curs"]

def validar_fila(fila):
    errors = []
    for columna in COLUMNES:
        if columna =! "durada" and fila[columna].strip() == "":
            errors.append(f"El camp '{columna}' no té dades.")
    
    # Això assegura que el format de la data sigui correcte (AAAA-MM-DD)
    try:
        datetime.strptime(fila["data"], "%Y-%m-%d")
    except ValueError:
        errors.append(f"Data no vàlida: '{fila['data']}' (format AAAA-MM-DD)")
 
    if fila["tipus"] not in TIPUS_VALIDS:
        errors.append(f"Tipus no vàlid: '{fila['tipus']}'")
 
    if fila["gravetat"] not in PUNTS_GRAVETAT:
        errors.append(f"Gravetat no vàlida: '{fila['gravetat']}'")
 
    if fila["estat"] not in ESTATS_VALIDS:
        errors.append(f"Estat no vàlid: '{fila['estat']}'")

def llegir_incidencies(fitxer):
    incidencies = []

def 
