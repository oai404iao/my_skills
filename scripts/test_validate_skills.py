#!/usr/bin/env python3
"""Tests for scripts/validate_skills.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from validate_skills import validate_repo


class ValidateSkillsTests(unittest.TestCase):
    def _write(self, path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_valid_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root / "README.md", "| [demo](demo/SKILL.md) | Demo |\n")
            self._write(root / "demo/SKILL.md", "---\nname: demo\ndescription: Demo skill.\n---\nSee [ref](references/a.md).\n")
            self._write(root / "demo/references/a.md", "# A\n")
            self.assertEqual(validate_repo(root), [])

    def test_reports_mismatched_name_and_missing_description(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root / "README.md", "| [demo](demo/SKILL.md) | Demo |\n")
            self._write(root / "demo/SKILL.md", "---\nname: wrong\n---\n")
            errors = validate_repo(root)
            self.assertEqual(len(errors), 2)
            self.assertIn("name 'wrong' != directory 'demo'", errors[0])
            self.assertIn("missing 'description'", errors[1])

    def test_reports_broken_relative_link_and_missing_readme_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root / "README.md", "# Empty\n")
            self._write(root / "demo/SKILL.md", "---\nname: demo\ndescription: Demo.\n---\n[bad](references/missing.md)\n")
            errors = validate_repo(root)
            self.assertIn("demo/SKILL.md: broken link 'references/missing.md'", errors)
            self.assertIn("README.md: missing skill entry for 'demo/SKILL.md'", errors)

    def test_reports_local_home_path_and_em_dash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root / "README.md", "| [demo](demo/SKILL.md) | Demo |\n")
            self._write(
                root / "demo/SKILL.md",
                "---\nname: demo\ndescription: Demo.\n---\nSee /home/alice/file — note.\n",
            )
            errors = validate_repo(root)
            self.assertIn("demo/SKILL.md: hardcoded local home path", errors)
            self.assertIn("demo/SKILL.md: contains em dash '\u2014'", errors)


if __name__ == "__main__":
    unittest.main()
