# NetIncident

**Gestor d'incidències informàtiques per a xarxes de telecomunicacions**

Projecte final de l'assignatura **Fonaments d'Enginyeria del Software (FES)** del Grau en Enginyeria de Sistemes i Electrònica de Telecomunicacions — Universitat Autònoma de Barcelona (UAB).

> 🚧 **Estat del projecte:** versió beta funcional (Lliurament 3). Pendent de millores de cara a l'entrega final.

---

## Descripció

NetIncident és una aplicació de consola escrita en Python que permet carregar un registre d'incidències d'una xarxa informàtica (routers, switchs, firewalls, etc.) des d'un fitxer CSV, validar-ne les dades i extreure'n informació útil per a l'equip d'operacions:

- **Estadístiques generals:** total d'incidències, distribució per tipus i per equip, i durada mitjana de les incidències resoltes.
- **Detecció d'incidències recurrents:** equips que acumulen incidències per sobre d'un llindar dins d'una finestra de temps (per defecte, 30 dies abans de la data de referència).
- **Classificació de prioritats:** ordenació dels equips segons la suma de puntuacions de gravetat de les seves incidències recents.
- **Generació d'informes:** informe complet en format `.txt` amb tots els resultats de l'anàlisi.

## Model de dades

Cada incidència es representa amb la classe `Incidencia` (un `dataclass` definit a `incidencia.py`):

| Camp       | Tipus           | Descripció                                              |
|------------|-----------------|---------------------------------------------------------|
| `id`       | `str`           | Identificador de la incidència (p. ex. `INC001`)        |
| `data`     | `date`          | Data en què s'ha produït                                |
| `equip`    | `str`           | Equip afectat (p. ex. `Router_01`)                      |
| `tipus`    | `str`           | Un de: `Desconnexió`, `Lentitud`, `Pèrdua de paquets`, `Caiguda de servei`, `Error de configuració` |
| `gravetat` | `str`           | `baixa`, `mitjana` o `alta`                             |
| `durada`   | `float \| None` | Durada en minuts; `None` si no està informada           |
| `estat`    | `str`           | `resolta`, `pendent` o `en curs`                        |

La gravetat es converteix en una puntuació numèrica mitjançant `PUNTS_GRAVETAT`:

| Gravetat  | Punts |
|-----------|:-----:|
| `baixa`   | 1     |
| `mitjana` | 2     |
| `alta`    | 3     |

## Format del fitxer CSV

El CSV ha de tenir exactament aquestes columnes, en aquest ordre i amb codificació UTF-8:

```
id,data,equip,tipus,gravetat,durada,estat
INC001,2026-09-01,Firewall_04,Caiguda de servei,baixa,,pendent
INC002,2026-09-01,Switch_05,Lentitud,mitjana,157.7,resolta
```

- La **data** ha de tenir el format `AAAA-MM-DD`.
- La **durada** pot quedar buida, però si hi ha un valor ha de ser un número.
- Les files amb errors (camps buits, data, tipus, gravetat o estat no vàlids) s'ignoren i es mostra per pantalla el motiu de cada error.

El repositori inclou `incidencies.csv`, un fitxer d'exemple amb **320 incidències sintètiques** que simulen tres mesos de registres d'una empresa (generat amb eines d'IA, ja que no s'han pogut obtenir dades reals).

## Estructura del repositori

```
.
├── main.py             # Punt d'entrada: menú interactiu per consola
├── incidencia.py       # Classe Incidencia i puntuació de gravetat
├── dades.py            # Lectura i validació del CSV
├── analisi.py          # Estadístiques, recurrències i prioritats
├── informes.py         # Generació de l'informe en format .txt
├── incidencies.csv     # Dades d'exemple (320 incidències sintètiques)
├── informe.txt         # Exemple d'informe generat
├── prova_analisi.py    # Prova de l'anàlisi amb un conjunt petit d'incidències
├── prova_csv.py        # Prova del flux complet amb incidencies.csv
└── README.md
```

## Requisits

- **Python 3.10 o superior** (s'utilitza la sintaxi `float | None` als tipus).
- Només es fan servir mòduls de la biblioteca estàndard (`csv`, `dataclasses`, `datetime`); no cal instal·lar dependències externes.

## Instal·lació i execució

```bash
# 1. Clona el repositori
git clone https://github.com/lluisportals/Projecte-Final-FES-NetIncident.git
cd Projecte-Final-FES-NetIncident

# 2. Executa l'aplicació
python main.py
```

En iniciar-se, es mostra el menú principal:

```
=================================================
 NETINCIDENT - GESTOR D'INCIDENCIES INFORMÀTIQUES
=================================================

--- MENU PRINCIPAL ---
1. Importar incidències des d'un fitxer CSV
2. Consultar estadístiques generals
3. Detectar incidències recurrents
4. Consultar la classificació de prioritats
5. Generar informe
0. Sortir
```

### Ús

1. Tria l'opció **1** i introdueix la ruta del fitxer CSV (p. ex. `incidencies.csv`). Fins que no hi hagi incidències carregades, la resta d'opcions no estan disponibles.
2. Tria l'opció **2** per veure les estadístiques generals.
3. Tria l'opció **3** i indica el llindar de recurrència (nombre mínim d'aparicions) i la data de referència (`AAAA-MM-DD`) per veure els equips amb incidències recurrents en els últims 30 dies.
4. Tria l'opció **4** i indica la data de referència per veure la classificació d'equips per puntuació de gravetat dels últims 30 dies.
5. Tria l'opció **5** per generar `informe.txt` (et demanarà el llindar i la data de referència).
6. Tria l'opció **0** per sortir.

### Proves

```bash
# Anàlisi amb un petit conjunt d'incidències d'exemple
python prova_analisi.py

# Flux complet: llegeix incidencies.csv, mostra els resultats i genera informe.txt
python prova_csv.py
```

## Estat de la implementació

| Mòdul / funcionalitat                              | Estat |
|----------------------------------------------------|-------|
| Menú principal interactiu (`main.py`)              | ✅ Fet i connectat a tots els mòduls |
| Model `Incidencia` i puntuació de gravetat         | ✅ Fet |
| Lectura i validació del CSV (`dades.py`)           | ✅ Fet |
| `calcular_estadistiques` (`analisi.py`)            | ✅ Fet |
| `calcular_recurrencies` (`analisi.py`)             | ✅ Fet |
| `calcular_prioritats` (`analisi.py`)               | ✅ Fet |
| Generació d'informes (`informes.py`)               | ✅ Fet |
| Fitxer CSV d'exemple (`incidencies.csv`)           | ✅ Fet |

## Feina pendent

- Evitar haver d'introduir la ruta completa del CSV cada vegada que es vol fer una anàlisi.
- Gestionar més formats d'entrada per a les dates (ara només s'accepta `AAAA-MM-DD`).
- Ampliar o ordenar millor alguna funció d'anàlisi i la presentació dels resultats.
- Crear una interfície gràfica.

## Autoria

Projecte desenvolupat per Elga González, Anna Hoya i Lluís Portals.
