"""Cross-stage prompt contract checks.

These tests verify that the prompts and orchestrator agree on shared ledger
fields and blocking decisions. They do not simulate or certify LLM behavior.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "skills" / "book-content-pipeline" / "prompts"


def read_prompt(name: str) -> str:
    return (PROMPTS / name).read_text(encoding="utf-8")


class PromptContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stage2 = read_prompt("02_faithful_summarization.md")
        cls.stage3 = read_prompt("03_coherence_repair.md")
        cls.stage4 = read_prompt("04_youtube_script.md")
        cls.skill = (ROOT / "skills" / "book-content-pipeline" / "SKILL.md").read_text(
            encoding="utf-8"
        )

    def test_stage2_records_distinct_coverage_and_conflict_candidates(self):
        self.assertIn("stage2_coverage: included | partial | missing", self.stage2)
        self.assertNotIn("summary_coverage", self.stage2)
        for field in ("source_conflicts:", "conflict_kind:", "claim_a:", "claim_b:",
                      "source_anchor:", "stage2_assessment: candidate"):
            self.assertIn(field, self.stage2)

    def test_stage3_preserves_stage2_coverage_and_adds_its_own(self):
        self.assertIn("stage2_coverage", self.stage3)
        self.assertIn("stage3_coverage", self.stage3)
        self.assertIn("summary_coverage", self.stage3)
        self.assertIn("فقط‌خواندنی", self.stage3)
        self.assertIn("مقدار Stage 2 را بازنویسی نکن", self.stage3)

    def test_conflict_actions_are_defined_and_handed_to_stage4(self):
        actions = (
            "proceed_with_context",
            "disclose_both",
            "track_only",
            "block_for_user_decision",
        )
        for action in actions:
            self.assertIn(action, self.stage3)
            self.assertIn(action, self.stage4)
        self.assertIn("source_conflicts", self.stage2)
        self.assertIn("source_conflicts", self.stage3)
        self.assertIn("source_conflicts", self.stage4)
        self.assertIn("source_conflicts", self.skill)

    def test_orchestrator_blocks_unresolved_material_conflicts(self):
        self.assertIn("stage3_action: block_for_user_decision", self.skill)
        self.assertIn("تا پاسخ، وضعیت blocked باقی بماند", self.skill)

    def test_practical_demonstration_order_is_conditional(self):
        self.assertIn("مثال ← نام‌گذاری مفهوم", self.stage4)
        self.assertIn("توضیح مفهوم/هدف ← نمایش اجرا", self.stage4)
        self.assertIn("ترتیب استدلالیِ ضروری خود منبع", self.stage4)

    def test_legacy_ledger_coverage_alias_is_preserved(self):
        self.assertIn("Ledger قدیمی فقط `summary_coverage` دارد", self.stage3)
        self.assertIn("آن را حذف یا rename نکن", self.stage3)


if __name__ == "__main__":
    unittest.main()
