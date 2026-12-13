import unittest
from pedigree import Animal, BreedingRecord


class TestPedigreeTree(unittest.TestCase):
    def setUp(self):
        self.sire = Animal("ID-01", "Alpha", "M")
        self.dam = Animal("ID-02", "Beta", "F")
        self.child = Animal("ID-03", "Gamma", "M", sire=self.sire, dam=self.dam)

    def test_lineage_structure(self):
        lineage = self.child.get_lineage(depth=1)
        self.assertEqual(lineage["ring_id"], "ID-03")
        self.assertEqual(lineage["sire"]["name"], "Alpha")
        self.assertEqual(lineage["dam"]["name"], "Beta")

    def test_hatch_date_calculation(self):
        record = BreedingRecord("PAIR-01", self.sire, self.dam)
        hatch = record.estimate_hatch_date("2026-12-01", incubation_days=14)
        self.assertEqual(hatch, "2026-12-15")


if __name__ == "__main__":
    unittest.main()
