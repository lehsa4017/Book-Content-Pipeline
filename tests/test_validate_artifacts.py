import tempfile
import unittest
from pathlib import Path

from scripts.validate_artifacts import validate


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
        content += "\\n\\n| Other | Data |\\n|---|---|\\n| note | value |\\n"
        path.write_text(content, encoding="utf-8")
        validate(self.root)

    def test_arabic_alef_variants_are_normalized(self):
        self.write_narration("إِنَّ آثَارَ أَحْمَدَ واضحة.")
        self.write_coverage_table([
            ("S01", "ان آثار", "احمد واضحة."),
        ])
        validate(self.root)

if __name__ == "__main__":
    unittest.main()
