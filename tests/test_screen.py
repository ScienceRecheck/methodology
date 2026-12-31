"""Seeded failures, corroborating examples and genuinely untested inputs."""

import json
import subprocess
import sys
import unittest

from screen import HEADER, binary, compare, parts, proportion, screen, z_two
from verify import ROOT, table

A = ROOT / "example" / "reading-A.tsv"
B = ROOT / "example" / "reading-B.tsv"


class ScreeningTests(unittest.TestCase):
    def test_examples(self):
        report = screen(A, B)
        self.assertEqual((report["total"], report["tested"]), (17, 13))
        expected = {"fits": "EAST WEST TOTAL Z01 B01", "skip": "D01 D02 MEAN Z04",
                    "review": "A01 A02 A03 B02 B03 POOLED Z02 Z03"}
        for label, keys in expected.items():
            found = {r["id"] for r in report["results"] if r["status"] == label}
            self.assertEqual(found, set(keys.split()))
        self.assertNotEqual(*report["sha256"])

    def test_cli_json(self):
        output = subprocess.check_output([sys.executable, "-B", ROOT / "screen.py", A, B, "--json"])
        self.assertEqual(json.loads(output), screen(A, B))

    def test_seeded_changes(self):
        x, y = table(A, HEADER), table(B, HEADER)
        for key, field, correction in [("A01", "c", "16"), ("A02", "c", "33.3"),
                                       ("B02", "c", "0.53"), ("Z02", "b", "0.617")]:
            x[key][field] = correction
            y[key][field] = correction
        self.assertEqual(compare(x, y)["fits"], 9)
        x["WEST"]["b"] = y["WEST"]["b"] = "11"
        self.assertEqual(compare(x, y)["fits"], 8)

    def test_distinct_files_and_readers(self):
        with self.assertRaisesRegex(ValueError, "separate"):
            screen(A, A)
        x, y = table(A, HEADER), table(B, HEADER)
        y["WEST"]["reader"] = "A"
        with self.assertRaisesRegex(ValueError, "one reader"):
            compare(x, y)
        with self.assertRaisesRegex(ValueError, "distinct"):
            compare(x, x)

    def test_alignment(self):
        x, y = table(A, HEADER), table(B, HEADER)
        for key, field in zip(["TOTAL", "WEST", "Z01", "A01"], ["location", "source", "check", "a"]):
            y[key][field] = "changed"
        result = compare(x, dict(reversed(list(y.items()))))
        self.assertEqual(result["skipped"], 8)
        self.assertEqual(compare(y, x)["skipped"], 8)

    def test_percentages(self):
        for k, n, s, flag in [(1, 3, "33", "fits"), (1, 3, "33.0", "review"),
                              (0, 3, "0.00", "fits"), (5, 5, "100", "fits"),
                              (1, 8, "12", "fits"), (1, 8, "13", "fits"),
                              (1, 8, "12,5", "fits"), (6, 5, "120", "review"),
                              (2, 0, "0", "skip")]:
            with self.subTest(k=k, n=n, s=s):
                self.assertEqual(proportion(str(k), str(n), s)[0], flag)
        self.assertIn("double rounding", proportion("14", "301", "4.6")[1])

    def test_count_controls(self):
        self.assertEqual(parts("10", "20", "30")[0], "fits")
        self.assertEqual(parts("10", "20", "31")[0], "review")

    def test_binary_against_enumeration(self):
        # Exhaustive oracle, independent of the reflected monotone search.
        for n in range(2, 23):
            for m in range(11):
                for s in range(9):
                    ok = any(abs(10*k - m*n)*2 <= n and
                             max(0, 2*s-1)**2*n*(n-1) <= 400*k*(n-k) <= (2*s+1)**2*n*(n-1)
                             for k in range(n+1))
                    actual = binary(str(n), f"{m/10:.1f}", f"{s/10:.1f}")[0]
                    self.assertEqual(actual, "fits" if ok else "review", (n, m, s))
        self.assertEqual(binary("1", ".0", ".0")[0], "skip")
        self.assertEqual(binary("100", ".99", ".10")[0], "fits")

    def test_percent_against_integer_distances(self):
        for n in range(1, 14):
            for k in range(n+1):
                for pct in range(101):
                    status, _ = proportion(str(k), str(n), str(pct))
                    self.assertEqual(status == "fits", abs(100*k - pct*n)*2 <= n)

    def test_z_two(self):
        for z, p in [("-1.96", ".050"), ("0.00", "1.000"), ("3.09", ".002")]:
            self.assertEqual(z_two(z, p, "-")[0], "fits")
        self.assertIn("one-sided", z_two("1.96", ".025", "-")[1])
        self.assertEqual(z_two("0.50", ".003", "-")[0], "review")
        self.assertEqual(z_two("1", "1.01", "-")[0], "review")
        self.assertEqual(z_two("13", ".01", "-")[0], "skip")
        self.assertEqual(z_two("2.0", ".05", "34")[0], "skip")

    def test_template(self):
        self.assertEqual((ROOT/"templates/reading.tsv").read_text().split(), HEADER)
