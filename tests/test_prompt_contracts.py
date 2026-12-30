"""Cross-stage prompt contract checks.

These tests verify that prompts and the orchestrator agree on shared ledger
fields, semantic coverage artifacts, and blocking decisions. They do not
simulate or certify LLM behavior.
"""
from pathlib import Path
import unittest

import yaml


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
        cls.stage6 = read_prompt("06_video_production_package.md")
        cls.skill = (ROOT / "skills" / "book-content-pipeline" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        cls.evals = (ROOT / "evals" / "README.md").read_text(encoding="utf-8")
        cls.workflow = (ROOT / ".github" / "workflows" / "validate.yml").read_text(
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

    def test_stage2_defines_optional_semantic_preservation_units(self):
        for field in ("preservation_units:", "semantic_unit:", "why_independent:",
                      "method_step", "diagnostic_test"):
            self.assertIn(field, self.stage2)
        self.assertIn("تعداد ثابت یا حداقل اجباری", self.stage2)
        self.assertIn("بازگویی هم‌معنا را واحد تازه نکن", self.stage2)

    def test_stage3_verifies_units_without_mutating_stage2(self):
        self.assertIn("preservation_unit", self.stage3)
        self.assertIn("stage3_coverage", self.stage3)
        self.assertIn("stage2_coverage", self.stage3)
        self.assertIn("والد blocked است", self.stage3)
        self.assertIn("migration اجباری انجام نده", self.stage3)

    def test_stage4_persists_a_separate_coverage_ledger(self):
        self.assertIn("artifacts/stage-04/coverage-ledger.yaml", self.stage4)
        self.assertIn("stage4_coverage", self.stage4)
        self.assertIn("script_anchors", self.stage4)
        self.assertIn("coverage_mode", self.stage4)
        self.assertIn("INTERNAL_STAGE4_COVERAGE_LEDGER", self.stage4)
        self.assertIn("FINAL_SCRIPT", self.stage4)

    def test_skill_gates_and_tracks_stage4_coverage_artifact(self):
        self.assertIn("artifacts/stage-04/coverage-ledger.yaml", self.skill)
        self.assertIn("stage4_coverage", self.skill)
        self.assertIn("stage4_coverage: included", self.skill)
        self.assertIn("script_anchors", self.skill)
        self.assertIn("source-to-script", self.skill)

    def test_stage6_audits_each_semantic_unit_into_narration(self):
        for field in ("BEGIN_STAGE4_SOURCE_FIDELITY_LEDGER", "BEGIN_STAGE4_COVERAGE_LEDGER",
                      "preservation_unit", "stage5_anchors", "stage4_anchors",
                      "transfer_status", "equivalence-ledger.yaml", "item_type: factual_claim"):
            self.assertIn(field, self.stage6)
        self.assertIn("نگاشت یک‌به‌یک نساز", self.stage6)
        self.assertIn("audit_status", self.stage6)
        self.assertIn("visual-alignment-ledger.yaml", self.stage6)
        self.assertIn("spoken_summary", self.stage6)
        self.assertIn("editing_note", self.stage6)
        self.assertIn("توضیح تدوین", self.stage6)

    def test_eval019_and_contextual_start_focus_case_exist(self):
        self.assertIn("Eval 019 — Semantic Preservation Units and Run-to-Run Coverage Stability",
                      self.evals)
        self.assertIn("Synthetic source notes C — initiation technique vs sustained focus",
                      self.evals)
        self.assertIn("دو اجرای مستقل", self.evals)

    def test_eval_docs_trigger_on_pull_requests(self):
        pull_request_paths = self.workflow.split("pull_request:", 1)[1]
        self.assertIn('"evals/**"', pull_request_paths)


    def test_stage4_separates_source_fidelity_from_coverage(self):
        self.assertIn("source-fidelity-ledger.yaml", self.stage4)
        self.assertIn("unsupported", self.stage4)
        self.assertIn("faithful_paraphrase", self.stage4)
        self.assertIn("source-fidelity-ledger.yaml", self.skill)
        self.assertIn("source-fidelity", self.skill)
        self.assertIn("Eval 020 — Source Fidelity", self.evals)


    def test_stage4_requires_explicit_read_only_stage1_source(self):
        self.assertIn("<<<BEGIN_CLEANED_STAGE1_SOURCE>>>", self.stage4)
        self.assertIn("<<<END_CLEANED_STAGE1_SOURCE>>>", self.stage4)
        self.assertIn("فقط‌خواندنی", self.stage4)
        self.assertIn("اگر بلوک", self.stage4)
        self.assertIn("Stage 5 را اجرا نکن", self.stage4)

    def test_stage1_is_the_only_primary_source_fidelity_evidence(self):
        self.assertIn("source_stage: stage1_ocr", self.stage4)
        self.assertIn("anchor مستقیم", self.stage4)
        self.assertIn("هیچ‌کدام به‌تنهایی شاهد", self.stage4)

    def test_stage4_artifacts_have_manifest_hash_and_dependency_contracts(self):
        for artifact in (
            "artifacts/stage-04/youtube-script.md",
            "artifacts/stage-04/source-fidelity-ledger.yaml",
            "artifacts/stage-04/coverage-ledger.yaml",
        ):
            self.assertIn(artifact, self.skill)
        for field in ("artifact_paths", "output_hashes", "dependencies",
                      "stage4_source_fidelity_ledger", "stage4_coverage_ledger"):
            self.assertIn(field, self.skill)
        self.assertIn("stage5_allowed", self.skill)
        self.assertIn("هر تغییر منبع", self.skill)

    def test_stage5_requires_both_stage4_gates(self):
        self.assertIn("هر دو ledger باید پیش از Stage 5", self.skill)
        self.assertIn("final_status: pass", self.skill)
        self.assertIn("ساختاری معتبر", self.skill)

    def test_stage6_requires_source_fidelity_before_equivalence_audit(self):
        self.assertIn("source-fidelity-ledger.yaml", self.stage6)
        self.assertIn("final_status: pass", self.stage6)
        self.assertIn("چند محل همچنان", self.stage6)
        self.assertIn("<<<BEGIN_STAGE4_SOURCE_FIDELITY_LEDGER>>>", self.stage6)
        self.assertIn("هر claim دقیقاً یک رکورد داشته باشد", self.stage6)

    def test_skill_invokes_full_run_validation_for_internal_ledgers(self):
        self.assertIn("--run-dir", self.skill)
        self.assertIn("اعتبارسنجی شوند", self.skill)
        self.assertIn("پیام `SKIP`", self.skill)

    def test_internal_ledger_schemas_and_statuses_are_explicit(self):
        self.assertIn("claims:", self.stage4)
        self.assertIn("final_status: pass | blocked", self.stage4)
        self.assertIn("schema_version: 2", self.stage4)
        self.assertIn("items:", self.stage6)
        for status in ("supported", "faithful_paraphrase", "unsupported", "ambiguous"):
            self.assertIn(status, self.stage4)
        for status in ("preserved", "partial", "missing", "needs_review", "blocking"):
            self.assertIn(status, self.stage6)


    def test_manifest_stage4_dependencies_and_invalidation_are_connected(self):
        manifest_section = self.skill.split("برای اینکه dependencyها قابل آزمون باشند", 1)[1]
        fence = chr(96) * 3
        manifest_yaml = manifest_section.split(fence + "yaml", 1)[1].split(fence, 1)[0]
        manifest = yaml.safe_load(manifest_yaml)

        expected_artifacts = {
            "stage4_script": "artifacts/stage-04/youtube-script.md",
            "stage4_source_fidelity_ledger": "artifacts/stage-04/source-fidelity-ledger.yaml",
            "stage4_coverage_ledger": "artifacts/stage-04/coverage-ledger.yaml",
        }
        self.assertEqual(
            {key: manifest["artifact_paths"][key] for key in expected_artifacts},
            expected_artifacts,
        )
        self.assertTrue({
            "stage6_editing_package", "stage6_equivalence_ledger",
            "stage6_visual_alignment_ledger",
        }.issubset(manifest["artifact_paths"]))
        self.assertTrue({
            "stage6_editing_package", "stage6_equivalence_ledger",
            "stage6_visual_alignment_ledger",
        }.issubset(manifest["output_hashes"]))

        source_deps = set(manifest["dependencies"]["stage4_source_fidelity_ledger"])
        self.assertEqual(
            source_deps,
            {"stage1_cleaned_source", "stage3_summary", "stage3_ledger",
             "stage4_script", "stage4_prompt"},
        )
        coverage_deps = set(manifest["dependencies"]["stage4_coverage_ledger"])
        self.assertEqual(
            coverage_deps,
            {"stage3_ledger", "stage4_script", "stage4_prompt"},
        )

        source_invalidations = set(manifest["invalidate_on_change"]["stage1_cleaned_source"])
        self.assertTrue({
            "stage4_script", "stage4_source_fidelity_ledger",
            "stage4_coverage_ledger", "stage5_narration", "stage6_editing_package",
            "stage6_equivalence_ledger", "stage6_visual_alignment_ledger", "stage7",
        }.issubset(source_invalidations))
        for ledger_name in ("stage4_source_fidelity_ledger", "stage4_coverage_ledger"):
            ledger_invalidations = set(manifest["invalidate_on_change"][ledger_name])
            self.assertTrue({
                "stage5_narration", "stage6_editing_package",
                "stage6_equivalence_ledger", "stage6_visual_alignment_ledger", "stage7",
            }.issubset(ledger_invalidations))

        stage5_dependencies = set(manifest["dependencies"]["stage5_narration"])
        self.assertTrue({
            "stage4_script", "stage4_source_fidelity_ledger",
            "stage4_coverage_ledger", "stage5_prompt",
        }.issubset(stage5_dependencies))
        stage6_dependencies = set(manifest["dependencies"]["stage6_equivalence_ledger"])
        self.assertTrue({
            "stage4_script", "stage5_narration", "stage4_source_fidelity_ledger",
            "stage4_coverage_ledger", "stage6_prompt",
        }.issubset(stage6_dependencies))

        script_invalidations = set(manifest["invalidate_on_change"]["stage4_script"])
        self.assertTrue({
            "stage4_source_fidelity_ledger", "stage4_coverage_ledger",
            "stage5_narration", "stage6_editing_package",
            "stage6_equivalence_ledger", "stage6_visual_alignment_ledger", "stage7",
        }.issubset(script_invalidations))

    def test_checkpoint_gate_and_hashes_match_the_manifest_artifacts(self):
        checkpoint_section = self.skill.split("### قالب checkpoint نسخه‌دار", 1)[1]
        fence = chr(96) * 3
        checkpoint_yaml = checkpoint_section.split(fence + "yaml", 1)[1].split(fence, 1)[0]
        checkpoint = yaml.safe_load(checkpoint_yaml)

        self.assertEqual(checkpoint["stage4_gates"]["stage5_allowed"], False)
        self.assertTrue({
            "stage4_script", "stage4_source_fidelity_ledger", "stage4_coverage_ledger",
            "stage6_editing_package", "stage6_equivalence_ledger", "stage6_visual_alignment_ledger",
        }.issubset(set(checkpoint["output_hashes"])))
        self.assertEqual(
            set(checkpoint["dependencies"]["stage4_source_fidelity_ledger"]),
            {"stage1_cleaned_source", "stage3_summary", "stage3_ledger",
             "stage4_script", "stage4_prompt"},
        )
        self.assertEqual(
            set(checkpoint["dependencies"]["stage4_coverage_ledger"]),
            {"stage3_ledger", "stage4_script", "stage4_prompt"},
        )
        self.assertTrue({
            "stage4_script", "stage4_source_fidelity_ledger",
            "stage4_coverage_ledger", "stage5_prompt",
        }.issubset(set(checkpoint["dependencies"]["stage5_narration"])))


if __name__ == "__main__":
    unittest.main()
