import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_artifacts import validate


class ValidateArtifactsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "01-final-narration.md").write_text(
            "Opening sentence. Middle content. Final sentence. Closing words.",
            encoding="utf-8",
        )
        self.write_manifest([
            {"id": "S01", "start": "Opening sentence.", "end": "Middle content."},
            {"id": "S02", "start": "Final sentence.", "end": "Closing words."},
        ])
        (self.root / "03-youtube-seo-publishing.md").write_text(
            "Publishing package", encoding="utf-8"
        )

    def write_manifest(self, segments):
        manifest = {"schema_version": 1, "segments": segments}
        fence = chr(96) * 3
        (self.root / "02-editing-package.md").write_text(
            "Coverage manifest:\n\n" + fence + "json\n"
            + json.dumps(manifest, ensure_ascii=False)
            + "\n" + fence + "\n",
            encoding="utf-8",
        )

    def write_narration(self, narration):
        (self.root / "01-final-narration.md").write_text(
            narration, encoding="utf-8"
        )

    def test_valid_deliverables_pass(self):
        messages = validate(self.root)
        self.assertTrue(any("all three" in item for item in messages))
        self.assertTrue(any("no unassigned spoken words" in item for item in messages))

    def test_missing_file_fails(self):
        (self.root / "03-youtube-seo-publishing.md").unlink()
        with self.assertRaisesRegex(ValueError, "Missing required"):
            validate(self.root)

    def test_out_of_order_anchor_fails(self):
        self.write_manifest([
            {"id": "S01", "start": "Final sentence.", "end": "Closing words."},
            {"id": "S02", "start": "Opening sentence.", "end": "Middle content."},
        ])
        with self.assertRaisesRegex(ValueError, "missing or out of order"):
            validate(self.root)

    def test_same_start_and_end_anchor_is_valid(self):
        self.write_narration("Opening sentence. Final sentence.")
        self.write_manifest([
            {"id": "S01", "start": "Opening sentence.", "end": "Opening sentence."},
            {"id": "S02", "start": "Final sentence.", "end": "Final sentence."},
        ])
        validate(self.root)

    def test_execution_markers_inside_anchor_are_ignored(self):
        self.write_narration("این یک [مکث کوتاه] جملهٔ مهم است. پایان.")
        self.write_manifest([
            {"id": "S01", "start": "این یک جمله مهم است.", "end": "پایان."},
        ])
        validate(self.root)

    def test_emphasis_and_pronunciation_annotations_are_ignored(self):
        self.write_narration(
            "این تصمیم مهم است. [تأکید: مهم] نام: OpenAI [تلفظ: OpenAI = اوپن‌ای‌آی]."
        )
        self.write_manifest([
            {"id": "S01", "start": "این تصمیم مهم است.", "end": "نام: OpenAI."},
        ])
        validate(self.root)

    def test_arabic_persian_variants_and_half_space_are_normalized(self):
        self.write_narration("مي‌رود و كتاب را می‌خواند.")
        self.write_manifest([
            {"id": "S01", "start": "می رود", "end": "کتاب را می خواند."},
        ])
        validate(self.root)

    def test_unassigned_words_between_segments_fail(self):
        self.write_narration(
            "Opening sentence. This entire paragraph was omitted from the edit map. "
            "Final sentence."
        )
        self.write_manifest([
            {"id": "S01", "start": "Opening sentence.", "end": "Opening sentence."},
            {"id": "S02", "start": "Final sentence.", "end": "Final sentence."},
        ])
        with self.assertRaisesRegex(ValueError, "Uncovered narration"):
            validate(self.root)

    def test_punctuation_between_segments_is_allowed(self):
        self.write_narration("Opening sentence?! ... Final sentence.")
        self.write_manifest([
            {"id": "S01", "start": "Opening sentence", "end": "Opening sentence"},
            {"id": "S02", "start": "Final sentence.", "end": "Final sentence."},
        ])
        validate(self.root)


if __name__ == "__main__":
    unittest.main()
