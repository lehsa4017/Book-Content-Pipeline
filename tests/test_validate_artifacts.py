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
            "| شناسه | عبارت دقیق آغاز | عبارت دقیق پایان | نوع پوشش | توضیح تدوین |",
            "|---|---|---|---|---|",
        ]
        for segment_id, start, end in segments:
            lines.append(
                f"| {segment_id} | {start} | {end} | A-Roll | Visual note |"
            )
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


if __name__ == "__main__":
    unittest.main()
