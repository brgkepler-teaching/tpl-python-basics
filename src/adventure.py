"""Aufgabe 7.4: Spiel-Engine für kepler-adventure/1."""
import json
import sys


def lade_spiel(pfad: str) -> dict:
    """Liest die JSON-Datei (UTF-8) und gibt sie als dict zurueck."""
    raise NotImplementedError


def waehle(state: dict, eingabe: str) -> str | None:
    """Gibt die Ziel-ID zur Eingabe "1", "2", ... zurueck, sonst None."""
    raise NotImplementedError


def zeige(state: dict) -> None:
    """Gibt art (falls vorhanden), text und die nummerierten Optionen aus."""
    raise NotImplementedError


def spiele(spiel: dict) -> None:
    """Schleife vom Start-State bis zu einem State mit "ende"."""
    raise NotImplementedError


if __name__ == "__main__":
    pfad = sys.argv[1] if len(sys.argv) > 1 else "content/schulhaus.json"
    spiele(lade_spiel(pfad))
