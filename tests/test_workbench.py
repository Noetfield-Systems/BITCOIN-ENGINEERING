import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_savings(self):
        r=evaluate(FIXTURE); self.assertEqual(r["baseline"]["vbytes"],240); self.assertEqual(r["candidate"]["vbytes"],180); self.assertEqual(r["estimated_savings_sats"],300)
    def test_noncomparable(self):
        d=copy.deepcopy(FIXTURE); d["candidate"][0]["payment_outputs"]=3
        with self.assertRaises(ValueError): evaluate(d)
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["baseline"]*=2
        with self.assertRaises(ValueError): evaluate(d)
