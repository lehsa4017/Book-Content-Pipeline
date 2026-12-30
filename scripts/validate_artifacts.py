#!/usr/bin/env python3
"""Structural validator for Book Content Pipeline deliverables.

Checks the three final deliverables, the human-readable Stage 6 coverage table,
ordered narration anchors, and (optionally) the three internal YAML ledgers.
Structural ledger checks do not prove semantic fidelity or LLM behavior.
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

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




LEDGER_ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,63}$")
SOURCE_FIDELITY_STATUSES = {"supported", "faithful_paraphrase", "unsupported", "ambiguous"}
STAGE3_COVERAGE_STATUSES = {"included", "partial", "missing", "blocked"}
STAGE4_COVERAGE_STATUSES = {"included", "partial", "missing", "blocked"}
COVERAGE_MODES = {"explicit", "integrated"}
TRANSFER_STATUSES = {"preserved", "partial", "missing"}
EQUIVALENCE_STATUSES = {"pass", "needs_review", "blocking"}


def _is_word_char(char: str) -> bool:
    return char.isalnum() or char == "_"


def _find_anchor_occurrences(text: str, anchor: str, start: int = 0) -> list[int]:
    """Return all non-substring-word matches, including overlapping matches."""
    positions: list[int] = []
    cursor = start
    while True:
        found = text.find(anchor, cursor)
        if found < 0:
            break
        end = found + len(anchor)
        left_ok = found == 0 or not _is_word_char(anchor[0]) or not _is_word_char(text[found - 1])
        right_ok = end == len(text) or not _is_word_char(anchor[-1]) or not _is_word_char(text[end])
        if left_ok and right_ok:
            positions.append(found)
        cursor = found + 1
    return positions


def _resolve_anchor_ranges(narration: str, segments: list[dict[str, str]]) -> list[tuple[int, int]]:
    """Accept repeated phrases only when one ordered full-coverage mapping exists."""
    solutions: list[list[tuple[int, int]]] = []
    failures: list[tuple[int, str]] = []
    explored = 0
    exploration_limit = 20000

    def search(row_index: int, cursor: int, ranges: list[tuple[int, int]]) -> None:
        nonlocal explored
        if len(solutions) >= 2:
            return
        explored += 1
        if explored > exploration_limit:
            fail("Anchor mapping exceeded the safe ambiguity-search limit; use longer anchors.")

        segment = segments[row_index]
        start_anchor = normalize_text(segment["start"])
        end_anchor = normalize_text(segment["end"])
        start_matches = _find_anchor_occurrences(narration, start_anchor, cursor)
        eligible_starts = [
            pos for pos in start_matches
            if not _has_unassigned_words(narration[cursor:pos])
        ]
        if not eligible_starts:
            failures.append((row_index, "start_gap" if start_matches else "start_missing"))
            return

        for start_at in eligible_starts:
            if start_anchor == end_anchor:
                end_matches = [start_at]
            else:
                end_matches = _find_anchor_occurrences(
                    narration, end_anchor, start_at + len(start_anchor)
                )
            if not end_matches:
                failures.append((row_index, "end_missing"))
                continue

            for end_at in end_matches:
                end_after = end_at + len(end_anchor)
                candidate = ranges + [(start_at, end_after)]
                if row_index == len(segments) - 1:
                    if _has_unassigned_words(narration[end_after:]):
                        failures.append((row_index, "trailing_gap"))
                        continue
                    solutions.append(candidate)
                    if len(solutions) >= 2:
                        return
                else:
                    search(row_index + 1, end_after, candidate)
                    if len(solutions) >= 2:
                        return

    search(0, 0, [])
    if len(solutions) > 1:
        differing_row = next(
            (i for i, pair in enumerate(zip(solutions[0], solutions[1])) if pair[0] != pair[1]),
            0,
        )
        fail(
            f"Ambiguous anchor mapping for {segments[differing_row]['id']}: "
            "multiple ordered occurrences remain plausible. Use longer, more distinctive anchors."
        )
    if not solutions:
        for row_index, reason in failures:
            segment_id = segments[row_index]["id"]
            if reason == "start_gap":
                if row_index == 0:
                    fail("Uncovered spoken words appear before the first coverage segment.")
                fail(
                    f"Uncovered narration between segments before {segment_id}; "
                    "adjacent coverage segments must leave no spoken words unassigned."
                )
            if reason == "start_missing":
                fail(
                    f"Start anchor for {segment_id} is missing or out of order: "
                    f"{segments[row_index]['start']!r}"
                )
            if reason == "end_missing":
                fail(
                    f"End anchor for {segment_id} is missing or overlaps its start: "
                    f"{segments[row_index]['end']!r}"
                )
            if reason == "trailing_gap":
                fail("Uncovered spoken words appear after the final coverage segment.")
        fail("No unique full-coverage mapping exists for the narration anchors.")
    return solutions[0]


def _load_ledger(path: Path, label: str) -> dict:
    if not path.is_file():
        fail(f"Missing internal ledger: {path.as_posix()}")
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        fail(f"Cannot read {label} YAML ledger: {exc}")
    if not isinstance(value, dict):
        fail(f"{label} ledger must contain a YAML mapping at the top level.")
    return value


def _require_fields(record: dict, fields: tuple[str, ...], label: str) -> None:
    missing = [field for field in fields if field not in record]
    if missing:
        fail(f"{label} is missing required field(s): {', '.join(missing)}")


def _require_choice(value: object, choices: set[str], label: str) -> str:
    if not isinstance(value, str) or value not in choices:
        fail(f"{label} has invalid value: {value!r}")
    return value


def _require_id(value: object, label: str) -> str:
    if not isinstance(value, str) or not LEDGER_ID_RE.fullmatch(value):
        fail(f"{label} must be a non-empty stable ID.")
    return value


def _require_text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        fail(f"{label} must be a non-empty string.")
    return value.strip()


def _require_string_list(value: object, label: str, *, allow_empty: bool) -> list[str]:
    if not isinstance(value, list):
        fail(f"{label} must be a YAML list.")
    if not allow_empty and not value:
        fail(f"{label} must contain at least one non-empty anchor.")
    for index, item in enumerate(value, start=1):
        _require_text(item, f"{label}[{index}]")
    return value


def _read_artifact_text(path: Path, label: str) -> str:
    """Read a required canonical run artifact and return normalized text."""
    if not path.is_file():
        fail(f"Missing required run artifact for anchor resolution: {path.as_posix()}")
    try:
        value = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        fail(f"Cannot read {label} artifact: {exc}")
    if not value.strip():
        fail(f"Required {label} artifact is empty.")
    return normalize_text(value)


def _require_anchor_in_artifact(anchor: object, artifact_text: str, label: str) -> None:
    """Require a ledger anchor to resolve literally in its canonical text artifact."""
    normalized_anchor = normalize_text(_require_text(anchor, label))
    if not normalized_anchor or not any(_is_word_char(char) for char in normalized_anchor):
        fail(f"{label} is empty or non-verbal after normalization.")
    matches = _find_anchor_occurrences(artifact_text, normalized_anchor)
    if not matches:
        fail(f"{label} does not resolve to its canonical artifact.")
    if len(matches) != 1:
        fail(
            f"{label} is ambiguous: it resolves {len(matches)} times in its canonical artifact; "
            "use a longer, distinctive anchor."
        )


def _validate_source_fidelity_ledger(
    path: Path, source_text: str, script_text: str
) -> tuple[set[str], list[str]]:
    ledger = _load_ledger(path, "Source Fidelity")
    _require_fields(
        ledger, ("schema_version", "source_scope", "claims", "corrections", "final_status"),
        "Source Fidelity Ledger",
    )
    if type(ledger["schema_version"]) is not int or ledger["schema_version"] != 1:
        fail("Source Fidelity Ledger schema_version must be 1.")
    if ledger["source_scope"] != "selected_ocr_notes":
        fail("Source Fidelity Ledger source_scope must be selected_ocr_notes.")
    final_status = _require_choice(
        ledger["final_status"], {"pass", "blocked"}, "Source Fidelity final_status"
    )
    if final_status != "pass":
        fail("Source Fidelity Ledger is blocked; Stage 5/6 cannot pass.")
    if not isinstance(ledger["claims"], list) or not isinstance(ledger["corrections"], list):
        fail("Source Fidelity Ledger claims and corrections must be YAML lists.")
    if not ledger["claims"]:
        fail("Source Fidelity Ledger claims must contain at least one audited script claim.")

    claim_ids: set[str] = set()
    claim_statuses: list[str] = []
    for index, claim in enumerate(ledger["claims"], start=1):
        label = f"Source Fidelity claim #{index}"
        if not isinstance(claim, dict):
            fail(f"{label} must be a YAML mapping.")
        _require_fields(claim, ("claim_id", "status", "script_anchor", "evidence"), label)
        claim_id = _require_id(claim["claim_id"], f"{label} claim_id")
        if claim_id in claim_ids:
            fail(f"Duplicate Source Fidelity claim_id: {claim_id}")
        claim_ids.add(claim_id)
        status = _require_choice(claim["status"], SOURCE_FIDELITY_STATUSES, f"{label} status")
        claim_statuses.append(status)
        _require_text(claim["script_anchor"], f"{label} script_anchor")
        _require_anchor_in_artifact(
            claim["script_anchor"], script_text, f"{label} script_anchor"
        )
        _require_text(claim["evidence"], f"{label} evidence")
        if status in {"supported", "faithful_paraphrase"}:
            _require_fields(claim, ("source_stage", "source_anchor"), label)
            if claim["source_stage"] != "stage1_ocr":
                fail(
                    f"{label} must cite direct Stage 1 OCR evidence "
                    "with source_stage: stage1_ocr."
                )
            _require_text(claim["source_anchor"], f"{label} source_anchor")
            _require_anchor_in_artifact(
                claim["source_anchor"], source_text, f"{label} source_anchor"
            )
        elif claim.get("source_anchor") is not None:
            _require_text(claim["source_anchor"], f"{label} source_anchor")
            _require_anchor_in_artifact(
                claim["source_anchor"], source_text, f"{label} source_anchor"
            )

    correction_ids: set[str] = set()
    for index, correction in enumerate(ledger["corrections"], start=1):
        label = f"Source Fidelity correction #{index}"
        if not isinstance(correction, dict):
            fail(f"{label} must be a YAML mapping.")
        _require_fields(
            correction, ("correction_id", "original_claim", "action", "reason"), label
        )
        correction_id = _require_id(correction["correction_id"], f"{label} correction_id")
        if correction_id in correction_ids:
            fail(f"Duplicate Source Fidelity correction_id: {correction_id}")
        correction_ids.add(correction_id)
        _require_text(correction["original_claim"], f"{label} original_claim")
        _require_text(correction["reason"], f"{label} reason")
        _require_choice(
            correction["action"], {"removed", "narrowed", "qualified"}, f"{label} action"
        )
    if any(status not in {"supported", "faithful_paraphrase"} for status in claim_statuses):
        fail("Source Fidelity Ledger cannot pass while a remaining claim is unsupported or ambiguous.")
    return claim_ids, [f"PASS: Source Fidelity Ledger ({len(claim_ids)} claims)."]


def _validate_coverage_ledger(
    path: Path, source_text: str, script_text: str
) -> tuple[dict[str, dict], list[str]]:
    ledger = _load_ledger(path, "Stage 4 Coverage")
    _require_fields(
        ledger, ("schema_version", "source_ledger_schema_version", "must_keep"),
        "Stage 4 Coverage Ledger",
    )
    schema_version = ledger["schema_version"]
    source_version = ledger["source_ledger_schema_version"]
    if type(schema_version) is not int or schema_version not in {1, 2}:
        fail("Stage 4 Coverage Ledger schema_version must be 1 or 2.")
    if type(source_version) is not int or source_version not in {1, 2}:
        fail("Stage 4 Coverage Ledger source_ledger_schema_version must be 1 or 2.")
    if schema_version == 2:
        _require_fields(ledger, ("final_status",), "Stage 4 Coverage Ledger")
    if "final_status" in ledger:
        final_status = _require_choice(
            ledger["final_status"], {"pass", "blocked"}, "Stage 4 Coverage final_status"
        )
        if final_status != "pass":
            fail("Stage 4 Coverage Ledger is blocked; Stage 5/6 cannot pass.")
    if not isinstance(ledger["must_keep"], list) or not ledger["must_keep"]:
        fail("Stage 4 Coverage Ledger must_keep must be a non-empty YAML list.")

    expected: dict[str, dict] = {}
    all_ids: set[str] = set()
    all_included = True
    for index, parent in enumerate(ledger["must_keep"], start=1):
        label = f"Stage 4 Must Keep #{index}"
        if not isinstance(parent, dict):
            fail(f"{label} must be a YAML mapping.")
        _require_fields(
            parent,
            ("must_keep_id", "stage3_coverage", "stage4_coverage", "coverage_mode",
             "source_anchor", "script_anchors", "coverage_evidence"),
            label,
        )
        parent_id = _require_id(parent["must_keep_id"], f"{label} must_keep_id")
        if parent_id in all_ids:
            fail(f"Duplicate Stage 4 ledger ID: {parent_id}")
        all_ids.add(parent_id)
        stage3 = _require_choice(parent["stage3_coverage"], STAGE3_COVERAGE_STATUSES, f"{label} stage3_coverage")
        stage4 = _require_choice(parent["stage4_coverage"], STAGE4_COVERAGE_STATUSES, f"{label} stage4_coverage")
        _require_choice(parent["coverage_mode"], COVERAGE_MODES, f"{label} coverage_mode")
        _require_text(parent["source_anchor"], f"{label} source_anchor")
        _require_anchor_in_artifact(
            parent["source_anchor"], source_text, f"{label} source_anchor"
        )
        anchors = _require_string_list(
            parent["script_anchors"], f"{label} script_anchors", allow_empty=stage4 != "included"
        )
        for anchor_index, anchor in enumerate(anchors, start=1):
            _require_anchor_in_artifact(
                anchor, script_text, f"{label} script_anchors[{anchor_index}]"
            )
        _require_text(parent["coverage_evidence"], f"{label} coverage_evidence")
        expected[parent_id] = {
            "item_type": "must_keep",
            "parent_must_keep_id": None,
            "script_anchors": anchors,
        }
        if stage4 == "included" and stage3 != "included":
            fail(f"{label} cannot be included in Stage 4 when Stage 3 is not included.")
        if stage4 != "included":
            all_included = False

        units = parent.get("preservation_units", [])
        if not isinstance(units, list):
            fail(f"{label} preservation_units must be a YAML list.")
        unit_statuses: list[str] = []
        for unit_index, unit in enumerate(units, start=1):
            unit_label = f"{label} preservation unit #{unit_index}"
            if not isinstance(unit, dict):
                fail(f"{unit_label} must be a YAML mapping.")
            _require_fields(
                unit,
                ("preservation_unit_id", "stage3_coverage", "stage4_coverage", "coverage_mode",
                 "source_anchor", "script_anchors", "coverage_evidence"),
                unit_label,
            )
            unit_id = _require_id(unit["preservation_unit_id"], f"{unit_label} preservation_unit_id")
            if unit_id in all_ids:
                fail(f"Duplicate Stage 4 ledger ID: {unit_id}")
            all_ids.add(unit_id)
            unit_stage3 = _require_choice(unit["stage3_coverage"], STAGE3_COVERAGE_STATUSES, f"{unit_label} stage3_coverage")
            unit_stage4 = _require_choice(unit["stage4_coverage"], STAGE4_COVERAGE_STATUSES, f"{unit_label} stage4_coverage")
            _require_choice(unit["coverage_mode"], COVERAGE_MODES, f"{unit_label} coverage_mode")
            _require_text(unit["source_anchor"], f"{unit_label} source_anchor")
            _require_anchor_in_artifact(
                unit["source_anchor"], source_text, f"{unit_label} source_anchor"
            )
            unit_anchors = _require_string_list(
                unit["script_anchors"], f"{unit_label} script_anchors",
                allow_empty=unit_stage4 != "included",
            )
            for anchor_index, anchor in enumerate(unit_anchors, start=1):
                _require_anchor_in_artifact(
                    anchor, script_text, f"{unit_label} script_anchors[{anchor_index}]"
                )
            _require_text(unit["coverage_evidence"], f"{unit_label} coverage_evidence")
            expected[unit_id] = {
                "item_type": "preservation_unit",
                "parent_must_keep_id": parent_id,
                "script_anchors": unit_anchors,
            }
            unit_statuses.append(unit_stage4)
            if unit_stage4 == "included" and unit_stage3 != "included":
                fail(f"{unit_label} cannot be included in Stage 4 when Stage 3 is not included.")
            if unit_stage4 != "included":
                all_included = False
        if stage4 == "included" and any(status != "included" for status in unit_statuses):
            fail(
                f"{label} cannot be included while one or more preservation units "
                "are partial, missing, or blocked."
            )

    if not all_included:
        fail("Stage 4 Coverage Ledger cannot pass while a Must Keep or preservation unit is not included.")
    return expected, [
        f"PASS: Stage 4 Coverage Ledger ({len(ledger['must_keep'])} Must Keep items, "
        f"{len(expected) - len(ledger['must_keep'])} preservation units)."
    ]


def _validate_equivalence_ledger(
    path: Path,
    expected: dict[str, dict],
    script_text: str,
    narration_text: str,
) -> list[str]:
    ledger = _load_ledger(path, "Stage 4/5 Equivalence")
    _require_fields(ledger, ("schema_version", "audit_status", "items"), "Equivalence Ledger")
    if type(ledger["schema_version"]) is not int or ledger["schema_version"] != 1:
        fail("Stage 4/5 Equivalence Ledger schema_version must be 1.")
    top_status = _require_choice(ledger["audit_status"], EQUIVALENCE_STATUSES, "Equivalence Ledger audit_status")
    if not isinstance(ledger["items"], list) or not ledger["items"]:
        fail("Stage 4/5 Equivalence Ledger items must be a non-empty YAML list.")

    seen_ids: set[str] = set()
    item_statuses: list[str] = []
    for index, item in enumerate(ledger["items"], start=1):
        label = f"Stage 4/5 Equivalence item #{index}"
        if not isinstance(item, dict):
            fail(f"{label} must be a YAML mapping.")
        _require_fields(
            item,
            ("item_id", "item_type", "parent_must_keep_id", "stage4_anchors",
             "stage5_anchors", "transfer_status", "audit_status", "evidence"),
            label,
        )
        item_id = _require_id(item["item_id"], f"{label} item_id")
        if item_id in seen_ids:
            fail(f"Duplicate Stage 4/5 Equivalence item_id: {item_id}")
        seen_ids.add(item_id)
        if item_id not in expected:
            fail(f"{label} references unknown Stage 4 coverage item: {item_id}")
        expected_item = expected[item_id]
        if item["item_type"] != expected_item["item_type"]:
            fail(f"{label} item_type does not match the Stage 4 coverage ledger.")
        if item["parent_must_keep_id"] != expected_item["parent_must_keep_id"]:
            fail(f"{label} has an unresolved or incorrect parent_must_keep_id.")
        stage4_anchors = _require_string_list(
            item["stage4_anchors"], f"{label} stage4_anchors", allow_empty=False
        )
        if not set(stage4_anchors).issubset(set(expected_item["script_anchors"])):
            fail(f"{label} stage4_anchors do not resolve to the Stage 4 coverage ledger.")
        for anchor_index, anchor in enumerate(stage4_anchors, start=1):
            _require_anchor_in_artifact(
                anchor, script_text, f"{label} stage4_anchors[{anchor_index}]"
            )
        transfer = _require_choice(item["transfer_status"], TRANSFER_STATUSES, f"{label} transfer_status")
        stage5_anchors = _require_string_list(
            item["stage5_anchors"], f"{label} stage5_anchors", allow_empty=transfer == "missing"
        )
        for anchor_index, anchor in enumerate(stage5_anchors, start=1):
            _require_anchor_in_artifact(
                anchor, narration_text, f"{label} stage5_anchors[{anchor_index}]"
            )
        audit = _require_choice(item["audit_status"], EQUIVALENCE_STATUSES, f"{label} audit_status")
        _require_text(item["evidence"], f"{label} evidence")
        if transfer == "preserved" and not stage5_anchors:
            fail(f"{label} preserved transfer requires at least one Stage 5 anchor.")
        if transfer == "missing" and stage5_anchors:
            fail(f"{label} missing transfer must not claim Stage 5 anchors.")
        if audit == "pass" and transfer != "preserved":
            fail(f"{label} cannot pass unless transfer_status is preserved.")
        item_statuses.append(audit)

    missing = set(expected) - seen_ids
    if missing:
        fail(
            "Stage 4/5 Equivalence Ledger is missing Stage 4 coverage item(s): "
            + ", ".join(sorted(missing))
        )
    derived_status = (
        "blocking" if "blocking" in item_statuses
        else "needs_review" if "needs_review" in item_statuses
        else "pass"
    )
    if top_status != derived_status:
        fail(
            f"Equivalence Ledger top-level audit_status must be {derived_status!r} "
            "to match its item statuses."
        )
    if top_status != "pass":
        fail(f"Stage 4/5 Equivalence Ledger is {top_status}; Stage 6/7 cannot pass.")
    return [f"PASS: Stage 4/5 Equivalence Ledger ({len(seen_ids)} semantic items)."]


def _validate_visual_alignment_ledger(
    path: Path, expected_segments: list[dict[str, str]] | None = None
) -> list[str]:
    """Validate the Stage 6 visual-to-spoken alignment audit."""
    ledger = _load_ledger(path, "Visual Alignment")
    _require_fields(ledger, ("schema_version", "audit_status", "items"), "Visual Alignment Ledger")
    if type(ledger["schema_version"]) is not int or ledger["schema_version"] != 1:
        fail("Visual Alignment Ledger schema_version must be 1.")
    top_status = _require_choice(
        ledger["audit_status"], {"pass", "needs_review"}, "Visual Alignment audit_status"
    )
    if not isinstance(ledger["items"], list) or not ledger["items"]:
        fail("Visual Alignment Ledger items must be a non-empty YAML list.")

    seen: dict[str, dict] = {}
    statuses: list[str] = []
    for index, item in enumerate(ledger["items"], start=1):
        label = f"Visual Alignment item #{index}"
        if not isinstance(item, dict):
            fail(f"{label} must be a YAML mapping.")
        _require_fields(
            item, ("segment_id", "spoken_summary", "editing_note", "visual_decision", "alignment_reason", "audit_status"), label
        )
        segment_id = _require_id(item["segment_id"], f"{label} segment_id")
        if segment_id in seen:
            fail(f"Duplicate Visual Alignment segment_id: {segment_id}")
        for field in ("spoken_summary", "editing_note", "visual_decision", "alignment_reason"):
            _require_text(item[field], f"{label} {field}")
        status = _require_choice(item["audit_status"], {"pass", "needs_review"}, f"{label} audit_status")
        statuses.append(status)
        seen[segment_id] = item

    if expected_segments is not None:
        expected_by_id = {segment["id"]: segment for segment in expected_segments}
        missing, extra = set(expected_by_id) - set(seen), set(seen) - set(expected_by_id)
        if missing or extra:
            fail(
                "Visual Alignment Ledger segment IDs must exactly match the editing table; "
                f"missing={sorted(missing)}, extra={sorted(extra)}."
            )
        for segment_id, segment in expected_by_id.items():
            if normalize_text(seen[segment_id]["spoken_summary"]) != normalize_text(segment["summary"]):
                fail(
                    f"Visual Alignment item {segment_id} spoken_summary does not match "
                    "the corresponding editing-table row."
                )
            if normalize_text(seen[segment_id]["editing_note"]) != normalize_text(segment["note"]):
                fail(
                    f"Visual Alignment item {segment_id} editing_note does not match "
                    "the corresponding editing-table row."
                )

    derived = "needs_review" if "needs_review" in statuses else "pass"
    if top_status != derived:
        fail(f"Visual Alignment Ledger audit_status must be {derived!r} to match its item statuses.")
    if top_status != "pass":
        fail("Visual Alignment Ledger needs_review; Stage 6/7 cannot pass.")
    return [f"PASS: Visual Alignment Ledger ({len(seen)} segments)."]


def validate_internal_ledgers(
    run_dir: Path, expected_segments: list[dict[str, str]] | None = None
) -> list[str]:
    """Validate Stage 4 source-fidelity/coverage and Stage 6 equivalence/visual ledgers."""
    stage4_dir = run_dir / "artifacts" / "stage-04"
    audit_dir = run_dir / "artifacts" / "stage-06-audit"
    source_text = _read_artifact_text(
        run_dir / "artifacts" / "stage-01" / "cleaned-notes.md", "Stage 1 cleaned source"
    )
    script_text = _read_artifact_text(stage4_dir / "youtube-script.md", "Stage 4 script")
    narration_text = _read_artifact_text(
        run_dir / "artifacts" / "stage-05" / "final-narration.md", "Stage 5 narration"
    )
    claim_ids, source_messages = _validate_source_fidelity_ledger(
        stage4_dir / "source-fidelity-ledger.yaml", source_text, script_text
    )
    expected, coverage_messages = _validate_coverage_ledger(
        stage4_dir / "coverage-ledger.yaml", source_text, script_text
    )
    source_ledger = _load_ledger(stage4_dir / "source-fidelity-ledger.yaml", "Source Fidelity")
    for claim in source_ledger["claims"]:
        claim_id = claim["claim_id"]
        if claim_id in expected:
            fail(f"Source Fidelity claim_id {claim_id} collides with a Stage 4 coverage item ID.")
        expected[claim_id] = {
            "item_type": "factual_claim",
            "parent_must_keep_id": None,
            "script_anchors": [claim["script_anchor"]],
        }
    equivalence_messages = _validate_equivalence_ledger(
        audit_dir / "equivalence-ledger.yaml", expected, script_text, narration_text
    )
    visual_messages = _validate_visual_alignment_ledger(
        audit_dir / "visual-alignment-ledger.yaml", expected_segments
    )
    return source_messages + coverage_messages + equivalence_messages + visual_messages


def validate(output_dir: Path, run_dir: Path | None = None) -> list[str]:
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
        if (
            not normalized_start or not normalized_end
            or not any(_is_word_char(char) for char in normalized_start)
            or not any(_is_word_char(char) for char in normalized_end)
        ):
            fail(f"Segment {segment_id} has an empty or non-verbal anchor after normalization.")

    _resolve_anchor_ranges(narration, segments)

    messages.append(
        f"PASS: {len(segments)} coverage rows have a unique contextual, normalized, ordered anchor mapping."
    )
    messages.append(
        "PASS: no unassigned spoken words appear before, between, or after coverage segments."
    )
    messages.append(
        "LIMIT: structural checks do not prove that each visual note semantically matches its own narration range, "
        "nor do they prove source fidelity or Stage 4/5 semantic equivalence."
    )
    if run_dir is not None:
        messages.extend(validate_internal_ledgers(run_dir, expected_segments=segments))
    else:
        messages.append(
            "SKIP: internal Stage 4/6 ledgers (including visual alignment) and their artifact anchors were not validated; "
            "supply --run-dir for complete run validation."
        )
    return messages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", nargs="?", type=Path, default=Path("."))
    parser.add_argument(
        "--run-dir",
        type=Path,
        default=None,
        help="Also validate internal Stage 4/6 ledgers, including visual alignment, under this run directory.",
    )
    args = parser.parse_args()
    try:
        for message in validate(args.output_dir, run_dir=args.run_dir):
            print(message)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
