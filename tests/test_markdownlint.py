#!/usr/bin/env python3
"""markdownlint gate for the wiki source pages.

Runs scripts/lint-markdown.sh (markdownlint with .markdownlint.json over
docs/) and fails on any violation. Stdlib only.

Run from the repo root:

    .venv/bin/python -m unittest discover -s tests -v
    # or directly:
    .venv/bin/python tests/test_markdownlint.py

Requires Node.js + markdownlint-cli (local `npm install` installs it into
node_modules; otherwise the script falls back to `npx --yes markdownlint-cli`).
The same script can be wired in as a git commit action:

    ln -sf ../../scripts/lint-markdown.sh .git/hooks/pre-commit

Enforced conventions (see CONTRIBUTING.md "Style"): 80-char line limit for
prose (MD013, code blocks exempt), plus the default markdownlint hygiene
rules; project-specific deviations are configured in .markdownlint.json.
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "lint-markdown.sh")
LOCAL_MD = os.path.join(ROOT, "node_modules", ".bin", "markdownlint")


class MarkdownLintTest(unittest.TestCase):
    def test_docs_pass_markdownlint(self):
        if shutil.which("node") is None and not os.path.exists(LOCAL_MD):
            self.fail(
                "node not found and no local markdownlint — install Node.js "
                "and run `npm install` in the repo root (installs markdownlint-cli)"
            )
        result = subprocess.run(
            ["sh", SCRIPT], cwd=ROOT, capture_output=True, text=True, timeout=600
        )
        self.assertEqual(
            result.returncode,
            0,
            "markdownlint violations in docs/:\n" + result.stdout + result.stderr,
        )


if __name__ == "__main__":
    unittest.main()
