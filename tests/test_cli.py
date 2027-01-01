import unittest
from unittest.mock import patch

from pr_guard.cli import scan_diff


class TestPrGuardScanner(unittest.TestCase):
    @patch("pr_guard.cli.run_git")
    def test_clean_diff_passes(self, mock_git):
        mock_git.return_value = (
            "diff --git a/app.py b/app.py\n"
            "+++ b/app.py\n"
            "@@ -1,0 +1,2 @@\n"
            "+def greet(name: str) -> str:\n"
            "+    return f'Hello, {name}'\n"
        )
        self.assertEqual(scan_diff(staged=True), 0)

    @patch("pr_guard.cli.run_git")
    def test_detects_openai_secret_and_blocks(self, mock_git):
        mock_git.return_value = (
            "diff --git a/config.py b/config.py\n"
            "+++ b/config.py\n"
            "@@ -10,0 +11,1 @@\n"
            "+API_KEY = 'sk-proj1234567890abcdefghij123456'\n"
        )
        self.assertEqual(scan_diff(staged=True), 1)

    @patch("pr_guard.cli.run_git")
    def test_warns_on_console_log_but_passes(self, mock_git):
        mock_git.return_value = (
            "diff --git a/index.js b/index.js\n"
            "+++ b/index.js\n"
            "@@ -5,0 +6,1 @@\n"
            "+console.log('debug user payload');\n"
        )
        self.assertEqual(scan_diff(staged=True), 0)


if __name__ == "__main__":
    unittest.main()
