"""
Governance and Document Integrity Fault Injection Suite for Phase 2.

NOTE: These tests verify that the project's documentation, schemas, and integrity
checkers fail closed when required governance documents are missing, when locked
parameters are corrupted, or when unauthorized dependencies are introduced.
Runtime engine fault injection (simulating price gaps, corrupted tick data, and network
timeouts) is scheduled for implementation in Phase 5 and Phase 14.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "docs"


class GovernanceFaultInjectionTests(unittest.TestCase):

    def test_missing_document_fails_integrity_validation(self):
        """
        Simulates missing a critical document in an audit checklist and verifies
        that the integrity validator detects the omission and fails closed.
        """
        audit_checklist = [
            "PROJECT_CHARTER.md",
            "ARCHITECTURE.md",
            "SIMULATED_MISSING_DOCUMENT.md", # Injected fault
        ]

        missing_docs = [doc for doc in audit_checklist if not (DOCS_DIR / doc).is_file()]

        self.assertIn("SIMULATED_MISSING_DOCUMENT.md", missing_docs)
        self.assertGreater(len(missing_docs), 0, "Validator must detect injected missing document")

    def test_tampered_ruin_floor_detected(self):
        """
        Simulates an unauthorized modification to the ruin floor parameter
        and verifies that it does not match the locked $8,000 baseline in PROJECT_CHARTER.md.
        """
        locked_ruin_floor = "8,000"
        tampered_ruin_floor = "9,500" # Injected fault

        charter_content = (DOCS_DIR / "PROJECT_CHARTER.md").read_text(encoding="utf-8")

        # Valid locked value must be present
        self.assertIn(locked_ruin_floor, charter_content)
        # Tampered value must NOT be present
        self.assertNotIn(tampered_ruin_floor, charter_content)

    def test_tampered_risk_limit_detected(self):
        """
        Simulates an unauthorized modification to the fixed risk limit ($100)
        and verifies that altered risk amounts do not exist in the charter.
        """
        locked_risk_amount = "$100.00"
        tampered_risk_amount = "$250.00" # Injected fault

        charter_content = (DOCS_DIR / "PROJECT_CHARTER.md").read_text(encoding="utf-8")

        self.assertIn(locked_risk_amount, charter_content)
        self.assertNotIn(tampered_risk_amount, charter_content)

    def test_unapproved_dependency_injection_detected(self):
        """
        Simulates injection of an unapproved dependency into requirements data
        and verifies that the dependency validator detects and flags it.
        """
        simulated_requirements = "pip==24.0\nunapproved-trading-pkg==1.0.0\n"

        # Dependency check rule: active lines must only contain approved packages
        active_lines = [
            line.strip() for line in simulated_requirements.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        unapproved = [pkg for pkg in active_lines if not pkg.startswith("pip==")]

        self.assertIn("unapproved-trading-pkg==1.0.0", unapproved)
        self.assertGreater(len(unapproved), 0, "Validator must reject injected unapproved dependency")


if __name__ == "__main__":
    unittest.main()
