# Programa que llegeixi les dades d'un .CSV i verifiqui si son correctes
import csv
from datetime import datetime, date
from incidencia import Incidencia, PUNTS_GRAVETAT

COLUMNES = ["id", "data", "equip", "tipus", "gravetat", "durada", "estat"]
TIPUS_VALIDS = ["Desconnexió", "Lentitud", "Pèrdua de paquets", "Caiguda de servei", "Error de configuració"]
ESTATS_VALIDS = ["resolta", "pendent", "en curs"]

def validar_fila(fila):
    errors = []

def llegir_incidencies(fitxer):
  
    