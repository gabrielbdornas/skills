"""Behavioral checks for the optional profiles, using an explicit local CLI."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "skills" / "markdown-writing" / "assets"


class MarkdownProfiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        executable = os.environ.get("MARKDOWNLINT_CLI2")
        cls.cli = shutil.which(executable) if executable else None
        if cls.cli is None:
            raise RuntimeError(
                "Set MARKDOWNLINT_CLI2 to an installed markdownlint-cli2 executable. "
                "The suite does not install dependencies."
            )

    def lint(self, content, profile="document", directory=None):
        if directory is None:
            with tempfile.TemporaryDirectory() as temporary:
                return self.lint(content, profile, Path(temporary))
        target = directory / "sample.md"
        target.write_text(content, encoding="utf-8")
        result = subprocess.run(
            [self.cli, "--config", str(ASSETS / f"{profile}.markdownlint.jsonc"), "sample.md"],
            cwd=directory,
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(target.read_bytes(), content.encode("utf-8"))
        return result.returncode, result.stdout + result.stderr

    def test_long_lines_frontmatter_names_and_portuguese(self):
        text = (
            "---\ntitle: Metadata is not the document heading\n---\n\n"
            "# GitHub and API documentation\n\n"
            "Dr. Silva reviews GitHub documentation with an API example and a sentence "
            "that deliberately extends well past eighty characters without a forced line wrap.\n"
            "A documentação mantém os nomes e a pontuação original.\n"
        )
        code, output = self.lint(text)
        self.assertEqual(code, 0, output)

    def test_nested_lists_and_fences(self):
        text = (
            "# Nested examples\n\n"
            "-   Primeiro item.\n    Outra frase no mesmo item.\n\n"
            "    -   Nested label\n\n"
            "1.  First step.\n\n"
            "    ```bash\n    example-command\n    ```\n\n"
            "2.  Second step.\n"
        )
        code, output = self.lint(text)
        self.assertEqual(code, 0, output)

    def test_two_digit_number_padding(self):
        text = "# Steps\n\n" + "".join(
            f"{number}.{' ' * (3 - len(str(number)))}Step {number}.\n"
            for number in range(1, 12)
        )
        code, output = self.lint(text)
        self.assertEqual(code, 0, output)

    def test_heading_jump(self):
        code, output = self.lint("# Title\n\n### Skipped level\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD001", output)

    def test_duplicate_h1(self):
        code, output = self.lint("# Title\n\n# Another title\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD025", output)

    def test_missing_blank_lines(self):
        code, output = self.lint("# Title\nText.\n## Section\nText.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD022", output)

    def test_repeated_list_numbers(self):
        code, output = self.lint("# Steps\n\n1.  First.\n1.  Second.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD029", output)

    def test_fence_requires_language(self):
        code, output = self.lint("# Example\n\n```\noutput\n```\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD040", output)

    def test_fragment_does_not_require_title(self):
        text = "An issue body without a redundant title.\n\n## Details\n\nDescription.\n"
        code, output = self.lint(text, profile="fragment")
        self.assertEqual(code, 0, output)
        code, output = self.lint(text)
        self.assertNotEqual(code, 0)
        self.assertIn("MD041", output)

    def test_metadata_does_not_replace_h1(self):
        code, output = self.lint("---\ntitle: Metadata title\n---\n\nBody.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD041", output)

    def test_final_newline(self):
        code, output = self.lint("# Title\n\nBody.")
        self.assertNotEqual(code, 0)
        self.assertIn("MD047", output)

    def test_trailing_blank_lines(self):
        code, output = self.lint("# Title\n\nBody.\n\n\n")
        self.assertNotEqual(code, 0)
        self.assertIn("MD012", output)

    def test_lint_does_not_change_partial_staging(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            git = ["git", "-C", str(directory)]
            subprocess.run(git + ["init", "--quiet"], check=True, capture_output=True)
            target = directory / "sample.md"
            target.write_text("# Staged title\n", encoding="utf-8")
            subprocess.run(git + ["add", "sample.md"], check=True, capture_output=True)
            index = directory / ".git" / "index"
            before = index.read_bytes()
            code, output = self.lint("# Working title\n\n### Invalid jump\n", directory=directory)
            self.assertNotEqual(code, 0, output)
            self.assertEqual(index.read_bytes(), before)
            staged = subprocess.run(
                git + ["show", ":sample.md"], check=True, capture_output=True, text=True
            ).stdout
            self.assertEqual(staged, "# Staged title\n")


if __name__ == "__main__":
    unittest.main()
