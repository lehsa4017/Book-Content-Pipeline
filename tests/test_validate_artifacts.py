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
            "Opening sentence. Middle content. Final sentence. Closing words.", encoding="utf-8"
        )
        manifest = {
            "schema_version": 1,
            "segments": [
                {"id": "S01", "start": "Opening sentence.", "end": "Middle content."},
                {"id": "S02", "start": "Final sentence.", "end": "Closing words."},
            ],
        }
        (self.root / "02-editing-package.md").write_text(
            "Coverage manifest:\n\n```json\n"
            + json.dumps(manifest)
            + "\n```\n",
            encoding="utf-8",
        )
        (self.root / "03-youtube-seo-publishing.md").write_text(
            "Publishing package", encoding="utf-8"
        )

    def test_valid_deliverables_pass(self):
        messages = validate(self.root)
        self.assertTrue(any("all three" in item for item in messages))

    def test_missing_file_fails(self):
        (self.root / "03-youtube-seo-publishing.md").unlink()
        with self.assertRaisesRegex(ValueError, "Missing required"):
            validate(self.root)

    def test_out_of_order_anchor_fails(self):
        package = self.root / "02-editing-package.md"
        manifest = {
            "schema_version": 1,
            "segments": [
                {"id": "S01", "start": "Final sentence.", "end": "Closing words."},
                {"id": "S02", "start": "Opening sentence.", "end": "Middle content."},
            ],
        }
        package.write_text(
            "```json\n" + json.dumps(manifest) + "\n```", encoding="utf-8"
        )
        with self.assertRaisesRegex(ValueError, "missing or out of order"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
