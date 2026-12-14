"""
Unit Tests fuer Modul inf-07-algorithmen-python-basics
Schueler:innen koennen diese Tests lokal mit 'pytest' oder 'python -m unittest' ausfuehren.
"""
import unittest
import sys
import os

# Pfad zu src sicherstellen
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.grundlagen import (
    begruessung,
    ist_volljaehrig,
    berechne_mittelwert,
    filtere_gerade_zahlen,
    ratespiel_hinweis,
)

class TestGrundlagen(unittest.TestCase):
    def test_begruessung(self):
        self.assertEqual(begruessung("Anna"), "Hallo Anna, willkommen am BRG Kepler!")
        self.assertEqual(begruessung("  Max  "), "Hallo Max, willkommen am BRG Kepler!")
        self.assertEqual(begruessung(""), "Hallo Gast, willkommen am BRG Kepler!")

    def test_ist_volljaehrig(self):
        self.assertTrue(ist_volljaehrig(18))
        self.assertTrue(ist_volljaehrig(21))
        self.assertFalse(ist_volljaehrig(17))
        self.assertFalse(ist_volljaehrig(0))

    def test_berechne_mittelwert(self):
        self.assertEqual(berechne_mittelwert([10.0, 20.0, 30.0]), 20.0)
        self.assertEqual(berechne_mittelwert([5.0]), 5.0)
        self.assertEqual(berechne_mittelwert([]), 0.0)

    def test_filtere_gerade_zahlen(self):
        self.assertEqual(filtere_gerade_zahlen([1, 2, 3, 4, 5, 6]), [2, 4, 6])
        self.assertEqual(filtere_gerade_zahlen([1, 3, 5]), [])
        self.assertEqual(filtere_gerade_zahlen([]), [])

    def test_ratespiel_hinweis(self):
        self.assertEqual(ratespiel_hinweis(42, 20), "zu niedrig")
        self.assertEqual(ratespiel_hinweis(42, 50), "zu hoch")
        self.assertEqual(ratespiel_hinweis(42, 42), "richtig")

if __name__ == '__main__':
    unittest.main()
