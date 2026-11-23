import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ProjectSetupTests(unittest.TestCase):

    def test_required_directories_exist(self):
        directories = [
            "src/goldquant/core",
            "src/goldquant/data",
            "src/goldquant/engine",
            "src/goldquant/strategies",
            "src/goldquant/validation",
            "src/goldquant/registry",
            "src/goldquant/paper",
            "src/goldquant/execution",
            "src/goldquant/api",
            "src/goldquant/alerts",
            "dashboard",
            "tests/unit",
            "tests/golden_vectors",
            "tests/regression",
            "tests/fault_injection",
            "tests/security",
            "tests/property",
            "configs",
            "docs",
            "scripts",
            "logs",
            "backups",
        ]

        for directory in directories:
            with self.subTest(directory=directory):
                self.assertTrue((ROOT / directory).is_dir())

    def test_env_file_is_ignored(self):
        result = subprocess.run(
            ["git", "check-ignore", ".env"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0)

    def test_env_example_is_not_ignored(self):
        result = subprocess.run(
            ["git", "check-ignore", ".env.example"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)

    def test_virtual_environment_is_ignored(self):
        result = subprocess.run(
            ["git", "check-ignore", ".venv"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0)

    def test_requirements_file_exists(self):
        self.assertTrue((ROOT / "requirements.txt").is_file())

    def test_dependency_register_exists(self):
        self.assertTrue((ROOT / "docs" / "DEPENDENCIES.md").is_file())

    def test_env_example_contains_no_values(self):
        env_example = ROOT / ".env.example"

        for line in env_example.read_text(encoding="utf-8-sig").splitlines():
            stripped = line.strip()

            if not stripped or stripped.startswith("#"):
                continue

            self.assertIn("=", stripped)
            key, value = stripped.split("=", 1)
            self.assertTrue(key.strip())
            self.assertEqual(value.strip(), "")


if __name__ == "__main__":
    unittest.main()
