#!/usr/bin/env python3
"""Structural validator for Book Content Pipeline deliverables.

This checks file presence and exact narration anchors in the Stage 6 JSON
coverage manifest. It does not prove semantic fidelity or complete coverage
between anchors.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_FILES = (
    "01-final-narration.md",
    "02-editing-package.md",
    "03-youtube-seo-publishing.md",
)


def fail(message: str) -> None:
    raise ValueError(message)


def load_manifest(editing_text: str) -> dict:
    candidates = re.findall(r"```json\s*(.*?)\s*```", editing_text, flags=re.DOTALL)
    for candidate in candidates:
        try:
            payload = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict) and "schema_version" in payload and "segments" in payload:
            return payload
    fail("No valid JSON coverage manifest found in the editing package.")
    raise AssertionError("unreachable")


def validate(output_dir: Path) -> list[str]:
    messages: list[str] = []
    contents: dict[str, str] = {}
    for filename in REQUIRED_FILES:
        path = output_dir / filename
        if not path.is_file():
            fail(f"Missing required deliverable: {filename}")
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            fail(f"Required deliverable is empty: {filename}")
        contents[filename] = text
    messages.append("PASS: all three required deliverables exist and are non-empty.")

    manifest = load_manifest(contents["02-editing-package.md"])
    if manifest.get("schema_version") != 1:
        fail("Unsupported coverage manifest schema_version; expected 1.")
    segments = manifest.get("segments")
    if not isinstance(segments, list) or not segments:
        fail("Coverage manifest 'segments' must be a non-empty array.")

    seen_ids: set[str] = set()
    narration = contents["01-final-narration.md"]
    cursor = 0
    for index, segment in enumerate(segments, start=1):
        if not isinstance(segment, dict):
            fail(f"Segment {index} must be a JSON object.")
        segment_id = segment.get("id")
        start = segment.get("start")
        end = segment.get("end")
        if not isinstance(segment_id, str) or not segment_id.strip():
            fail(f"Segment {index} has no valid id.")
        if segment_id in seen_ids:
            fail(f"Duplicate coverage segment id: {segment_id}")
        seen_ids.add(segment_id)
        if not isinstance(start, str) or not start.strip():
            fail(f"Segment {segment_id} has no exact start anchor.")
        if not isinstance(end, str) or not end.strip():
            fail(f"Segment {segment_id} has no exact end anchor.")

        start_at = narration.find(start, cursor)
        if start_at < 0:
            fail(f"Start anchor for {segment_id} is missing or out of order: {start!r}")
        end_at = narration.find(end, start_at + len(start))
        if end_at < 0:
            fail(f"End anchor for {segment_id} is missing or precedes its start: {end!r}")
        cursor = end_at + len(end)
    messages.append(
        f"PASS: {len(segments)} unique coverage segments have exact, ordered start/end anchors."
    )
    messages.append(
        "LIMIT: anchor checks do not prove that every word between anchors is semantically covered."
    )
    return messages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    try:
        for message in validate(args.output_dir):
            print(message)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
