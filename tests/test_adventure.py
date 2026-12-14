import os
import sys
import unittest

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, WURZEL)

from src.adventure import lade_spiel, waehle  # noqa: E402

STATE = {"text": "x", "optionen": [{"label": "a", "ziel": "eins"}, {"label": "b", "ziel": "zwei"}]}


class TestAdventure(unittest.TestCase):
    def test_lade_spiel(self):
        spiel = lade_spiel(os.path.join(WURZEL, "content", "schulhaus.json"))
        self.assertEqual(spiel["start"], "klasse")

    def test_waehle(self):
        self.assertEqual(waehle(STATE, "1"), "eins")
        self.assertEqual(waehle(STATE, "2"), "zwei")

    def test_falsche_eingabe(self):
        for eingabe in ("0", "3", "-1", "abc", ""):
            self.assertIsNone(waehle(STATE, eingabe))


if __name__ == "__main__":
    unittest.main()
