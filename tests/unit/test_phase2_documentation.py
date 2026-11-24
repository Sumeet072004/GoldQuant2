"""
Documentation and Governance Verification Suite for Phase 2.
Verifies document completeness, structural schemas, 14-phase roadmap ordering,
locked project decisions, and prohibited contradictions.

NOTE: These tests verify document content, structural integrity, and specification
conformance. Runtime execution behavior and automated trading guards are tested
in subsequent operational phases (Phases 3-14).
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "docs"

REQUIRED_DOCUMENTS = [
    "PROJECT_CHARTER.md",
    "ARCHITECTURE.md",
    "PERMISSIONS.md",
    "DATA_GOVERNANCE.md",
    "SECURITY.md",
    "THREAT_MODEL.md",
    "TEST_GATE_STANDARD.md",
    "PROJECT_ROADMAP.md",
    "STRATEGY_SPEC_TEMPLATE.md",
    "EXPERIMENT_REGISTRY_SPEC.md",
    "PROJECT_STATE.md",
    "DECISIONS_TEMPLATE.md",
    "DEPENDENCIES.md",
    "PHASE1_COMMITTED_HASH_RECORD.md",
]

EXPECTED_14_PHASES = [
    "Phase 1: Environment, repository and security baseline",
    "Phase 2: Charter, architecture, permissions and governance",
    "Phase 3: Data engine: synthetic-data testing and real-data audit",
    "Phase 4: Accounting, position sizing and risk controls",
    "Phase 5: Deterministic backtest engine",
    "Phase 6: Statistical validation and Test Gates",
    "Phase 7: Read-only dashboard",
    "Phase 8: First strategy P01",
    "Phase 9: Additional strategies, one at a time",
    "Phase 10: Strategy selection and protected holdout validation",
    "Phase 11: Python paper trading",
    "Phase 12: Separate Exness MT5 demo integration",
    "Phase 13: Portfolio simulation",
    "Phase 14: Operations, backup restoration, failure drills, security review and VPS readiness",
]


class Phase2DocumentationTests(unittest.TestCase):

    def test_all_phase2_documents_exist_and_non_empty(self):
        """Verifies presence and non-trivial content length of all required governance documents."""
        for doc_name in REQUIRED_DOCUMENTS:
            doc_path = DOCS_DIR / doc_name
            with self.subTest(document=doc_name):
                self.assertTrue(doc_path.is_file(), f"Missing required document: {doc_name}")
                content = doc_path.read_text(encoding="utf-8")
                self.assertGreater(len(content.strip()), 100, f"Document is too short or empty: {doc_name}")

    def test_complete_14_phase_roadmap_ordering(self):
        """Verifies that PROJECT_ROADMAP.md contains all 14 phases in exact sequential order."""
        roadmap = (DOCS_DIR / "PROJECT_ROADMAP.md").read_text(encoding="utf-8")

        last_index = -1
        for i, phase_title in enumerate(EXPECTED_14_PHASES, 1):
            phase_num_pattern = f"Phase {i}:"
            self.assertIn(phase_num_pattern, roadmap, f"Roadmap missing Phase {i}")
            current_index = roadmap.find(phase_num_pattern)
            self.assertGreater(current_index, last_index, f"Phase {i} appears out of sequential order")
            last_index = current_index

    def test_locked_decisions_present_in_project_charter(self):
        """Verifies that core locked project parameters and constraints are codified in PROJECT_CHARTER.md."""
        charter = (DOCS_DIR / "PROJECT_CHARTER.md").read_text(encoding="utf-8")

        required_decisions = [
            "10,000",                                   # Reference equity
            "100",                                      # Fixed risk per trade
            "8,000",                                    # Ruin floor
            "FAILED_RUIN_FLOOR",
            "XAUUSDm",                                  # Target instrument
            "M3", "M5", "M15", "H1", "H4", "D1",        # Timeframes
            "No compounding",
            "2.0%",                                     # Provisional daily loss limit
            "4.0%",                                     # Provisional weekly loss limit
            "15.0%",                                    # Maximum drawdown threshold
            "One shared deterministic engine",
            "One unified accounting convention",
            "One immutable experiment ledger",
            "No optimisation initially",
            "No tuning after seeing results",
            "Fail closed",
            "Live trading is strictly excluded",
            "Exness",                                   # Locked broker
            "B2",                                       # Isolation of legacy demo account
            "physically off",                           # Holdout protection
            "ChatGPT",                                  # Owner approval protocol
        ]
        for req in required_decisions:
            with self.subTest(requirement=req):
                self.assertIn(req, charter, f"Project Charter missing locked decision: {req}")

    def test_architecture_mandatory_accounting_rules(self):
        """Verifies that ARCHITECTURE.md codifies the 14 mandatory execution & accounting rules."""
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")

        required_rules = [
            "Ask + Slippage",
            "Bid - Slippage",
            "Spread Included in Fills",
            "Bid",                                      # Long stops on Bid
            "Ask",                                      # Short stops on Ask
            "Conservative Same-Bar Stop/Target",        # Same bar stop first
            "Adverse Bar Extremes",                     # Adverse bar extremes
            "Broker Volume Step",                       # Volume step flooring
            "Trade Rejection on Minimum Volume",        # Reject trade if min lot > risk budget
            "FAILED_RUIN_FLOOR",                        # Ruin floor
            "owner-exported broker profile",            # Profile source
            "One Shared Sizing Function",               # Single sizing function
        ]
        for rule in required_rules:
            with self.subTest(accounting_rule=rule):
                self.assertIn(rule, arch, f"Architecture missing accounting rule: {rule}")

    def test_permissions_prohibit_agent_self_approval_and_backup_wipe(self):
        """Verifies that PERMISSIONS.md prohibits self-approval, specifies ChatGPT approval, and bars backup wiping."""
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")
        self.assertIn("The Agent Cannot Approve Its Own Work", perms)
        self.assertIn("ChatGPT", perms)
        self.assertIn("FORBIDDEN TO WIPE", perms)

    def test_data_governance_holdout_protection_off_machine(self):
        """Verifies that DATA_GOVERNANCE.md mandates holdout data remains physically off-machine until Phase 10."""
        data_gov = (DOCS_DIR / "DATA_GOVERNANCE.md").read_text(encoding="utf-8")
        self.assertIn("physically off the GoldQuant2 PC until Phase 10", data_gov)
        self.assertIn("SHA-256", data_gov)
        self.assertIn("Untrusted Input", data_gov)

    def test_security_fail_closed_triggers_documented(self):
        """Verifies that SECURITY.md documents mandatory fail-closed triggers for execution failure conditions."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("Stale Market Quote", sec)
        self.assertIn("Broker Account Mismatch", sec)
        self.assertIn("Wrong Trading Symbol", sec)
        self.assertIn("Duplicate Order Submission", sec)
        self.assertIn("Terminal Disconnection", sec)
        self.assertIn("Network Connection Loss", sec)
        self.assertIn("Zero-Secret Repository Rule", sec)
        self.assertIn("B2", sec)

    def test_network_policy_classification_and_phase11_replay(self):
        """Verifies that network policy classifies 4 flow categories and specifies Phase 11 local replay baseline."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")
        roadmap = (DOCS_DIR / "PROJECT_ROADMAP.md").read_text(encoding="utf-8")
        data_gov = (DOCS_DIR / "DATA_GOVERNANCE.md").read_text(encoding="utf-8")

        for doc in (sec, arch):
            self.assertIn("Owner-Downloaded Historical Data Imported Offline", doc)
            self.assertIn("Automated External Market-Data Connections", doc)
            self.assertIn("MetaTrader 5 (MT5) Terminal Connections", doc)
            self.assertIn("Broker Order Execution", doc)

        self.assertIn("stepped local replay stream", sec.lower())
        self.assertIn("stepped local historical replay stream", arch)
        self.assertIn("stepped local historical replay stream", roadmap)
        self.assertIn("offline", data_gov.lower())

    def test_unresolved_open_position_handling_policy_documented(self):
        """Verifies that open-position handling during execution anomalies is explicitly documented as unresolved pending owner ADR."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")

        for doc in (sec, arch, perms):
            self.assertIn("Unresolved Open-Position Handling Policy", doc)
            self.assertIn("new order generation is immediately and unconditionally disabled", doc.lower())

        required_scenarios = [
            "Terminal Disconnection",
            "Rejected or Partially Filled",
            "Reconciliation Mismatch",
            "Risk Limit Breach",
            "Unverified Emergency Close",
        ]
        for scenario in required_scenarios:
            self.assertIn(scenario, sec)
            self.assertIn(scenario, arch)

    def test_no_unapproved_settled_open_position_assumptions(self):
        """Verifies that docs do not contain unapproved assumptions that positions are automatically closed or maintained."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")

        unapproved_phrases = [
            "close all positions",
            "maintain existing stops",
            "hold active stops",
            "all active positions are closed",
            "reconcile to broker truth",
            "reconcile against broker ground truth",
            "strategy evaluates hold vs close",
            "strategy evaluates whether to hold or close",
        ]
        for phrase in unapproved_phrases:
            for doc_name, text in [("SECURITY.md", sec), ("ARCHITECTURE.md", arch), ("PERMISSIONS.md", perms)]:
                self.assertNotIn(phrase, text.lower(), f"Unapproved settled position assumption found in {doc_name}: {phrase}")

        # Verify no automatic recovery invariant is codified
        self.assertIn("zero automatic recovery", sec.lower())
        self.assertIn("no automatic recovery", perms.lower())
        self.assertIn("no automatic resumption", arch.lower())

    def test_no_automatic_resumption_on_period_reset_or_spread_normalization(self):
        """Verifies that docs explicitly prohibit automatic resumption based solely on period resets or spread normalization."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")
        charter = (DOCS_DIR / "PROJECT_CHARTER.md").read_text(encoding="utf-8")

        # Period counter reset alone does not authorize trading resumption
        self.assertIn("counter reset does not automatically authorize", sec.lower())
        self.assertIn("counter reset does not automatically authorize", arch.lower())
        self.assertIn("counter reset does not automatically authorize", perms.lower())
        self.assertIn("counter reset does not automatically authorize", charter.lower())

        # Spread normalization alone does not automatically restart execution
        self.assertIn("spread normalization alone does not automatically restart execution", sec.lower())
        self.assertIn("spread normalization alone does not automatically restart execution", arch.lower())
        self.assertIn("spread normalization alone does not automatically restart execution", perms.lower())
        self.assertIn("spread normalization alone never automatically authorizes resumption", charter.lower())

        # Prohibit unapproved automatic recovery phrases
        unapproved_resumption_phrases = [
            "automated reset at next trading day",
            "automated reset at next trading week",
            "resume only if no open-position ambiguity and spread normalizes",
            "auto-resume when spread normalizes",
            "auto-resume on fresh quote stream",
            "automatic resume on valid monotonic quote stream",
        ]
        for phrase in unapproved_resumption_phrases:
            for doc_name, text in [("SECURITY.md", sec), ("ARCHITECTURE.md", arch), ("PERMISSIONS.md", perms)]:
                self.assertNotIn(phrase, text.lower(), f"Unapproved automatic resumption phrase found in {doc_name}: {phrase}")


    def test_risk_response_table_specific_requirements(self):
        """Verifies specific risk-response requirements in SECURITY.md and PERMISSIONS.md tables."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")

        # Ruin floor: permanently mark FAILED_RUIN_FLOOR and disable all new order generation without prescribing closing positions
        self.assertIn("Stop all trading; permanently mark `FAILED_RUIN_FLOOR`; disable all new order generation", sec)
        self.assertIn("Existing-position handling unresolved (pending owner ADR; do not prescribe closing positions)", sec)

        # Daily and weekly loss limits: disable new order generation without prescribing maintaining stops or flattening positions
        self.assertIn("Disable new order generation for trading day", sec)
        self.assertIn("Disable new order generation for trading week", sec)
        self.assertIn("Existing-position handling unresolved (pending owner ADR; do not prescribe maintaining stops or flattening positions)", sec)

        # Maximum drawdown: pauses strategy execution, disables all new order generation, no unapproved position action
        self.assertIn("Pause strategy execution; disable all new order generation", sec)
        self.assertIn("Existing-position handling unresolved (pending owner ADR; no unapproved position action)", sec)

        # Stale quotes: disable new order generation; quote freshness alone does not authorize resumption
        self.assertIn("Disable new order generation; halt order processing", sec)
        self.assertIn("Quote freshness alone does not automatically authorize trading resumption", sec)
        self.assertIn("Disable new order generation; halt order processing", perms)
        self.assertIn("Quote freshness alone does not automatically authorize trading resumption", perms)

    def test_fail_closed_locked_invariants_and_prohibitions(self):
        """Verifies fail-closed locked invariants and strict prohibition against inventing position policies."""
        sec = (DOCS_DIR / "SECURITY.md").read_text(encoding="utf-8")
        arch = (DOCS_DIR / "ARCHITECTURE.md").read_text(encoding="utf-8")
        perms = (DOCS_DIR / "PERMISSIONS.md").read_text(encoding="utf-8")

        for doc_name, text in [("SECURITY.md", sec), ("ARCHITECTURE.md", arch), ("PERMISSIONS.md", perms)]:
            self.assertIn("new order generation is immediately and unconditionally disabled", text.lower(),
                          f"Missing fail-closed order disable invariant in {doc_name}")
            self.assertIn("prohibition of invention", text.lower(),
                          f"Missing prohibition of invention section in {doc_name}")
            self.assertIn("strictly forbidden", text.lower(),
                          f"Missing strictly forbidden phrase in {doc_name}")


if __name__ == "__main__":
    unittest.main()
