"""Test di senzafronzoli: trova i segni noti, lascia in pace le pagine pulite, archivio coerente."""
import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
SKILL = RADICE / "skills" / "senzafronzoli"
SCRIPT = SKILL / "scripts" / "fronzoli.py"


def lancia(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args, "--json"], capture_output=True, text=True)
    return r.returncode, json.loads(r.stdout)


class Fronzoli(unittest.TestCase):
    def test_dashboard_vibecodata(self):
        codice, d = lancia(str(RADICE / "esempi" / "prima.html"))
        self.assertEqual(codice, 1)
        trovati = {x["id"] for x in d["dettaglio"]}
        for atteso in ("gradiente-viola", "testo-gradiente", "bagliore", "vetro", "maiuscoletto", "pesi-estremi",
                       "pulsazione", "scintille", "emoji-ui", "raggi-enormi", "saluto", "esclamazioni"):
            self.assertIn(atteso, trovati)

    def test_dashboard_pulita(self):
        codice, d = lancia(str(RADICE / "esempi" / "dopo.html"))
        self.assertEqual((codice, d["segni"]), (0, 0), d["dettaglio"])

    def test_frasi_italiane(self, ):
        testo = RADICE / "tests" / "_testo.md"
        testo.write_text("Benvenuti nel nostro salone. Passione e professionalità a 360 gradi.\n"
                         "Non solo tagli, ma anche barba. Scopri di più!!\n", encoding="utf-8")
        try:
            _, d = lancia(str(testo), "--solo", "testi")
        finally:
            testo.unlink()
        estratti = " ".join(x["estratto"].lower() for x in d["dettaglio"])
        for atteso in ("benvenuti nel nostro", "passione e professionalità", "a 360 gradi", "scopri di più", "!!"):
            self.assertIn(atteso, estratti)
        self.assertIn("non-solo-ma", {x["id"] for x in d["dettaglio"]})

    def test_archivio_frasi_ben_formato(self):
        with open(SKILL / "dati" / "frasi.csv", newline="", encoding="utf-8") as f:
            righe = list(csv.reader(f))
        self.assertEqual(righe[0], ["frase", "categoria", "perche", "alternativa"])
        for r in righe[1:]:
            self.assertEqual(len(r), 4, r)
            self.assertTrue(all(x.strip() for x in r), r)
        frasi = [r[0] for r in righe[1:]]
        self.assertEqual(len(frasi), len(set(frasi)), "frasi duplicate")


if __name__ == "__main__":
    unittest.main()
