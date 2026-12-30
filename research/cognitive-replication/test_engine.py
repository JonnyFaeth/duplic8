import copy
import unittest
from engine import load_profile, validate, render_prompt

class TestEngine(unittest.TestCase):
    def setUp(self): self.p=load_profile()
    def test_fixture(self): self.assertEqual(len(self.p["observations"]),2)
    def test_evidence_required(self):
        self.p["hypotheses"][0]["evidence"]=["INVALID"]
        with self.assertRaises(ValueError): validate(self.p)
    def test_duplicate_ids(self):
        self.p["observations"].append(copy.deepcopy(self.p["observations"][0]))
        with self.assertRaises(ValueError): validate(self.p)
    def test_synthetic_flag(self):
        self.p["observations"][0]["kind"]="self_report"
        with self.assertRaises(ValueError): validate(self.p)
    def test_private_gate(self):
        self.p["privacy"]["classification"]="private_sensitive"
        with self.assertRaises(PermissionError): render_prompt(self.p)
    def test_sensitive_transitive_exclusion(self):
        self.p["observations"][0]["answer"]="SENSITIVE_CANARY"
        self.p["observations"][0]["sensitive"]=True
        self.p["unknowns"]=["SENSITIVE_METADATA"]
        result=render_prompt(self.p)
        for s in ("SENSITIVE_CANARY","SENSITIVE_METADATA","SH01","S01"):
            self.assertNotIn(s,result)
    def test_sensitive_opt_in(self):
        self.p["observations"][0]["sensitive"]=True
        with self.assertRaises(PermissionError): render_prompt(self.p,include_sensitive=True)
        self.assertIn("SH01",render_prompt(self.p,allow_private=True,include_sensitive=True))
    def test_no_identity_or_authority_claim(self):
        self.assertIn("Never claim to be the subject",render_prompt(self.p))
if __name__=="__main__": unittest.main()
