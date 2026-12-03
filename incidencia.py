
from dataclasses import dataclass
from datetime import date

PUNTS_GRAVETAT = {"baixa": 1, "mitjana": 2, "alta": 3}


@dataclass
class Incidencia:
    id: str
    data: date
    equip: str
    tipus: str
    gravetat: str
    durada: float | None
    estat: str

    def puntuacio(self):
        return PUNTS_GRAVETAT[self.gravetat]
