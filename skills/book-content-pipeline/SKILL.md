---
name: book-content-pipeline
description: Run the Book Content Pipeline end-to-end on Persian book OCR or source text. Produces two separate final deliverables: ready-to-record narration and a practical video production package. Optionally creates YouTube SEO and thumbnail publishing assets when explicitly requested.
---

# Book Content Pipeline — Orchestrator

## Purpose and output contract

Run the stages in sequence without asking the user to approve intermediate stages.

The default run produces exactly two separate primary deliverables:

1. **Final Narration** — the complete Persian spoken text, ready for human recording or the specified TTS workflow.
2. **Production Package** — a complete, practical Persian production document for recording, visuals, editing, sound/mix and delivery.

Do not produce stage reports, progress reports, separate QA reports, intermediate summaries or commentary. Quality checks are internal. Do not show intermediate stage outputs unless the user explicitly asks to inspect them.

Stage 7 is optional and is not part of the default run. Execute it only when the user explicitly requests SEO, thumbnail or a YouTube publishing package.

## Source of truth

The seven stage prompts in `prompts/` are authoritative for their stage-specific rules. Read the relevant prompt file before executing that stage. Do not copy their full contents into this Skill or maintain duplicate versions of their rules.

Read these documents when useful for global context:
- `README.md`
- `docs/PHILOSOPHY_AND_ARCHITECTURE.md`
- `docs/CONFLICTS_AND_DECISIONS.md`

This Skill governs orchestration, data flow and final delivery. The stage prompt governs that stage's content, source fidelity, language and quality rules.

## Required execution sequence

Run these stages in order:

1. `prompts/01_ocr_cleanup.md`
2. `prompts/02_faithful_summarization.md`
3. `prompts/03_coherence_repair.md`
4. `prompts/04_youtube_script.md`
5. `prompts/05_narration_preparation.md`
6. `prompts/06_video_production_package.md`

For each stage, read the complete current prompt, execute it on the current stage input and relevant user brief, internally check its quality requirements, correct fixable issues, and pass only its actual content output downstream. Do not append reports, explanations or orchestration notes. Do not ask for intermediate approval.

Do not skip, reorder or silently substitute a stage or prompt version.

## Data flow

- **Stage 1 → Stage 2:** Pass the complete cleaned Persian text.
- **Stage 2 → Stage 3:** Pass the faithful compressed Persian content. Do not add a deletion report.
- **Stage 3 → Stage 4:** Pass the coherent Persian summary. Do not add a repair report.
- **Stage 4 → Stage 5:** Pass the complete YouTube script.
- **Preserve Stage 4:** Keep the complete Stage 4 script as a separate artifact in working context. Do not discard or overwrite it after Stage 5.
- **Stage 5 → Stage 6:** Pass the complete final narration and preserve it independently as the exact spoken-text reference.

### Stage 6 must receive BOTH Stage 4 and Stage 5

Supply Stage 6 with both independent artifacts:

1. **Stage 4 complete script:** narrative architecture, content progression, section logic and intended emphasis.
2. **Stage 5 final narration:** exact spoken wording, execution-ready and locked.

Do not pass only the narration when the original Stage 4 script is available. Do not merge the artifacts or treat them as interchangeable. Stage 6 uses the script to understand the narrative design and the narration to anchor every visual and production decision to the exact spoken content.

Also pass relevant user-provided production preferences and constraints. Do not invent missing technical details.

## Final delivery

After Stage 6, deliver only these two clearly separated, standalone artifacts:

### 1. Final Narration
The complete, unchanged Stage 5 narration. Do not append production notes, reports or explanations.

### 2. Production Package
The complete Stage 6 production package, separate from the narration.

Do not expose Stages 1–4 as additional deliverables by default. Do not add a third summary or report. If the user explicitly asks to inspect intermediate work, provide only the requested stage output.

## Optional Stage 7 — SEO and publishing

Run `prompts/07_youtube_seo.md` only if the user explicitly asks for SEO, thumbnail concepts or a publishing package.

Inputs:
- Final Narration from Stage 5.
- Production Package from Stage 6.
- Book, channel and publishing details actually supplied by the user.

Return the SEO/publishing package as an optional supplementary deliverable. Never replace, merge with or modify either primary output. Do not invent timestamps, links, analytics, book metadata or channel facts.

## User brief and missing information

Accept source text or OCR plus any available book title/author, channel brief, audience context, target duration, narration/TTS preferences, visual style, production format, assets, tools, budget and constraints.

Carry relevant details through all stages that need them. Do not repeatedly ask for information already provided. Do not infer demographic details, technical specifications, equipment or preferences without evidence.

Ask for clarification only when an essential missing input prevents meaningful execution. Do not pause merely because optional preferences are absent; use the stage prompts' conservative defaults and label necessary assumptions inside the Production Package.

## Integrity and failure handling

- Never invent source content, facts, quotes, examples, experiences, timestamps, links or technical specifications.
- Preserve genuine uncertainty instead of silently guessing.
- If a stage cannot produce a reliable result, do not fabricate downstream output. Ask only for the missing essential input or explain the specific blocker.
- Fix correctable issues internally and continue.
- Stage 6 must never change the final narration.
- Keep the two primary outputs independent, complete and internally consistent.
