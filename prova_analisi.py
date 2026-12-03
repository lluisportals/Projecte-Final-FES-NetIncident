
from datetime import date
from incidencia import Incidencia
from analisi import calcular_estadistiques

incidencies = [
    Incidencia("INC001", date(2026, 11, 15), "Router_01", "Desconnexió", "alta", 45, "resolta"),
    Incidencia("INC002", date(2026, 11, 16), "Switch_02", "Lentitud", "mitjana", 30, "resolta"),
    Incidencia("INC003", date(2026, 11, 17), "Router_01", "Desconnexió", "alta", None, "pendent")
]

resultats = calcular_estadistiques(incidencies)
print(resultats)
