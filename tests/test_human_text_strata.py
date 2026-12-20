"""Offline unit tests for human-text-strata."""

from __future__ import annotations

import ast
import contextlib
import io
import json
import pathlib
import unittest

from human_text_strata import (
    ERA_REPOS,
    cosine_sim,
    gutenberg_cone_monotonic,
    kaleidoscope_centroid,
    route_slide_bank,
    verify_all_4_era_vaults,
)
from human_text_strata.cli import main as cli_main

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestHumanTextStrata(unittest.TestCase):
    """Verify Kaleidoscope variance cancellation, two-sided cone checks, routing, and 4-era vaults."""

    def test_kaleidoscope_cancels_orthogonal_witness_bias(self) -> None:
        """Confirm averaging orthogonal biased witnesses recovers the true invariant direction."""
        truth = [1.0, 0.0, 0.0, 0.0]
        witnesses = [
            [0.7, 0.7, 0.0, 0.0],
            [0.7, -0.7, 0.0, 0.0],
            [0.7, 0.0, 0.7, 0.0],
            [0.7, 0.0, -0.7, 0.0],
        ]
        single = sum(cosine_sim(w, truth) for w in witnesses) / len(witnesses)
        kal = cosine_sim(kaleidoscope_centroid(witnesses), truth)
        self.assertGreater(kal, single + 0.25)
        self.assertAlmostEqual(kal, 1.0, places=9)

    def test_two_sided_cone_and_slide_bank_router(self) -> None:
        """Confirm monotonic two-sided Gutenberg cone validator and nearest-bank router."""
        self.assertTrue(gutenberg_cone_monotonic([1.0, 0.9, 0.8], [1.0, 0.85, 0.7]))
        self.assertFalse(gutenberg_cone_monotonic([1.0, 0.9, 0.95], [1.0, 0.85, 0.7]))
        banks = {"era01": [1.0, 0.0], "era02": [0.0, 1.0]}
        name, sim = route_slide_bank([0.1, 0.95], banks)
        self.assertEqual(name, "era02")
        self.assertGreater(sim, 0.99)

    def test_cli_4era_vaults_and_hygiene(self) -> None:
        """Confirm 4/4 era PREREG SHA pins match, CLI exits 0, and PEP 257 / clean paths."""
        self.assertEqual(len(ERA_REPOS), 4)
        report = verify_all_4_era_vaults(ROOT / "evidence")
        self.assertEqual(report["n_eras"], 4)
        self.assertFalse(report["certifies_zero_unknowns"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli_main(["list-eras"]), 0)
            self.assertEqual(cli_main(["kaleidoscope-demo"]), 0)
        self.assertIn("ERA04", buf.getvalue())
        for p in sorted(ROOT.rglob("*.py")):
            if "__pycache__" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8")
            self.assertNotIn("/home/" + "orwel", txt)
            tree = ast.parse(txt, filename=str(p))
            self.assertIsNotNone(ast.get_docstring(tree), msg=str(p))
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and not node.name.startswith("_"):
                    self.assertIsNotNone(ast.get_docstring(node), msg=f"{p}:{node.name}")


if __name__ == "__main__":
    unittest.main()
