import unittest
from heuristic_baseline import FEATURES, probabilities
def f(v):return {k:v for k in FEATURES}
class TestHeuristic(unittest.TestCase):
    def test_uniform(self):
        self.assertEqual(probabilities({"A":f(1),"B":f(1)}),{"A":0.5,"B":0.5})
    def test_ordering(self):
        p=probabilities({"A":f(0),"B":f(2),"C":f(1)})
        self.assertGreater(p["B"],p["C"])
        self.assertGreater(p["C"],p["A"])
        self.assertAlmostEqual(sum(p.values()),1)
    def test_invalid(self):
        with self.assertRaises(ValueError): probabilities({"A":f(3),"B":f(0)})
    def test_no_profile_features(self):
        a=f(1);a["personal_preference"]=2
        with self.assertRaises(ValueError): probabilities({"A":a,"B":f(1)})
if __name__=="__main__":unittest.main()
