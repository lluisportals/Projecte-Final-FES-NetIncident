from datetime import date
from dataclasses import dataclass

PUNTS_GRAVETAT = {"baixa": 1, "mitjana": 2, "alta": 3}

@dataclass
class Incidencia:
    data: date
    equip: str
    tipus: str
    gravetat: str
    durada: float
    estat: str

def puntuacio(self):
    return PUNTS_GRAVETAT[self.gravetat]