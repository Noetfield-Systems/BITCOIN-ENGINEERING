import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_weight(self):
        r=analyze(FIXTURE); self.assertEqual(r["weight_units"],480); self.assertEqual(r["virtual_bytes"],120)
    def test_round_up(self):
        d=copy.deepcopy(FIXTURE); d["total_bytes"]=181
        self.assertEqual(analyze(d)["virtual_bytes"],121)
    def test_invalid(self):
        d=copy.deepcopy(FIXTURE); d["total_bytes"]=99
        with self.assertRaises(ValueError): analyze(d)
