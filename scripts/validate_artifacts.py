#!/usr/bin/env python3
"""Structural validator for Book Content Pipeline deliverables.

Checks required files, the human-readable Stage 6 coverage table, ordered
narration anchors, and unassigned spoken text between/around segments.
It does not prove semantic fidelity or coverage inside a segment.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

REQUIRED_FILES = (
    "01-final-narration.md",
    "02-editing-package.md",
    "03-youtube-seo-publishing.md",
)

REQUIRED_COVERAGE_HEADERS = (
    "شناسه",
    "عبارت دقیق آغاز",
    "عبارت دقیق پایان",
    "مضمون دقیق این بازه",
    "نوع پوشش",
    "توضیح تدوین",
)

EXECUTION_MARKER_RE = re.compile(
    r"\[(?:"
    r"مکث کوتاه|مکث تأکیدی|مکث|پایان بخش|"
    r"تأکید\s*:\s*[^\]]+|"
    r"تلفظ\s*:\s*[^\]]+"
    r")\]"
)


def fail(message: str) -> None:
    raise ValueError(message)


def _split_markdown_table_row(line: str) -> list[str]:
    """Split a pipe table row while allowing an escaped literal pipe in cells."""
    value = line.strip()
    if not value.startswith("|") or not value.endswith("|"):
        return []

    body = value[1:-1]
    cells: list[str] = []
    current: list[str] = []
    index = 0
    while index < len(body):
        char = body[index]
        if char == "\\" and index + 1 < len(body) and body[index + 1] == "|":
            current.append("|")
            index += 2
            continue
        if char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
        index += 1

    cells.append("".join(current).strip())
    return cells


def load_coverage_table(editing_text: str) -> list[dict[str, str]]:
    """Read the one Stage 6 human-readable table that carries narration anchors."""
    lines = editing_text.splitlines()
    matching_headers: list[tuple[int, list[str], int, int, int, int, int, int]] = []
    required_headers = tuple(item.lower() for item in REQUIRED_COVERAGE_HEADERS)

    for line_index, line in enumerate(lines):
        cells = _split_markdown_table_row(line)
        if not cells:
            continue
        header = tuple(re.sub(r"\s+", " ", cell).strip().lower() for cell in cells)
        # A table containing all required labels but extra, duplicated, or reordered
        # columns is malformed rather than a valid superset.
        if set(required_headers).issubset(set(header)) and header != required_headers:
            fail(
                "Coverage table must contain exactly the six required columns "
                "in the prescribed order; extra, missing, duplicated, or reordered columns are not allowed."
            )
        if header == required_headers:
            matching_headers.append((line_index, cells, 0, 1, 2, 3, 4, 5))

    if not matching_headers:
        fail(
            "No human-readable coverage table found. Expected columns: "
            "'شناسه', 'عبارت دقیق آغاز', 'عبارت دقیق پایان', "
            "'مضمون دقیق این بازه', 'نوع پوشش', and 'توضیح تدوین'."
        )
    if len(matching_headers) != 1:
        fail("Expected exactly one narration coverage table in the editing package.")

    (
        header_line, header_cells, id_index, start_index, end_index,
        summary_index, coverage_type_index, note_index
    ) = matching_headers[0]
    delimiter_index = header_line + 1
    delimiter_cells = _split_markdown_table_row(lines[delimiter_index]) if delimiter_index < len(lines) else []
    if len(delimiter_cells) != len(header_cells) or not all(
        re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in delimiter_cells
    ):
        fail("Coverage table is missing its Markdown header separator.")

    segments: list[dict[str, str]] = []
    for line_index, line in enumerate(lines[delimiter_index + 1:], start=delimiter_index + 1):
        if not line.strip():
            continue
        cells = _split_markdown_table_row(line)
        if not cells:
            if segments:
                break
            continue
        if len(cells) != len(header_cells):
            next_index = line_index + 1
            while next_index < len(lines) and not lines[next_index].strip():
                next_index += 1
            next_cells = _split_markdown_table_row(lines[next_index]) if next_index < len(lines) else []
            is_next_table = (
                len(next_cells) == len(cells)
                and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in next_cells)
            )
            if is_next_table:
                break
            fail("Coverage table row has a different number of columns than its header.")
        segment_id = cells[id_index].strip()
        if not re.fullmatch(r"S\d{2,}", segment_id):
            # A different Markdown table may follow the coverage table. Detect its
            # header by the separator on the next non-empty line; malformed coverage
            # rows without that structure still fail.
            next_index = line_index + 1
            while next_index < len(lines) and not lines[next_index].strip():
                next_index += 1
            next_cells = _split_markdown_table_row(lines[next_index]) if next_index < len(lines) else []
            is_next_table = (
                len(next_cells) == len(cells)
                and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in next_cells)
            )
            if is_next_table:
                break
            fail(f"Invalid coverage segment id in table; expected S01, S02, ...: {segment_id!r}")
        segments.append({
            "id": segment_id,
            "start": cells[start_index],
            "end": cells[end_index],
            "summary": cells[summary_index],
            "coverage_type": cells[coverage_type_index],
            "note": cells[note_index],
        })

    if not segments:
        fail("Coverage table contains no segment rows.")
    return segments


def _fold_char(char: str) -> str:
    if "۰" <= char <= "۹":
        return str(ord(char) - ord("۰"))
    if "٠" <= char <= "٩":
        return str(ord(char) - ord("٠"))
    if char in ("ي", "ى"):
        return "ی"
    if char == "ك":
        return "ک"
    if char in ("أ", "إ", "آ", "ٱ"):
        return "ا"
    if char == "\u200c":
        return " "
    if unicodedata.category(char) in ("Mn", "Me"):
        return ""
    return char


def normalize_text(value: str) -> str:
    """Remove approved annotations and normalize text for anchor matching."""
    without_markers = EXECUTION_MARKER_RE.sub("", value)
    output: list[str] = []

    for original_char in without_markers:
        for char in _fold_char(original_char):
            if char.isspace():
                if output and output[-1] == " ":
                    continue
                output.append(" ")
            else:
                output.append(char)

    normalized = "".join(output).strip()
    return re.sub(r"\s+([،؛:,.!?؟…])", r"\1", normalized)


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
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            fail(f"Required deliverable is empty: {filename}")
        contents[filename] = content
    messages.append("PASS: all three required deliverables exist and are non-empty.")

    segments = load_coverage_table(contents["02-editing-package.md"])
    narration = normalize_text(contents["01-final-narration.md"])
    seen_ids: set[str] = set()
    previous_end: int | None = None

    for row_index, segment in enumerate(segments, start=1):
        segment_id = segment["id"]
        start = segment["start"]
        end = segment["end"]

        if segment_id in seen_ids:
            fail(f"Duplicate coverage segment id: {segment_id}")
        seen_ids.add(segment_id)
        expected_id = f"S{row_index:02d}"
        if segment_id != expected_id:
            fail(
                f"Coverage segment ids must be contiguous from S01; "
                f"expected {expected_id}, found {segment_id}."
            )
        for field_name, label in (
            ("summary", "spoken-range summary"),
            ("coverage_type", "coverage type"),
            ("note", "editing note"),
        ):
            if not segment[field_name].strip():
                fail(f"Segment {segment_id} has an empty {label}.")
        if not start.strip():
            fail(f"Segment {segment_id} has no exact start anchor.")
        if not end.strip():
            fail(f"Segment {segment_id} has no exact end anchor.")

        normalized_start = normalize_text(start)
        normalized_end = normalize_text(end)
        if not normalized_start or not normalized_end:
            fail(f"Segment {segment_id} has an empty anchor after normalization.")

        cursor = previous_end if previous_end is not None else 0
        start_at = narration.find(normalized_start, cursor)
        if start_at < 0:
            fail(f"Start anchor for {segment_id} is missing or out of order: {start!r}")

        if previous_end is None:
            if _has_unassigned_words(narration[:start_at]):
                fail("Uncovered spoken words appear before the first coverage segment.")
        else:
            gap = narration[previous_end:start_at]
            if _has_unassigned_words(gap):
                fail(
                    f"Uncovered narration between segments before {segment_id}; "
                    "adjacent coverage segments must leave no spoken words unassigned."
                )

        end_at = narration.find(normalized_end, start_at)
        if end_at < 0 or (
            normalized_start != normalized_end
            and end_at < start_at + len(normalized_start)
        ):
            fail(f"End anchor for {segment_id} is missing or precedes its start: {end!r}")

        previous_end = end_at + len(normalized_end)

    trailing_gap = narration[previous_end if previous_end is not None else 0:]
    if _has_unassigned_words(trailing_gap):
        fail("Uncovered spoken words appear after the final coverage segment.")

    messages.append(
        f"PASS: {len(segments)} coverage rows have unique, normalized, ordered narration anchors."
    )
    messages.append(
        "PASS: no unassigned spoken words appear before, between, or after coverage segments."
    )
    messages.append(
        "LIMIT: structural checks do not prove that each visual note semantically matches its own narration range, "
        "nor do they prove source fidelity or Stage 4/5 equivalence; independent evidence-based audits are required."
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
