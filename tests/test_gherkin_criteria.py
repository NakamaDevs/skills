"""Exercise the skill as a portable command from a separate project."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "write-gherkin-criteria"
CHECK = SKILL / "scripts" / "check_criteria.py"
CASE = """Scenario: LIB-AC7a Save offline
  Given I have no connection
  When I save the page
  Then my library shows the page
  And the queue contains one item"""
SPEC = f"""# Library
See LIB-AC7a.

```gherkin
{CASE}
```

Proof: [offline save](tests/save.py).
"""


class CriteriaTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.specs = self.root / "specs"
        self.specs.mkdir()
        self.spec = self.specs / "library.md"
        self.spec.write_text(SPEC, encoding="utf-8")

    def check(self, *args, ok=True):
        result = subprocess.run(
            # Verify the checker with only the standard library and no site hooks.
            [sys.executable, "-I", "-S", str(CHECK), *args],
            cwd=self.root,
            check=False,
            text=True,
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0 if ok else 1, result)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def test_one_file_read_only_and_distinct_ids(self):
        extra = CASE.replace("LIB-AC7a", "AC-10")
        self.spec.write_text(SPEC + f"\n```gherkin\n{extra}\n```\n", encoding="utf-8")
        before = self.spec.read_bytes()
        result = self.check("specs/library.md", "--ids")
        self.assertEqual(result.stdout.splitlines(), ["AC-10", "LIB-AC7a"])
        self.assertEqual(self.spec.read_bytes(), before)
        self.assertEqual(list(self.root.iterdir()), [self.specs])

    def test_nested_export_keeps_cases_and_tables_and_omits_prose(self):
        table = "\n    | item | state  |\n    | page | queued |"
        other = CASE.replace("Save offline", "Save again").replace(
            "I save the page", "I save the page twice"
        )
        nested = self.specs / "mobile"
        nested.mkdir()
        markdown = SPEC.replace(CASE, CASE + table + "\n\n" + other)
        markdown += f"\n````markdown\n{SPEC}````\n"
        (nested / "library.md").write_text(
            markdown.replace("LIB-AC7a", "APP-2.1").replace("# Library", "# Mobile"),
            encoding="utf-8",
        )
        self.check("specs", "--export", "features")
        output = self.root / "features"
        self.assertTrue((output / "library.feature").is_file())
        text = (output / "mobile/library.feature").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("Feature: Mobile\n\n"))
        self.assertEqual(text.count("  Scenario: APP-2.1 "), 2)
        self.assertIn("      | page | queued |\n", text)
        self.assertNotIn("Proof:", text)
        self.assertNotIn("See APP-2.1", text)

    def test_escaped_pipe_is_a_value_in_one_cell(self):
        row = r"    | Help \| FAQ | queued |"
        table = "\n    | title | status |\n" + row
        self.spec.write_text(SPEC.replace(CASE, CASE + table), encoding="utf-8")
        self.check("specs", "--export", "features")
        output = (self.root / "features/library.feature").read_text(encoding="utf-8")
        self.assertIn("  " + row + "\n", output)

    def test_duplicate_criterion_reports_both_locations_before_writing(self):
        (self.specs / "other.md").write_text(SPEC, encoding="utf-8")
        error = self.check("specs", "--export", "features", ok=False).stderr
        for part in ("LIB-AC7a", "library.md:5", "other.md:5"):
            self.assertIn(part, error)
        self.assertFalse((self.root / "features").exists())

    def test_existing_exports_are_safe(self):
        self.check("specs", "--export", "features")
        original = self.root / "features/library.feature"
        original.write_text("Handwritten", encoding="utf-8")
        self.check("specs", "--export", "features", ok=False)
        self.assertEqual(original.read_text(encoding="utf-8"), "Handwritten")

    def test_invalid_criteria_report_the_markdown_line(self):
        for body, line in [
            (CASE.replace("LIB-AC7a ", ""), 5),
            (CASE.replace("  Given", " Given"), 6),
            (CASE.replace("When", "And"), 8),
            (CASE.replace("  Then", "  And I leave\n  Then"), 8),
            (CASE.replace("Then", "When"), 8),
            (CASE.replace("one item", "one item "), 9),
            (CASE + "\n    | A | B |\n    | X |", 11),
            (CASE + "\n\n" + CASE, 11),
            (CASE + "\n\n" + CASE.replace("LIB-AC7a", "AC2"), 11),
        ]:
            with self.subTest(body=body):
                self.spec.write_text(SPEC.replace(CASE, body), encoding="utf-8")
                self.assertIn(
                    f"library.md:{line}:", self.check("specs", ok=False).stderr
                )

    def test_empty_missing_and_hidden_criteria_fail(self):
        for markdown in (
            "# Empty\n",
            SPEC.split("\n```\n")[0],
            SPEC + "\n**AC2.** Given something\n",
            SPEC + f"\n```gherkn\n{CASE}\n```\n",
        ):
            with self.subTest(markdown=markdown):
                self.spec.write_text(markdown, encoding="utf-8")
                self.check("specs", ok=False)
        self.spec.unlink()
        self.check("specs", ok=False)
        self.check("missing", ok=False)

    def test_skill_example_works_as_documented(self):
        guide = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        block = re.search(
            r"^````markdown\n(.*?)^````$", guide, re.MULTILINE | re.DOTALL
        )
        self.assertIsNotNone(block)
        self.spec.write_text(block[1], encoding="utf-8")
        ids = self.check("specs", "--export", "features", "--ids").stdout.splitlines()
        self.assertEqual(len(ids), 1)
        text = (self.root / "features/library.feature").read_text(encoding="utf-8")
        self.assertEqual(text.count(f"Scenario: {ids[0]} "), 2)
