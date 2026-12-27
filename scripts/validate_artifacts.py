#!/usr/bin/env python3
"""Structural validator for Book Content Pipeline deliverables.

Checks required files, ordered narration anchors after removing approved
execution annotations, and unassigned spoken text between adjacent segments.
It does not prove semantic fidelity or coverage inside a segment.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

REQUIRED_FILES = (
    "01-final-narration.md",
    "02-editing-package.md",
    "03-youtube-seo-publishing.md",
)

EXECUTION_MARKER_RE = re.compile(
    r"\[(?:"
    r"مکث کوتاه|مکث|مکث تأکیدی|پایان بخش|"
    r"تأکید\s*:\s*[^\]]+|"
    r"تلفظ\s*:\s*[^\]]+"
    r")\]"
)


def fail(message: str) -> None:
    raise ValueError(message)


def load_manifest(editing_text: str) -> dict:
    fence = re.escape(chr(96) * 3)
    candidates = re.findall(fence + r"json\s*(.*?)\s*" + fence, editing_text, flags=re.DOTALL)
    for candidate in candidates:
        try:
            payload = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict) and "schema_version" in payload and "segments" in payload:
            return payload
    fail("No valid JSON coverage manifest found in the editing package.")
    raise AssertionError("unreachable")


def _fold_char(char: str) -> str:
    if char in ("ي", "ى"):
        return "ی"
    if char == "ك":
        return "ک"
    if char == "\u200c":
        return " "
    if unicodedata.category(char) in ("Mn", "Me"):
        return ""
    return char


def normalize_with_offsets(value: str) -> tuple[str, list[int], list[int]]:
    """Normalize text while retaining source offsets for ordered matching."""
    without_markers = EXECUTION_MARKER_RE.sub(
        lambda match: " " * len(match.group()), value
    )
    output: list[str] = []
    starts: list[int] = []
    ends: list[int] = []

    for index, original_char in enumerate(without_markers):
        for char in _fold_char(original_char):
            if char.isspace():
                if output and output[-1] == " ":
                    continue
                output.append(" ")
            else:
                output.append(char)
            starts.append(index)
            ends.append(index + 1)

    while output and output[0] == " ":
        output.pop(0)
        starts.pop(0)
        ends.pop(0)
    while output and output[-1] == " ":
        output.pop()
        starts.pop()
        ends.pop()

    return "".join(output), starts, ends


def _has_unassigned_words(gap: str) -> bool:
    """Segment boundaries may contain punctuation/spacing, never spoken words."""
    return any(char.isalnum() or char == "_" for char in gap)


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

    narration, _, _ = normalize_with_offsets(contents["01-final-narration.md"])
    seen_ids: set[str] = set()
    cursor = 0
    previous_end: int | None = None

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

        normalized_start, _, _ = normalize_with_offsets(start)
        normalized_end, _, _ = normalize_with_offsets(end)
        if not normalized_start or not normalized_end:
            fail(f"Segment {segment_id} has an empty anchor after normalization.")

        start_at = narration.find(normalized_start, cursor)
        if start_at < 0:
            fail(f"Start anchor for {segment_id} is missing or out of order: {start!r}")

        if previous_end is not None:
            gap = narration[previous_end:start_at]
            if _has_unassigned_words(gap):
                fail(
                    f"Uncovered narration between segments before {segment_id}; "
                    "adjacent coverage segments must leave no spoken words unassigned."
                )

        # Searching from start_at deliberately permits start == end.
        end_at = narration.find(normalized_end, start_at)
        if end_at < 0:
            fail(f"End anchor for {segment_id} is missing or precedes its start: {end!r}")

        end_exclusive = end_at + len(normalized_end)
        cursor = end_exclusive
        previous_end = end_exclusive

    messages.append(
        f"PASS: {len(segments)} unique coverage segments have normalized, ordered anchors."
    )
    messages.append(
        "PASS: no unassigned spoken words occur between adjacent coverage segments."
    )
    messages.append(
        "LIMIT: checks do not prove semantic coverage inside a segment or source fidelity; "
        "human/model review is still required."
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
