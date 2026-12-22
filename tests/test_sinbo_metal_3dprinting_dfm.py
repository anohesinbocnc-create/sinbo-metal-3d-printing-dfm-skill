"""Tests for scripts/sinbo_metal_3dprinting_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_metal_3dprinting_dfm as sm3  # noqa: E402


class TestOverhang(unittest.TestCase):
    def test_30_needs_support(self):
        self.assertEqual(sm3.overhang(30)["verdict"], "needs support")

    def test_45_self_supporting(self):
        self.assertEqual(sm3.overhang(45)["verdict"], "self-supporting")

    def test_60(self):
        self.assertEqual(sm3.overhang(60)["verdict"], "self-supporting")


class TestWallHole(unittest.TestCase):
    def test_ti_too_thin(self):
        self.assertEqual(sm3.wall(0.3, "ti")["verdict"], "too thin")

    def test_ti_thin(self):
        self.assertEqual(sm3.wall(0.6, "ti")["verdict"], "thin")

    def test_ok(self):
        self.assertEqual(sm3.wall(1.0, "al")["verdict"], "ok")

    def test_hole_too_small(self):
        self.assertEqual(sm3.hole(0.4)["verdict"], "too small")

    def test_hole_caution(self):
        self.assertEqual(sm3.hole(0.6)["verdict"], "caution")

    def test_hole_ok(self):
        self.assertEqual(sm3.hole(1.0)["verdict"], "ok")


class TestToleranceEscape(unittest.TestCase):
    def test_post_machining(self):
        r = sm3.tolerance(80, 0.05)
        self.assertEqual(r["verdict"], "post-machining")
        self.assertTrue(r["warnings"])

    def test_as_built_ok(self):
        self.assertEqual(sm3.tolerance(80, 0.2)["verdict"], "as-built ok")

    def test_small_cap(self):
        self.assertEqual(sm3.tolerance(30, 0.15)["as_built_tol_mm"], 0.1)

    def test_large_cap(self):
        self.assertEqual(sm3.tolerance(300, 0.3)["as_built_tol_mm"], 0.3)

    def test_escape(self):
        self.assertEqual(sm3.escape(1.5)["verdict"], "too small")
        self.assertEqual(sm3.escape(2.5)["verdict"], "caution")
        self.assertEqual(sm3.escape(4)["verdict"], "ok")


class TestCLI(unittest.TestCase):
    def test_overhang_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sm3.main(["overhang", "--angle", "30", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "needs support")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sm3.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("AM-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()