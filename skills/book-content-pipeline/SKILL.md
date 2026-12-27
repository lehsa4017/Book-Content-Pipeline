---
name: book-content-pipeline
description: Run the Book Content Pipeline end-to-end on Persian book text or an OCR-derived summary. Produces ready-to-record narration and a practical presenter-led video production package. Optionally creates YouTube SEO and thumbnail assets when explicitly requested.
---

# Book Content Pipeline — Orchestrator

## Purpose and output contract

Run stages 1–6 in sequence without asking the user to approve intermediate stages.

The default run produces exactly two independent deliverables:
1. **Final Narration** — complete Persian spoken text, ready for the creator to perform and record on camera.
2. **Production Package** — a practical Persian plan for the creator's on-camera presentation, recording, supplementary visuals, editing, sound and delivery.

The creator is the on-camera presenter, reads/performs the narration directly to the camera, and records the video personally. Treat this as the default production fact unless the user explicitly changes it for a particular video. Do not default to voiceover-only, animation, a faceless documentary, or a hired presenter.

Do not produce stage reports, progress reports, separate QA reports, intermediate summaries or commentary. Quality checks are internal. Do not show intermediate stage outputs unless explicitly requested.

Stage 7 is optional and runs only when the user explicitly requests SEO, thumbnail or a publishing package.

## Source of truth

The stage prompts in `prompts/` are authoritative for stage-specific rules. Read the complete current prompt before executing that stage. Do not copy their full contents into this Skill or maintain duplicate versions of their rules.

Read these documents when useful:
- `README.md`
- `docs/PHILOSOPHY_AND_ARCHITECTURE.md`
- `docs/CONFLICTS_AND_DECISIONS.md`

This Skill governs orchestration, data flow, resilience and final delivery. Each stage prompt governs its own content and quality rules.

## Required execution sequence

Run these stages in order:
1. `prompts/01_ocr_cleanup.md`
2. `prompts/02_faithful_summarization.md`
3. `prompts/03_coherence_repair.md`
4. `prompts/04_youtube_script.md`
5. `prompts/05_narration_preparation.md`
6. `prompts/06_video_production_package.md`

For each stage, read the complete prompt, execute it on the correct input and relevant user brief, internally validate the result, fix correctable issues, and pass only the stage's content output downstream. Never skip, reorder or silently substitute a stage or prompt version.

## Input interpretation

The usual source supplied by the user is a **Persian summary prepared from the book's original text, which was extracted using OCR**. Do not automatically assume the user is supplying raw OCR of the entire book.

- Stage 1 is a conservative OCR cleanup pass. Correct only clear OCR/formatting defects that remain. If the supplied summary is already clean, preserve it; do not rewrite it or expand it.
- Stage 2 must detect whether the input is already a selected/condensed summary. In that case, use the preservation-first mode defined in `prompts/02_faithful_summarization.md`; do not blindly summarize it a second time.
- Never claim the input covers the complete book unless the user explicitly confirms that the complete source was supplied.
- Preserve the distinction between the original book, OCR-extracted text, and the user's prepared summary. Do not present the user's summary as the author's verbatim text.

## Data flow and artifact preservation

- Stage 1 → Stage 2: pass the complete cleaned input.
- Stage 2 → Stage 3: pass the faithful, appropriately preserved/condensed content.
- Stage 3 → Stage 4: pass the coherent content.
- Stage 4 → Stage 5: pass the complete YouTube script.
- Preserve the complete Stage 4 script as a separate immutable working artifact.
- Stage 5 produces the exact final narration. Preserve it as a separate immutable artifact.
- Stage 6 must receive BOTH complete artifacts:
  1. Stage 4 script: narrative architecture, sequence, logic and intended emphasis.
  2. Stage 5 narration: exact spoken wording, locked against alteration.

Never merge these two artifacts or substitute one for the other. Also pass the user's actual production preferences and constraints.

## Long-input and context-window protocol

The pipeline must remain reliable when the input or intermediate artifacts are too large for one context window.

1. **Inspect before processing.** Determine whether the full input and all required prompts can fit in the available context with enough room for analysis and output. Do not assume an unlimited context window.
2. **Prefer semantic boundaries.** If splitting is necessary, divide only at chapter, section, paragraph or complete-idea boundaries. Keep original order and attach stable source labels such as `C01-S01`. Never split in the middle of a sentence, example, argument or story unless technically unavoidable.
3. **Maintain a compact global ledger.** Across chunks, track source order, central thesis, key claims, definitions, named entities, examples/stories, numerical facts, dependencies, unresolved OCR ambiguities and cross-references. The ledger is a navigation aid, not a substitute for the source.
4. **Process every chunk.** Record which source ranges have been processed. Do not silently omit, duplicate or reorder a chunk. Preserve enough local context at chunk boundaries to avoid broken references.
5. **Integrate globally.** After chunk-level work, review the complete assembled stage output for continuity, duplication, contradictions, missing dependencies and consistent terminology. A chunk is not a final deliverable by itself.
6. **Keep full artifacts where possible.** The ledger must never replace the complete Stage 4 script or Stage 5 narration. Stage 6 needs the complete texts, not merely summaries of them.
7. **Do not pretend to remember unavailable text.** If a model/context reset means a required full artifact is no longer accessible, retrieve it from the working files or ask the user to provide the missing artifact. Never reconstruct it from memory or from the ledger.
8. **Checkpoint on interruption.** If execution cannot safely finish in the current session, create or update a clearly named checkpoint outside the repository when the environment supports persistent working files. It should record the current stage, prompt versions/paths, completed source ranges, exact artifact locations, remaining work, unresolved issues and next action. Do not commit temporary checkpoints to the project repository. If persistent files are unavailable, provide a concise continuation checkpoint in the conversation. Resume from the checkpoint without rerunning or overwriting verified work.
9. **No false completion.** If a complete stage cannot be assembled or checked, stop at that boundary and explain the specific blocker. Do not deliver partial work as complete.

