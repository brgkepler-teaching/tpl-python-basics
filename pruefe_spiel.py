"""Prüft eine Spieldatei im Format kepler-adventure/1. Aufruf: python pruefe_spiel.py datei.json"""
import json
import sys


def pruefe(spiel):
    fehler = []
    states = spiel.get("states", {})
    if spiel.get("format") != "kepler-adventure/1":
        fehler.append("format muss kepler-adventure/1 sein")
    if not spiel.get("titel"):
        fehler.append("titel fehlt")
    if spiel.get("start") not in states:
        fehler.append("start zeigt auf keinen State")
    for sid, s in states.items():
        if not s.get("text"):
            fehler.append(f"{sid}: text fehlt")
        if ("optionen" in s) == ("ende" in s):
            fehler.append(f"{sid}: braucht optionen ODER ende")
        if "ende" in s and s["ende"] not in ("gewonnen", "verloren"):
            fehler.append(f"{sid}: ende muss gewonnen oder verloren sein")
        if "optionen" in s and not s["optionen"]:
            fehler.append(f"{sid}: optionen ist leer")
        for o in s.get("optionen", []):
            if not o.get("label") or o.get("ziel") not in states:
                fehler.append(f"{sid}: Option ohne label oder mit unbekanntem ziel {o.get('ziel')!r}")
    offen, gesehen = [spiel.get("start")], set()
    while offen:
        sid = offen.pop()
        if sid in states and sid not in gesehen:
            gesehen.add(sid)
            offen += [o.get("ziel") for o in states[sid].get("optionen", [])]
    fehler += [f"{sid}: vom Start nicht erreichbar" for sid in states if sid not in gesehen]
    if not any(states[s].get("ende") == "gewonnen" for s in gesehen):
        fehler.append("kein gewonnenes Ende erreichbar")
    return fehler


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Aufruf: python pruefe_spiel.py content/schulhaus.json")
    with open(sys.argv[1], encoding="utf-8") as f:
        probleme = pruefe(json.load(f))
    print("\n".join(probleme) if probleme else "Spieldatei ist in Ordnung.")
    sys.exit(1 if probleme else 0)
