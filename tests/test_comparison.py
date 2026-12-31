"""Cross-language controls and append-only correction record checks."""

import shutil
import tempfile
import unittest
from pathlib import Path

from compare import GLOSSARY, ITEMS, parallels, words
from verify import ROOT, check_records, table


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.items = table(ROOT / "example/items.tsv", ITEMS)
        self.lexicon = table(ROOT / "example/glossary.tsv", GLOSSARY)

    def test_four_kinds(self):
        report = parallels(self.items, self.lexicon)
        self.assertEqual(report["eligible_pairs"], 8)
        pairs = report["candidates"]
        self.assertEqual(len(pairs), 4)
        self.assertEqual({(p["first"], p["second"]) for p in pairs},
                         {(letter+"1", letter+"2") for letter in "TMFR"})
        self.assertEqual({p["kind"] for p in pairs}, {"text", "method", "figure", "result"})
        by_kind = {p["kind"]: p for p in pairs}
        self.assertTrue(by_kind["figure"]["exact_series"])
        self.assertEqual(by_kind["result"]["max_abs_difference"], "1")
        self.assertEqual(by_kind["text"]["credit_notes"][1], "credits Memo p1")
        self.assertIsNone(by_kind["method"]["max_abs_difference"])

    def test_missing_language_and_aligned_series(self):
        self.items["F2"]["language"] = "de"
        report = parallels(self.items, self.lexicon)
        self.assertEqual(report["missing_language"], ["F2"])
        self.assertTrue(any(p["second"] == "F2" for p in report["candidates"]))
        self.items["F2"]["axis"] = "different"
        self.assertFalse(any(p["second"] == "F2" for p in parallels(
            self.items, self.lexicon)["candidates"]))

    def test_dates_and_words(self):
        self.assertEqual(words("MÉDIANE"), words("me\u0301diane"))
        self.items["M1"]["date"] = self.items["M2"]["date"]
        self.items["T1"]["date"] = "2026-03-01"
        hits = parallels(self.items, self.lexicon)["candidates"]
        self.assertIn(("M1", "tie"), [(x["first"], x["chronology"]) for x in hits])
        self.assertTrue(any(x["first"] == "T2" for x in hits))

    def test_bad_alignments_and_glossary(self):
        self.items["R1"]["axis"] = "-"
        with self.assertRaisesRegex(ValueError, "alignment"):
            parallels(self.items, self.lexicon)
        self.lexicon["extra"] = self.lexicon["G01"]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parallels(self.items, self.lexicon)

    def test_templates(self):
        for name, columns in (("glossary", GLOSSARY), ("items", ITEMS)):
            self.assertEqual((ROOT / "templates" / (name + ".tsv")).read_text().split(), columns)


class HistoryTests(unittest.TestCase):
    def test_history(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "copy"
            shutil.copytree(ROOT / "example", folder)
            path = folder / "history.tsv"
            original = path.read_text()
            check_records(folder)
            path.write_text(original.replace("false alarm", "withdrawn"))
            check_records(folder)
            for before, after, reason in [
                ("2026-12-29", "2026-12-26", "out of order"),
                ("DEMO-01\tdiscrepancy", "DEMO-01\tconsistent", "broken history"),
                ("DEMO-01", "UNKNOWN", "unknown finding"),
                ("false alarm", "rechecked", "use revised"),
                ("consistent\tfalse alarm", "discrepancy\twithdrawn", "replacement status"),
                ("The mean might weight stations equally.", "-", "alternative"),
                ("consistent\tfalse alarm", "open question\tfalse alarm", "unresolved")]:
                with self.subTest(reason=reason):
                    self.assertIn(before, original)
                    path.write_text(original.replace(before, after, 1))
                    with self.assertRaisesRegex(ValueError, reason):
                        check_records(folder)
            path.write_text("\n".join(original.splitlines()[1:]))
            with self.assertRaisesRegex(ValueError, "header"):
                check_records(folder)
