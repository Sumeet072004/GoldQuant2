"""
Security and boundary governance tests for GoldQuant v2.0.
Verifies secret exclusion, network isolation, dependency register, and workspace boundaries.

NOTE: These tests perform static repository security scans. Runtime network sandbox
enforcement and dashboard penetration testing are scheduled for future phases (Phase 7, 10, 12).
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SecurityGovernanceTests(unittest.TestCase):

    def test_no_actual_secrets_in_tracked_files(self):
        """Scans repository files for sensitive credential patterns."""
        secret_patterns = [
            re.compile(r"(?i)api[_-]?key\s*=\s*['\"][a-zA-Z0-9_\-]{16,}['\"]"),
            re.compile(r"(?i)secret[_-]?token\s*=\s*['\"][a-zA-Z0-9_\-]{16,}['\"]"),
            re.compile(r"(?i)bearer\s+[a-zA-Z0-9_\-\.]{20,}"),
            re.compile(r"-----BEGIN (RSA |EC |DSA )?PRIVATE KEY-----"),
        ]

        # Scan text files in repo excluding environments, git, and cache
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            parts = path.parts
            if any(p in parts for p in [".venv", ".git", "__pycache__", ".pytest_cache"]):
                continue
            if path.suffix.lower() in [".exe", ".dll", ".pyd", ".pyc"]:
                continue

            try:
                content = path.read_text(encoding="utf-8-sig")
            except Exception:
                continue

            for pattern in secret_patterns:
                matches = pattern.findall(content)
                self.assertEqual(matches, [], f"Potential secret pattern found in {path.relative_to(ROOT)}")

    def test_env_file_is_strictly_ignored(self):
        """Verifies that .env is git-ignored."""
        result = subprocess.run(
            ["git", "check-ignore", ".env"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, ".env must be ignored by Git")

    def test_no_unapproved_application_dependencies(self):
        """Verifies that requirements.txt contains 0 unapproved application dependencies."""
        req_file = ROOT / "requirements.txt"
        self.assertTrue(req_file.is_file())

        lines = req_file.read_text(encoding="utf-8-sig").splitlines()
        active_lines = [
            line.strip() for line in lines
            if line.strip() and not line.strip().startswith("#")
        ]
        self.assertEqual(
            active_lines,
            [],
            f"Requirements file should contain 0 unapproved application dependencies. Found: {active_lines}"
        )

    def test_static_network_calls_prohibited_in_code_and_tests(self):
        """Statically verifies no network-accessing libraries are imported in src/ or tests/."""
        prohibited_modules = [
            "requests",
            "urllib.request",
            "httpx",
            "socket",
            "websocket",
            "aiohttp",
        ]

        target_dirs = [ROOT / "src", ROOT / "tests"]
        for target_dir in target_dirs:
            if not target_dir.exists():
                continue
            for py_file in target_dir.rglob("*.py"):
                if "__pycache__" in py_file.parts:
                    continue
                content = py_file.read_text(encoding="utf-8")
                for mod in prohibited_modules:
                    self.assertNotIn(
                        f"import {mod}",
                        content,
                        f"Unauthorized network module 'import {mod}' in {py_file.relative_to(ROOT)}"
                    )
                    self.assertNotIn(
                        f"from {mod}",
                        content,
                        f"Unauthorized network module 'from {mod}' in {py_file.relative_to(ROOT)}"
                    )

    def test_no_references_to_legacy_workspace(self):
        """Statically verifies no references link to the legacy GoldQuant project."""
        forbidden_references = [
            "C:\\GoldQuant\\",
            "from GoldQuant import",
            "import GoldQuant.",
        ]

        for path in (ROOT / "docs").glob("*.md"):
            content = path.read_text(encoding="utf-8")
            for ref in forbidden_references:
                self.assertNotIn(
                    ref,
                    content,
                    f"Forbidden legacy reference '{ref}' found in {path.name}"
                )


if __name__ == "__main__":
    unittest.main()
