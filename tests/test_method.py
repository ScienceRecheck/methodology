"""Regression checks for the example, reusable tables and local documentation."""

import re
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path

from verify import ROOT, STATUSES, check_records, percent, replay


class RecordTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name) / "case"
        shutil.copytree(ROOT / "example", self.folder)

    def replace(self, name, old, new):
        path = self.folder / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_rounding(self):
        self.assertEqual(percent(Fraction(23, 40)), 58)
        self.assertEqual(percent(Fraction(5749, 10000)), 57)
        self.assertEqual(percent(Fraction(1, 200)), 1)

    def test_replay(self):
        output = StringIO()
        with redirect_stdout(output):
            replay(self.folder, *check_records(self.folder))
        self.assertIn("Station mean 70% | All signals 60%", output.getvalue())

    def test_changed_source(self):
        self.replace("bulletin.tsv", "West\t9", "West\t8")
        with self.assertRaisesRegex(ValueError, "source bytes changed"):
            replay(self.folder, *check_records(self.folder))

    def test_invalid_records(self):
        for name, old, new, reason in [
            ("findings.tsv", "DEMO-02", "DEMO-01", "duplicate key"),
            ("findings.tsv", "DEMO-01", "bad id", "Invalid ID"),
            ("findings.tsv", "consistent", "pending", "unknown status"),
            ("findings.tsv", "S01 S02", "S01 S99", "unknown source"),
            ("findings.tsv", "S01 S02", "S01 S01", "repeated source"),
            ("findings.tsv", "consistent", "", "missing or extra field"),
            ("sources.tsv", "2026-12-28", "2026-02-29", "invalid date"),
            ("sources.tsv", "sha256", "md5", "unexpected header"),
            ("sources.tsv", "99a389", "zzzzzz", "invalid SHA-256"),
        ]:
            with self.subTest(reason=reason):
                self.replace(name, old, new)
                with self.assertRaisesRegex(ValueError, reason):
                    check_records(self.folder)
                shutil.copyfile(ROOT / "example" / name, self.folder / name)

    def test_custom_check_never_needs_source_files(self):
        for name in ("sources.tsv", "findings.tsv"):
            shutil.copyfile(self.folder / name, self.folder.parent / name)
        sources, findings = check_records(self.folder.parent)
        self.assertEqual((len(sources), len(findings)), (2, 4))

    def test_status_change_in_example(self):
        self.replace("findings.tsv", "consistent", "discrepancy")
        with self.assertRaisesRegex(ValueError, "inconsistent with current"):
            check_records(self.folder)
        self.folder.joinpath("history.tsv").unlink()
        with self.assertRaisesRegex(ValueError, "Example status"):
            replay(self.folder, *check_records(self.folder))


class DocumentationTests(unittest.TestCase):
    def test_status_labels(self):
        method = (ROOT / "METHOD.md").read_text(encoding="utf-8")
        labels = set(re.findall(r"^\| `([^`]+)` \|", method, re.M))
        self.assertEqual(labels, STATUSES)

    def test_local_links_and_simple_heading_anchors(self):
        for directory in (ROOT, ROOT / "templates", ROOT / "example"):
            for path in directory.glob("*.md"):
                text = path.read_text(encoding="utf-8")
                for url in re.findall(r"\]\(([^)]+)\)", text):
                    if url.startswith("https://"):
                        continue
                    name, _, fragment = url.partition("#")
                    target = (path.parent / name).resolve() if name else path
                    with self.subTest(document=path.name, link=url):
                        self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
                        if fragment:
                            content = target.read_text(encoding="utf-8")
                            headings = re.findall(r"^#+ (.+)$", content, re.M)
                            anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                       for h in headings}
                            self.assertIn(fragment, anchors)
