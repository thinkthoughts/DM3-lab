#!/usr/bin/env python3
"""Adversarial tests on copies of the actual cross-project evidence."""
import copy
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("compare_axioms", Path(__file__).with_name("compare_axioms.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

if len(sys.argv) != 4:
    raise SystemExit("usage: test_compare_axioms.py MANIFEST DM3_REPORT LG_CENSUS")
manifest, report = map(mod.load, sys.argv[1:3])
census = Path(sys.argv[3]).read_text(encoding="utf-8")

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.m = copy.deepcopy(manifest)
        self.r = copy.deepcopy(report)
        self.c = census.splitlines()

    def verify(self):
        return mod.compare(self.m, self.r, "\n".join(self.c))

    def reject(self):
        with self.assertRaises(ValueError):
            self.verify()

    def test_01_original(self):
        self.assertEqual(self.verify()["exact_axiom_set_matches"], 149)

    def test_02_order_independence(self):
        self.m["public_declarations"].reverse()
        self.r["targets"].reverse()
        for t in self.r["targets"]:
            t["axioms"].reverse()
        self.c.reverse()
        self.assertEqual(self.verify()["status"], "PASS")

    def test_03_missing_report(self):
        self.r["targets"].pop()
        self.reject()

    def test_04_duplicate_report(self):
        self.r["targets"].append(copy.deepcopy(self.r["targets"][0]))
        self.reject()

    def test_05_wrong_name(self):
        self.r["targets"][0]["name"] = "Unregistered.target"
        self.reject()

    def test_06_disallowed_axiom(self):
        self.r["targets"][0]["axioms"].append("sorryAx")
        self.reject()

    def test_07_allowed_but_wrong_axiom_set(self):
        t = self.r["targets"][0]
        t["axioms"] = ["propext"] if not t["axioms"] else []
        self.reject()

    def test_08_duplicate_axiom(self):
        self.r["targets"][0]["axioms"] = ["propext", "propext"]
        self.reject()

    def test_09_rejected_target(self):
        self.r["targets"][0]["ok"] = False
        self.reject()

    def test_10_wrong_policy(self):
        self.r["allowed_axioms"].pop()
        self.reject()

    def test_11_wrong_candidate(self):
        self.m["candidate_commit"] = "0" * 40
        self.reject()

    def test_12_duplicate_manifest_target(self):
        self.m["public_declarations"][1] = self.m["public_declarations"][0]
        self.reject()

    def test_13_missing_census_record(self):
        self.c.pop(next(i for i,s in enumerate(self.c) if s.startswith("LG007D\t")))
        self.reject()

    def test_14_duplicate_census_record(self):
        self.c.append(next(s for s in self.c if s.startswith("LG007D\t")))
        self.reject()

    def test_15_wrong_owner(self):
        i = next(i for i,s in enumerate(self.c) if s.startswith("LG007D\t"))
        row = self.c[i].split("\t")
        row[1] = "UnknownModule"
        self.c[i] = "\t".join(row)
        self.reject()

    def test_16_wrong_total(self):
        self.c = ["LG007D_TOTAL\t372" if s.startswith("LG007D_TOTAL\t") else s for s in self.c]
        self.reject()

    def test_17_malformed_record(self):
        self.c.append("LG007D\tbroken")
        self.reject()

    def test_18_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "duplicate.json"
            p.write_text('{"ok":false,"ok":true}', encoding="utf-8")
            with self.assertRaises(ValueError):
                mod.load(p)

    def test_19_unexpected_census_text(self):
        self.c.append("unrecognized evidence")
        self.reject()

if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
