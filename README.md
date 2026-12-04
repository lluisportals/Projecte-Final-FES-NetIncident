# NetIncident

**Gestor d'incidències informàtiques per a xarxes de telecomunicacions**

Projecte final de l'assignatura **Fonaments d'Enginyeria del Software (FES)** del Grau en Enginyeria de Sistemes i Electrònica de Telecomunicacions — Universitat Autònoma de Barcelona (UAB).

> 🚧 **Estat del projecte:** en desenvolupament.
---

## Descripció

NetIncident és una aplicació de consola escrita en Python que permet carregar un registre d'incidències d'una xarxa informàtica (routers, switchs, etc.) des d'un fitxer CSV, validar-ne les dades i extreure'n informació útil per a l'equip d'operacions:

- **Estadístiques generals:** total d'incidències, distribució per tipus i per equip, i durada mitjana de les incidències resoltes.
- **Detecció d'incidències recurrents:** equips que acumulen incidències per sobre d'un llindar dins d'una finestra de temps.
- **Classificació de prioritats:** ordenació dels equips segons la gravetat de les seves incidències recents.
- **Generació d'informes** a partir dels resultats de l'anàlisi.

## Model de dades

Cada incidència es representa amb la classe `Incidencia` (un `dataclass` definit a `incidencia.py`):

| Camp       | Tipus           | Descripció                                          |
|------------|-----------------|-----------------------------------------------------|
| `id`       | `str`           | Identificador de la incidència (p. ex. `INC001`)    |
| `data`     | `date`          | Data en què s'ha produït                            |
| `equip`    | `str`           | Equip afectat (p. ex. `Router_01`)                  |
| `tipus`    | `str`           | Tipus d'incidència (p. ex. `Desconnexió`, `Lentitud`) |
| `gravetat` | `str`           | `baixa`, `mitjana` o `alta`                         |
| `durada`   | `float \| None` | Durada en minuts; `None` si encara no està resolta  |
| `estat`    | `str`           | Estat de la incidència (p. ex. `resolta`, `pendent`) |

La gravetat es converteix en una puntuació numèrica mitjançant `PUNTS_GRAVETAT`:

| Gravetat  | Punts |
|-----------|:-----:|
| `baixa`   | 1     |
| `mitjana` | 2     |
| `alta`    | 3     |

## Estructura del repositori

```
.
├── main.py             # Punt d'entrada: menú interactiu per consola
├── incidencia.py       # Classe Incidencia i puntuació de gravetat
├── dades.py            # Lectura i validació del CSV (en desenvolupament)
├── analisi.py          # Estadístiques, recurrències i prioritats
├── informes.py         # Generació d'informes (pendent)
├── prova_analisi.py    # Script de prova per a calcular_estadistiques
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
 NETINCIDENT - GESTOR D'INCIDÈNCIES INFORMÀTIQUES
=================================================

--- MENU PRINCIPAL ---
1. Importar incidències des d'un fitxer CSV
2. Consultar estadístiques generals
3. Detectar incidències recurrents
4. Consultar la classificació de prioritats
5. Generar informe
0. Sortir
```

### Prova de l'anàlisi estadística

Per comprovar el càlcul d'estadístiques amb un petit conjunt d'incidències d'exemple:

```bash
python prova_analisi.py
```

Això mostra per pantalla un diccionari amb el total d'incidències, el recompte per tipus i per equip, i la durada mitjana de les resoltes.

## Estat de la implementació

| Mòdul / funcionalitat                         | Estat            |
|-----------------------------------------------|------------------|
| Menú principal interactiu (`main.py`)         | ✅ Fet (les opcions encara no estan connectades als mòduls) |
| Model `Incidencia` i puntuació de gravetat    | ✅ Fet           |
| `calcular_estadistiques` (`analisi.py`)       | ✅ Fet i provat amb `prova_analisi.py` |
| Lectura i validació del CSV (`dades.py`)      | 🛠️ En curs       |
| `calcular_recurrencies` (`analisi.py`)        | ⏳ Pendent        |
| `calcular_prioritats` (`analisi.py`)          | ⏳ Pendent        |
| Generació d'informes (`informes.py`)          | ⏳ Pendent        |

## Autoria
Projecte desenvolupat per Elga González, Anna Hoya i Lluís Portals.

