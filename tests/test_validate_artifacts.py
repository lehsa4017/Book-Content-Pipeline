import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_artifacts import validate, validate_internal_ledgers


class ValidateArtifactsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.write_narration(
            "Opening sentence. Middle content. Final sentence. Closing words."
        )
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content."),
            ("S02", "Final sentence.", "Closing words."),
        ])
        (self.root / "03-youtube-seo-publishing.md").write_text(
            "Publishing package", encoding="utf-8"
        )

    def write_coverage_table(self, segments):
        lines = [
            "## ۲. نقشه تدوین به ترتیب نریشن",
            "",
            "| شناسه | عبارت دقیق آغاز | عبارت دقیق پایان | مضمون دقیق این بازه | نوع پوشش | توضیح تدوین |",
            "|---|---|---|---|---|---|",
        ]
        for segment in segments:
            if len(segment) == 3:
                segment_id, start, end = segment
                summary, coverage_type, note = (
                    "Summary for this narration range",
                    "A-Roll",
                    "Keep A-Roll for this range",
                )
            elif len(segment) == 6:
                segment_id, start, end, summary, coverage_type, note = segment
            else:
                raise ValueError("Coverage fixture rows must contain 3 or 6 fields.")
            lines.append(
                f"| {segment_id} | {start} | {end} | {summary} | {coverage_type} | {note} |"
            )
        (self.root / "02-editing-package.md").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )

    def write_raw_coverage_table(self, headers, rows):
        lines = [
            "## ۲. نقشه تدوین به ترتیب نریشن",
            "",
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
        ]
        lines.extend("| " + " | ".join(row) + " |" for row in rows)
        (self.root / "02-editing-package.md").write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )

    def write_narration(self, narration):
        (self.root / "01-final-narration.md").write_text(
            narration, encoding="utf-8"
        )

    def test_valid_deliverables_and_human_table_pass_without_json(self):
        messages = validate(self.root)
        self.assertTrue(any("all three" in item for item in messages))
        self.assertTrue(any("coverage rows" in item for item in messages))
        self.assertTrue(any("before, between, or after" in item for item in messages))
        self.assertTrue(any("do not prove that each visual note" in item for item in messages))
        self.assertTrue(any(item.startswith("SKIP: internal Stage 4/6 ledgers") for item in messages))
        package = (self.root / "02-editing-package.md").read_text(encoding="utf-8")
        self.assertNotIn("coverage manifest", package.lower())

    def test_missing_file_fails(self):
        (self.root / "03-youtube-seo-publishing.md").unlink()
        with self.assertRaisesRegex(ValueError, "Missing required"):
            validate(self.root)

    def test_out_of_order_anchor_fails(self):
        self.write_coverage_table([
            ("S01", "Final sentence.", "Closing words."),
            ("S02", "Opening sentence.", "Middle content."),
        ])
        with self.assertRaisesRegex(ValueError, "before the first"):
            validate(self.root)

    def test_same_start_and_end_anchor_is_valid(self):
        self.write_narration("Opening sentence. Final sentence.")
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Opening sentence."),
            ("S02", "Final sentence.", "Final sentence."),
        ])
        validate(self.root)

    def test_execution_markers_inside_anchor_are_ignored(self):
        self.write_narration("این یک [مکث کوتاه] جملهٔ مهم است. پایان.")
        self.write_coverage_table([
            ("S01", "این یک جملهٔ مهم است.", "پایان."),
        ])
        validate(self.root)

    def test_emphasis_and_pronunciation_annotations_are_ignored(self):
        self.write_narration(
            "این تصمیم مهم است. [تأکید: مهم] نام: OpenAI [تلفظ: OpenAI = اوپن‌ای‌آی]."
        )
        self.write_coverage_table([
            ("S01", "این تصمیم مهم است.", "نام: OpenAI."),
        ])
        validate(self.root)

    def test_arabic_persian_variants_and_half_space_are_normalized(self):
        self.write_narration("مي‌رود و كتاب را می‌خواند.")
        self.write_coverage_table([
            ("S01", "می رود", "کتاب را می خواند."),
        ])
        validate(self.root)

    def test_persian_arabic_and_latin_digits_are_equivalent(self):
        self.write_narration("در سال ۱۴۰۲، شاخص به ١٥ درصد رسید.")
        self.write_coverage_table([
            ("S01", "در سال 1402،", "شاخص به 15 درصد رسید."),
        ])
        validate(self.root)

    def test_unassigned_words_between_segments_fail(self):
        self.write_narration(
            "Opening sentence. This entire paragraph was omitted from the edit map. "
            "Final sentence."
        )
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Opening sentence."),
            ("S02", "Final sentence.", "Final sentence."),
        ])
        with self.assertRaisesRegex(ValueError, "Uncovered narration between"):
            validate(self.root)

    def test_punctuation_between_segments_is_allowed(self):
        self.write_narration("Opening sentence?! ... Final sentence.")
        self.write_coverage_table([
            ("S01", "Opening sentence", "Opening sentence"),
            ("S02", "Final sentence.", "Final sentence."),
        ])
        validate(self.root)

    def test_unassigned_words_before_first_segment_fail(self):
        self.write_narration("An omitted opening. Opening sentence. Final sentence.")
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Opening sentence."),
            ("S02", "Final sentence.", "Final sentence."),
        ])
        with self.assertRaisesRegex(ValueError, "before the first"):
            validate(self.root)

    def test_unassigned_words_after_last_segment_fail(self):
        self.write_narration("Opening sentence. Final sentence. An omitted ending.")
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Opening sentence."),
            ("S02", "Final sentence.", "Final sentence."),
        ])
        with self.assertRaisesRegex(ValueError, "after the final"):
            validate(self.root)

    def test_missing_coverage_table_fails(self):
        (self.root / "02-editing-package.md").write_text(
            "Editing notes without a coverage table", encoding="utf-8"
        )
        with self.assertRaisesRegex(ValueError, "No human-readable coverage table"):
            validate(self.root)

    def test_duplicate_segment_id_fails(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content."),
            ("S01", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "Duplicate coverage segment id"):
            validate(self.root)

    def test_bare_numeric_id_without_s_prefix_fails(self):
        self.write_coverage_table([
            ("01", "Opening sentence.", "Middle content."),
            ("S02", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "Invalid coverage segment id"):
            validate(self.root)

    def test_non_contiguous_segment_ids_fail(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content."),
            ("S03", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "contiguous from S01"):
            validate(self.root)

    def test_empty_spoken_range_summary_fails(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content.", "", "A-Roll", "Keep A-Roll."),
            ("S02", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "empty spoken-range summary"):
            validate(self.root)

    def test_empty_coverage_type_fails(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content.", "Opening and middle.", "", "Keep A-Roll."),
            ("S02", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "empty coverage type"):
            validate(self.root)

    def test_empty_editing_note_fails(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content.", "Opening and middle.", "A-Roll", ""),
            ("S02", "Final sentence.", "Closing words."),
        ])
        with self.assertRaisesRegex(ValueError, "empty editing note"):
            validate(self.root)


    def test_extra_coverage_column_fails(self):
        headers = [
            "شناسه", "عبارت دقیق آغاز", "عبارت دقیق پایان",
            "مضمون دقیق این بازه", "نوع پوشش", "توضیح تدوین", "ستون اضافه",
        ]
        rows = [
            ["S01", "Opening sentence.", "Middle content.", "Opening and middle.", "A-Roll", "Keep A-Roll.", "extra"],
            ["S02", "Final sentence.", "Closing words.", "Final section.", "A-Roll", "Keep A-Roll.", "extra"],
        ]
        self.write_raw_coverage_table(headers, rows)
        with self.assertRaisesRegex(ValueError, "exactly the six required columns"):
            validate(self.root)

    def test_reordered_coverage_columns_fail(self):
        headers = [
            "عبارت دقیق آغاز", "شناسه", "عبارت دقیق پایان",
            "مضمون دقیق این بازه", "نوع پوشش", "توضیح تدوین",
        ]
        rows = [
            ["Opening sentence.", "S01", "Middle content.", "Opening and middle.", "A-Roll", "Keep A-Roll."],
            ["Final sentence.", "S02", "Closing words.", "Final section.", "A-Roll", "Keep A-Roll."],
        ]
        self.write_raw_coverage_table(headers, rows)
        with self.assertRaisesRegex(ValueError, "exactly the six required columns"):
            validate(self.root)

    def test_duplicate_coverage_column_fails(self):
        headers = [
            "شناسه", "عبارت دقیق آغاز", "عبارت دقیق پایان",
            "مضمون دقیق این بازه", "نوع پوشش", "توضیح تدوین", "توضیح تدوین",
        ]
        rows = [
            ["S01", "Opening sentence.", "Middle content.", "Opening and middle.", "A-Roll", "Keep A-Roll.", "duplicate"],
            ["S02", "Final sentence.", "Closing words.", "Final section.", "A-Roll", "Keep A-Roll.", "duplicate"],
        ]
        self.write_raw_coverage_table(headers, rows)
        with self.assertRaisesRegex(ValueError, "No human-readable coverage table|exactly the six required columns"):
            validate(self.root)


    def test_blank_lines_inside_coverage_table_do_not_truncate_rows(self):
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content."),
            ("S02", "Final sentence.", "Closing words."),
        ])
        path = self.root / "02-editing-package.md"
        content = path.read_text(encoding="utf-8")
        content = content.replace("| S01 |", "| S01 |").replace("\n| S02 |", "\n\n| S02 |")
        path.write_text(content, encoding="utf-8")
        validate(self.root)


    def test_unrelated_markdown_table_after_coverage_table_is_ignored(self):
        path = self.root / "02-editing-package.md"
        content = path.read_text(encoding="utf-8")
        content += "\n\n| Other | Data |\n|---|---|\n| note | value |\n"
        path.write_text(content, encoding="utf-8")
        validate(self.root)

    def test_arabic_alef_variants_are_normalized(self):
        self.write_narration("إِنَّ آثَارَ أَحْمَدَ واضحة.")
        self.write_coverage_table([
            ("S01", "ان آثار", "احمد واضحة."),
        ])
        validate(self.root)


    def _valid_internal_ledgers(self):
        return {
            "source": {
                "schema_version": 1,
                "source_scope": "selected_ocr_notes",
                "claims": [{
                    "claim_id": "CLM001",
                    "status": "supported",
                    "script_anchor": "A source-grounded claim.",
                    "source_stage": "stage1_ocr",
                    "source_anchor": "Direct selected OCR evidence.",
                    "evidence": "The Stage 1 anchor directly supports the claim.",
                }],
                "corrections": [],
                "final_status": "pass",
            },
            "coverage": {
                "schema_version": 2,
                "source_ledger_schema_version": 2,
                "final_status": "pass",
                "must_keep": [{
                    "must_keep_id": "MK001",
                    "stage3_coverage": "included",
                    "stage4_coverage": "included",
                    "coverage_mode": "explicit",
                    "source_anchor": "A source anchor for the parent.",
                    "script_anchors": ["A source-grounded claim."],
                    "coverage_evidence": "The parent concept is stated directly.",
                    "preservation_units": [{
                        "preservation_unit_id": "PU001",
                        "stage3_coverage": "included",
                        "stage4_coverage": "included",
                        "coverage_mode": "integrated",
                        "source_anchor": "A direct anchor for the unit.",
                        "script_anchors": ["A source-grounded claim."],
                        "coverage_evidence": "The independent function is preserved.",
                    }],
                }],
            },
            "equivalence": {
                "schema_version": 1,
                "audit_status": "pass",
                "items": [
                    {
                        "item_id": "CLM001",
                        "item_type": "factual_claim",
                        "parent_must_keep_id": None,
                        "stage4_anchors": ["A source-grounded claim."],
                        "stage5_anchors": ["A source-grounded claim."],
                        "transfer_status": "preserved",
                        "audit_status": "pass",
                        "evidence": "The factual claim and its scope remain unchanged.",
                    },
                    {
                        "item_id": "MK001",
                        "item_type": "must_keep",
                        "parent_must_keep_id": None,
                        "stage4_anchors": ["A source-grounded claim."],
                        "stage5_anchors": ["A source-grounded claim."],
                        "transfer_status": "preserved",
                        "audit_status": "pass",
                        "evidence": "The complete semantic function remains in narration.",
                    },
                    {
                        "item_id": "PU001",
                        "item_type": "preservation_unit",
                        "parent_must_keep_id": "MK001",
                        "stage4_anchors": ["A source-grounded claim."],
                        "stage5_anchors": ["A source-grounded claim."],
                        "transfer_status": "preserved",
                        "audit_status": "pass",
                        "evidence": "The independent unit function is preserved.",
                    },
                ],
            },
            "visual": {
                "schema_version": 1,
                "audit_status": "pass",
                "items": [
                    {
                        "segment_id": "S01",
                        "spoken_summary": "Opening sentence. Middle content.",
                        "editing_note": "Keep A-Roll for this range",
                        "visual_decision": "A-Roll",
                        "alignment_reason": "The presenter explains the concept directly.",
                        "audit_status": "pass",
                    },
                    {
                        "segment_id": "S02",
                        "spoken_summary": "Final sentence. Closing words.",
                        "editing_note": "Keep A-Roll for this range",
                        "visual_decision": "A-Roll",
                        "alignment_reason": "The closing reflection benefits from direct address.",
                        "audit_status": "pass",
                    },
                ],
            },
        }

    def write_internal_ledgers(self, source=None, coverage=None, equivalence=None, visual=None):
        documents = self._valid_internal_ledgers()
        documents["source"] = source if source is not None else documents["source"]
        documents["coverage"] = coverage if coverage is not None else documents["coverage"]
        documents["equivalence"] = equivalence if equivalence is not None else documents["equivalence"]
        documents["visual"] = visual if visual is not None else documents["visual"]
        self.run_dir = self.root / "run"
        stage4 = self.run_dir / "artifacts" / "stage-04"
        stage6 = self.run_dir / "artifacts" / "stage-06-audit"
        stage4.mkdir(parents=True, exist_ok=True)
        stage6.mkdir(parents=True, exist_ok=True)
        stage1 = self.run_dir / "artifacts" / "stage-01"
        stage5 = self.run_dir / "artifacts" / "stage-05"
        stage1.mkdir(parents=True, exist_ok=True)
        stage5.mkdir(parents=True, exist_ok=True)
        (stage1 / "cleaned-notes.md").write_text(
            """Direct selected OCR evidence.
A source anchor for the parent.
A direct anchor for the unit.""",
            encoding="utf-8",
        )
        (stage4 / "youtube-script.md").write_text(
            "A source-grounded claim.", encoding="utf-8"
        )
        (stage5 / "final-narration.md").write_text(
            "A source-grounded claim.", encoding="utf-8"
        )
        for key, path in (
            ("source", stage4 / "source-fidelity-ledger.yaml"),
            ("coverage", stage4 / "coverage-ledger.yaml"),
            ("equivalence", stage6 / "equivalence-ledger.yaml"),
            ("visual", stage6 / "visual-alignment-ledger.yaml"),
        ):
            # JSON is a valid YAML 1.2 subset and keeps fixtures dependency-neutral.
            path.write_text(json.dumps(documents[key], ensure_ascii=False), encoding="utf-8")

    def test_internal_ledgers_pass_with_resolved_cross_references(self):
        self.write_internal_ledgers()
        messages = validate_internal_ledgers(self.run_dir)
        self.assertEqual(len([m for m in messages if m.startswith("PASS:")]), 4)

    def test_missing_internal_ledger_fails_closed(self):
        self.write_internal_ledgers()
        (self.run_dir / "artifacts" / "stage-04" / "source-fidelity-ledger.yaml").unlink()
        with self.assertRaisesRegex(ValueError, "Missing internal ledger"):
            validate_internal_ledgers(self.run_dir)

    def test_source_fidelity_requires_stage1_not_derived_evidence(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["source_stage"] = "stage3_ledger"
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "direct Stage 1 OCR evidence"):
            validate_internal_ledgers(self.run_dir)

    def test_source_fidelity_empty_claims_cannot_pass(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"] = []
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "claims must contain at least one"):
            validate_internal_ledgers(self.run_dir)

    def test_source_fidelity_cannot_pass_with_unsupported_claim(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["status"] = "unsupported"
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "cannot pass"):
            validate_internal_ledgers(self.run_dir)

    def test_internal_ledger_anchor_must_be_unique(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["script_anchor"] = "A source-grounded"
        self.write_internal_ledgers(source=documents["source"])
        script = self.run_dir / "artifacts" / "stage-04" / "youtube-script.md"
        script.write_text("A source-grounded claim. A source-grounded claim.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "is ambiguous"):
            validate_internal_ledgers(self.run_dir)

    def test_source_fidelity_source_anchor_must_exist_in_stage1_artifact(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["source_anchor"] = "Invented OCR evidence."
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "source_anchor does not resolve"):
            validate_internal_ledgers(self.run_dir)

    def test_source_fidelity_script_anchor_must_exist_in_stage4_artifact(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["script_anchor"] = "Invented script phrase."
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "script_anchor does not resolve"):
            validate_internal_ledgers(self.run_dir)

    def test_anchor_empty_after_normalization_fails_cleanly(self):
        documents = self._valid_internal_ledgers()
        documents["source"]["claims"][0]["script_anchor"] = "[مکث]"
        self.write_internal_ledgers(source=documents["source"])
        with self.assertRaisesRegex(ValueError, "empty or non-verbal after normalization"):
            validate_internal_ledgers(self.run_dir)

    def test_coverage_source_anchor_must_exist_in_stage1_artifact(self):
        documents = self._valid_internal_ledgers()
        documents["coverage"]["must_keep"][0]["source_anchor"] = "Invented parent evidence."
        self.write_internal_ledgers(coverage=documents["coverage"])
        with self.assertRaisesRegex(ValueError, "source_anchor does not resolve"):
            validate_internal_ledgers(self.run_dir)

    def test_coverage_script_anchor_must_exist_in_stage4_script(self):
        documents = self._valid_internal_ledgers()
        documents["coverage"]["must_keep"][0]["script_anchors"] = ["Invented script phrase."]
        self.write_internal_ledgers(coverage=documents["coverage"])
        with self.assertRaisesRegex(ValueError, "script_anchors\\[1\\] does not resolve"):
            validate_internal_ledgers(self.run_dir)

    def test_equivalence_stage5_anchor_must_exist_in_stage5_narration(self):
        documents = self._valid_internal_ledgers()
        documents["equivalence"]["items"][0]["stage5_anchors"] = ["Invented narration phrase."]
        self.write_internal_ledgers(equivalence=documents["equivalence"])
        with self.assertRaisesRegex(ValueError, "stage5_anchors\\[1\\] does not resolve"):
            validate_internal_ledgers(self.run_dir)

    def test_missing_canonical_text_artifacts_fail_closed(self):
        for relative_path in (
            "artifacts/stage-01/cleaned-notes.md",
            "artifacts/stage-04/youtube-script.md",
            "artifacts/stage-05/final-narration.md",
        ):
            with self.subTest(path=relative_path):
                self.write_internal_ledgers()
                (self.run_dir / relative_path).unlink()
                with self.assertRaisesRegex(ValueError, "Missing required run artifact"):
                    validate_internal_ledgers(self.run_dir)

    def test_coverage_parent_cannot_pass_with_incomplete_child(self):
        documents = self._valid_internal_ledgers()
        documents["coverage"]["must_keep"][0]["preservation_units"][0]["stage4_coverage"] = "partial"
        self.write_internal_ledgers(coverage=documents["coverage"])
        with self.assertRaisesRegex(ValueError, "cannot be included while"):
            validate_internal_ledgers(self.run_dir)

    def test_duplicate_coverage_ids_fail(self):
        documents = self._valid_internal_ledgers()
        documents["coverage"]["must_keep"][0]["preservation_units"][0]["preservation_unit_id"] = "MK001"
        self.write_internal_ledgers(coverage=documents["coverage"])
        with self.assertRaisesRegex(ValueError, "Duplicate Stage 4 ledger ID"):
            validate_internal_ledgers(self.run_dir)

    def test_equivalence_requires_every_source_fidelity_claim(self):
        documents = self._valid_internal_ledgers()
        documents["equivalence"]["items"] = [
            item for item in documents["equivalence"]["items"]
            if item["item_type"] != "factual_claim"
        ]
        self.write_internal_ledgers(equivalence=documents["equivalence"])
        with self.assertRaisesRegex(ValueError, "missing Stage 4 coverage item"):
            validate_internal_ledgers(self.run_dir)

    def test_equivalence_parent_reference_must_resolve(self):
        documents = self._valid_internal_ledgers()
        documents["equivalence"]["items"][1]["parent_must_keep_id"] = "MK999"
        self.write_internal_ledgers(equivalence=documents["equivalence"])
        with self.assertRaisesRegex(ValueError, "incorrect parent_must_keep_id"):
            validate_internal_ledgers(self.run_dir)

    def test_equivalence_cannot_pass_with_blocking_item(self):
        documents = self._valid_internal_ledgers()
        documents["equivalence"]["items"][1]["transfer_status"] = "partial"
        documents["equivalence"]["items"][1]["audit_status"] = "blocking"
        self.write_internal_ledgers(equivalence=documents["equivalence"])
        with self.assertRaisesRegex(ValueError, "top-level audit_status"):
            validate_internal_ledgers(self.run_dir)

    def test_missing_visual_alignment_ledger_fails_closed(self):
        self.write_internal_ledgers()
        (self.run_dir / "artifacts" / "stage-06-audit" / "visual-alignment-ledger.yaml").unlink()
        with self.assertRaisesRegex(ValueError, "Missing internal ledger"):
            validate_internal_ledgers(self.run_dir)

    def test_visual_alignment_ids_must_match_final_table(self):
        self.write_internal_ledgers()
        with self.assertRaisesRegex(ValueError, "must exactly match the editing table"):
            validate_internal_ledgers(
                self.run_dir,
                expected_segments=[{"id": "S01", "summary": "Only one segment."}],
            )

    def test_visual_alignment_editing_note_must_match_its_table_row(self):
        documents = self._valid_internal_ledgers()
        documents["visual"]["items"][0]["editing_note"] = "Use unrelated archival footage"
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content.",
             "Opening sentence. Middle content.", "A-Roll", "Keep A-Roll for this range"),
            ("S02", "Final sentence.", "Closing words.",
             "Final sentence. Closing words.", "A-Roll", "Keep A-Roll for this range"),
        ])
        self.write_internal_ledgers(visual=documents["visual"])
        with self.assertRaisesRegex(ValueError, "editing_note does not match"):
            validate(self.root, run_dir=self.run_dir)

    def test_visual_alignment_review_status_blocks(self):
        documents = self._valid_internal_ledgers()
        documents["visual"]["items"][0]["audit_status"] = "needs_review"
        documents["visual"]["audit_status"] = "needs_review"
        self.write_internal_ledgers(visual=documents["visual"])
        with self.assertRaisesRegex(ValueError, "needs_review"):
            validate_internal_ledgers(self.run_dir)

    def test_malformed_yaml_fails(self):
        self.write_internal_ledgers()
        path = self.run_dir / "artifacts" / "stage-04" / "coverage-ledger.yaml"
        path.write_text("must_keep: [unterminated", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Cannot read Stage 4 Coverage YAML"):
            validate_internal_ledgers(self.run_dir)

    def test_repeated_end_phrase_is_resolved_by_following_segment_context(self):
        self.write_narration(
            "Opening sentence. The repeated ending appears here. More explanation. "
            "The repeated ending. Next section starts. Closing words."
        )
        self.write_coverage_table([
            ("S01", "Opening sentence.", "The repeated ending"),
            ("S02", "Next section starts.", "Closing words."),
        ])
        validate(self.root)

    def test_repeated_start_phrase_inside_prior_segment_is_resolved_by_order_context(self):
        self.write_narration(
            "Opening sentence. The phrase Next section starts appears as an example. "
            "Middle content. Next section starts. Closing words."
        )
        self.write_coverage_table([
            ("S01", "Opening sentence.", "Middle content."),
            ("S02", "Next section starts.", "Closing words."),
        ])
        validate(self.root)

    def test_overlapping_start_and_end_matches_are_rejected(self):
        self.write_narration("aba")
        self.write_coverage_table([("S01", "aba", "ba")])
        with self.assertRaisesRegex(ValueError, "End anchor"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
