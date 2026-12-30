import copy
import unittest
from benchmark import digest, score

class TestProspectiveBenchmark(unittest.TestCase):
    def setUp(self):
        self.record={"profile_version":"fixture","scenarios":[
            {"id":"F1","prompt":"Choose A or B.","choices":{"A":"A","B":"B"},"probabilities":{"A":0.75,"B":0.25}},
            {"id":"F2","prompt":"Choose C or D.","choices":{"C":"C","D":"D"},"probabilities":{"C":0.4,"D":0.6}}]}
        self.commitment=digest(self.record)
    def test_deterministic_hash(self):
        self.assertEqual(self.commitment,digest(copy.deepcopy(self.record)))
    def test_score_known(self):
        report=score(self.record,{"F1":"A","F2":"C"},self.commitment)
        self.assertEqual(report["top1_accuracy"],0.5)
        self.assertAlmostEqual(report["mean_multiclass_brier"],(0.125+0.72)/2)
        self.assertEqual(report["uniform_accuracy"],0.5)
    def test_changes_rejected(self):
        self.record["scenarios"][0]["probabilities"]={"A":0.5,"B":0.5}
        with self.assertRaises(ValueError):score(self.record,{"F1":"A"},self.commitment)
    def test_missing_excluded(self):
        report=score(self.record,{"F1":None},self.commitment)
        self.assertEqual(report["answered"],0)
        self.assertIsNone(report["top1_accuracy"])
    def test_invalid_probability(self):
        self.record["scenarios"][0]["probabilities"]={"A":0.9,"B":0.9}
        with self.assertRaises(ValueError):digest(self.record)
    def test_unknown_choice(self):
        with self.assertRaises(ValueError):score(self.record,{"F1":"X"},self.commitment)
if __name__=="__main__":unittest.main()