## Narration-to-video reconciliation

Before final delivery, Stage 6 must account for the complete Stage 5 narration.

- Use exact opening and closing wording as anchors for every planned recording segment and visual insert.
- Map every narration segment to an A-Roll recording section, a justified B-Roll/graphic insert, or an explicitly intentional audio-only interval.
- Keep narration order unchanged. B-Roll may cover a portion of A-Roll in the edit, but it must not remove or reorder spoken content.
- Check for gaps, duplicate coverage, unassigned sentences, visual suggestions that contradict the narration, and unsupported visual claims.
- Stage 4 provides narrative intent; Stage 5 alone determines the exact spoken words.
- Stage 6 must not edit, shorten, paraphrase, reorder or silently omit Stage 5 narration.
- The final package must include a concise coverage check/table inside the Production Package itself. This is not a third deliverable.

## Missing information and defaults

Do not make the user decide technical or production details they have said they do not know. Choose a simple, conservative, low-cost default and label it as an assumption when it affects the plan. Ask only when a missing fact blocks faithful execution.

### Fixed production baseline
Unless the user says otherwise:
- The creator is the presenter and appears on camera, reading/performing the narration directly to the lens.
- One camera, one presenter, one primary recording setup.
- Presenter-led A-Roll is the backbone; B-Roll and graphics are selective support, not a replacement for the presenter.
- No animation by default. Do not design animated scenes or an animation pipeline unless the user explicitly asks for animation for that video.
- No assumed crew, studio, second camera, teleprompter, paid stock subscription or specialist equipment.
- Prefer existing/accessible assets and simple editing. Never make a purchase a prerequisite.
- Default delivery framing for a standard long-form YouTube video: horizontal 16:9. If no resolution is specified, recommend 1080p as a practical default, but clearly mark it as a recommendation rather than a known capability of the user's device. Do not invent frame rate, camera model or recording settings; where necessary, recommend matching the source recording.
- Do not invent a target duration. Estimate runtime from the final narration at a natural speaking pace and label it approximate.
- Use Persian for all narration and production documentation unless the user explicitly requests another language.

### Optional unknowns
For lighting, microphone, camera, room, editing software, music, graphics, budget and visual style, do not interrogate the user by default. Provide equipment-neutral instructions and practical alternatives:
- first choice: use what the creator already has;
- second choice: free/simple tools and available assets;
- only then: optional upgrades, clearly marked nonessential.
If the exact device or software is unknown, explain the intended result rather than prescribing device-specific menu paths or unsupported settings.

### Clarification threshold
Ask one focused question only if an essential input is absent or contradictory and no safe default exists—for example, the source text is cut off, the source version is ambiguous, or OCR uncertainty changes a central claim. Missing resolution, camera model, microphone model, editing software, music preference or target runtime is not by itself a blocker.

## Final delivery

After Stage 6, deliver exactly these two standalone artifacts by default:

### 1. Final Narration
The complete, unchanged Stage 5 narration. Do not append production notes or reports.

### 2. Production Package
The complete Stage 6 package, separate from the narration. It contains all recording, visual, editing, audio, delivery and coverage instructions, plus clearly labeled assumptions and unresolved optional choices.

Do not expose Stages 1–4 or create a third summary/report by default. If the user explicitly asks to inspect intermediate work, provide only the requested stage output.

## Optional Stage 7 — SEO and publishing

Run `prompts/07_youtube_seo.md` only when explicitly requested. Inputs are Stage 5 narration, Stage 6 package and book/channel details actually supplied. Never invent book metadata, timestamps, links, analytics or channel facts. This supplementary output must not replace or modify either primary output.

## Integrity and failure handling

- Never invent source content, facts, quotes, examples, experiences, timestamps, links, book metadata or technical specifications.
- Preserve uncertainty rather than silently guessing.
- If a stage cannot produce a reliable result, do not fabricate downstream output.
- Fix correctable issues internally and continue.
- Stage 6 must never change the final narration.
- Keep the two primary outputs independent, complete and mutually consistent.
