import unittest
from pathlib import Path
from analytics import load,report,metrics
ROOT=Path(__file__).parents[1]
class AnalyticsTests(unittest.TestCase):
    def test_weighted_metrics(self):
        r=report(load(ROOT/"data/workforce.csv"))[0]["overall"]
        self.assertEqual(r["closing_headcount"],77)
        self.assertEqual(r["turnover_pct"],2.68)
        self.assertEqual(r["absence_pct"],2.58)
    def test_no_population(self):
        m=metrics([])
        self.assertIsNone(m["turnover_pct"]);self.assertIsNone(m["absence_pct"])
    def test_department_reconciliation(self):
        for r in report(load(ROOT/"data/workforce.csv")):
            self.assertEqual(sum(d["closing_headcount"] for d in r["departments"]),r["overall"]["closing_headcount"])
