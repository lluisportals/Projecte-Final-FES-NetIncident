from datetime import date
from informes import generar_informe
from dades import llegir_incidencies
from analisi import calcular_estadistiques, calcular_recurrencies, calcular_prioritats

incidencies = llegir_incidencies("incidencies.csv")
data_referencia = date(2026, 12, 17)

print("ESTADISTIQUES:")
print(calcular_estadistiques(incidencies))

print("RECURRENCIES:")
print(calcular_recurrencies(incidencies, 3, data_referencia))

print("PRIORITATS:")
print(calcular_prioritats(incidencies, data_referencia))

generar_informe(incidencies, 3, data_referencia)