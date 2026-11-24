"""
Regression test suite verifying Phase 1 repository and environment baseline immutability.
Validates git tag, commit integrity, and baseline file hash preservation without duplicate execution.
"""
import hashlib
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Exact SHA-256 baseline hashes established in Phase 1 commit 483add6
PHASE1_BASELINE_HASHES = {
    ".env.example": "1BE459B915D1A58AB47849FAF24618E38799D4317561758FF6D982D40BD12234",
    ".gitignore": "835A07D9363B442B75919AA10C10CAF60D5F8C8F3B238922F6EB4B7D9F159A84",
    "docs/DEPENDENCIES.md": "7CB77290267D24060B0B046FD387BAA1AC902987B2B89575AEB33BFA9EA0331C",
    "requirements.txt": "9739E469C7E8DE7831C0D9A311213432EE57D786D294B807821DC9F30B637B8E",
    "tests/unit/test_project_setup.py": "67E5BD6FAB3C4743642439D89A2549433D25A9EBD4AC3F809B207E4019D43F9D",
}


class Phase1RegressionTests(unittest.TestCase):

    def test_phase1_frozen_tag_exists_and_points_to_commit(self):
        """Verifies phase-1-frozen tag exists and points to commit 483add6."""
        result = subprocess.run(
            ["git", "rev-parse", "phase-1-frozen^{commit}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, "phase-1-frozen tag must exist")
        self.assertTrue(result.stdout.strip().startswith("483add6"), "Tag must point to commit 483add6")

    def test_phase1_baseline_file_hashes_unaltered(self):
        """Verifies all Phase 1 baseline files match committed SHA-256 hashes."""
        for rel_path, expected_hash in PHASE1_BASELINE_HASHES.items():
            file_path = ROOT / rel_path
            with self.subTest(file=rel_path):
                self.assertTrue(file_path.is_file(), f"Missing Phase 1 baseline file: {rel_path}")
                actual_hash = hashlib.sha256(file_path.read_bytes()).hexdigest().upper()
                self.assertEqual(actual_hash, expected_hash, f"Hash mismatch for {rel_path}")

    def test_phase1_hash_reconciliation_record_exists(self):
        """Verifies that Phase 1 post-commit hash record exists and documents reconciliation."""
        record_file = ROOT / "docs" / "PHASE1_COMMITTED_HASH_RECORD.md"
        self.assertTrue(record_file.is_file(), "PHASE1_COMMITTED_HASH_RECORD.md must exist")
        content = record_file.read_text(encoding="utf-8")
        self.assertIn("1757F4B69EA04284285E3C40E210F4430FCF7A2021946130956E40267AC58099", content)


if __name__ == "__main__":
    unittest.main()
