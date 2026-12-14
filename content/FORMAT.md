# Spielformat `kepler-adventure/1`

Eine JSON-Datei beschreibt das ganze Spiel als Zustände (States) mit Übergängen.

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `format` | ja | immer `"kepler-adventure/1"` |
| `titel` | ja | Name des Spiels |
| `start` | ja | ID des ersten States |
| `states` | ja | Objekt: ID → State |

Ein State:

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `text` | ja | Beschreibung |
| `art` | nein | ASCII-Art, eine Zeichenkette pro Zeile. `\` wird in JSON als `\\` geschrieben. |
| `optionen` | genau eines von beiden | Liste aus `{"label": "...", "ziel": "state-id"}` |
| `ende` | genau eines von beiden | `"gewonnen"` oder `"verloren"` |

Prüfen: `python pruefe_spiel.py content/meinspiel.json`

## Prompt für eine KI (z. B. Copilot Chat)

> Erzeuge ein Textadventure auf Deutsch als JSON im Format unten. Thema: …  
> 15 bis 25 States, je 2 bis 3 Optionen, mindestens 1 gewonnenes und 3 verlorene Enden. Jede `ziel`-ID muss existieren, jeder State muss vom Start erreichbar sein. Bei 5 States zusätzlich `art` (höchstens 8 Zeilen, 40 Zeichen breit, `\` als `\\`). Jugendfrei. Gib nur das JSON aus.  
> (Darunter die Tabellen aus dieser Datei und den Inhalt von `schulhaus.json` einfügen.)
