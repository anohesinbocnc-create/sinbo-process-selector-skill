"""Tests for scripts/sinbo_process_selector.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_process_selector as sps  # noqa: E402


class TestSelect(unittest.TestCase):
    def test_1000_al_tight(self):
        r = sps.select(1000, "al", 0.05)
        ids = [e["id"] for e in r["eligible"]]
        self.assertIn("cnc", ids)
        self.assertIn("stamping", ids)
        self.assertNotIn("die-casting", ids)       # qty too low
        self.assertNotIn("injection-molding", ids)  # material

    def test_5000_al_loose(self):
        ids = [e["id"] for e in sps.select(5000, "al", 0.3)["eligible"]]
        self.assertIn("die-casting", ids)
        self.assertIn("cnc", ids)
        self.assertIn("metal-3d-printing", ids)

    def test_100_plastic(self):
        ids = [e["id"] for e in sps.select(100, "plastic", 0.2)["eligible"]]
        self.assertIn("vacuum-casting", ids)
        self.assertIn("rapid-tooling", ids)
        self.assertNotIn("injection-molding", ids)

    def test_500000_steel_loose(self):
        ids = [e["id"] for e in sps.select(500000, "steel", 0.2)["eligible"]]
        self.assertIn("stamping", ids)
        self.assertIn("cold-heading", ids)
        self.assertNotIn("cnc", ids)  # above typical CNC range

    def test_reasons(self):
        r = sps.select(100, "plastic", 0.05)
        rej = {x["id"]: " ".join(x["reasons"]) for x in r["rejected"]}
        self.assertIn("tolerance", rej.get("injection-molding", ""))

    def test_unknown_material(self):
        with self.assertRaises(SystemExit):
            sps.select(10, "unobtanium", 0.1)


class TestShow(unittest.TestCase):
    def test_show(self):
        p = sps.show("die-casting")
        self.assertEqual(p["tol"], 0.15)
        self.assertIn("al", p["mats"])

    def test_unknown_process(self):
        with self.assertRaises(SystemExit):
            sps.show("teleport")


class TestCLI(unittest.TestCase):
    def test_select_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sps.main(["select", "--qty", "1000", "--material", "al", "--tol", "0.05", "--json"])
        self.assertEqual(rc, 0)
        d = json.loads(buf.getvalue())
        self.assertIn("cnc", [e["id"] for e in d["eligible"]])

    def test_select_text(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sps.main(["select", "--qty", "1000", "--material", "al", "--tol", "0.05"])
        self.assertEqual(rc, 0)
        self.assertIn("ELIGIBLE", buf.getvalue())


if __name__ == "__main__":
    unittest.main()