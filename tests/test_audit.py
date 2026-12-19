import unittest
from scripts.audit import audit


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.rows = [
            dict(site="B" if s == "external" else "A", patient_id=s+y, split=s, label=y)
            for s in ("train", "val", "test", "external") for y in "01"
        ]

    def test_valid(self):
        audit(self.rows)

    def test_patient_overlap(self):
        self.rows[2]["patient_id"] = "train0"
        self.assertRaisesRegex(ValueError, "Patient", audit, self.rows)

    def test_site_overlap(self):
        self.rows[-1]["site"] = "A"
        self.assertRaisesRegex(ValueError, "External", audit, self.rows)

    def test_missing_class(self):
        self.assertRaises(ValueError, audit, self.rows[:-1])
