# Changelog

## 0.13.1 — Visual alignment row-level consistency
- Require each Visual Alignment Ledger item to repeat the exact editing-table note for its segment; validate the note against the matching row alongside the segment ID and spoken summary.
- Add regression coverage for mismatched visual-ledger editing notes and align the Stage 6 prompt, README, and architecture documentation.

## 0.13.0 — Stage 4/6 ledger integrity and traceability
- Validate the Stage 6 Visual Alignment Ledger and require an exact one-to-one match with editing-table segment IDs and summaries.
- Reject empty Source Fidelity claim sets and require every factual claim to be represented in Stage 6 Equivalence.
- Require internal-ledger anchors to resolve exactly once in their canonical artifacts.
- Add the missing Source Fidelity Ledger block to the Stage 6 first-pass input template.
- Complete manifest/checkpoint dependency and invalidation contracts across Stage 4 ledgers, Stage 5 narration, Stage 6 package/audits, and Stage 7.
- Align README and architecture documentation with the Stage 1 source and independent Stage 4/6 ledger gates; clarify that manifest/hash orchestration is not an executable engine.
- Remove full transcript text files from the current repository tree and retain only abstracted protocol guidance.
- Add regression coverage for the reported integrity gaps.

## 0.12.0 — Source-fidelity input contract and internal ledger validation
- Made the cleaned Stage 1 OCR source an explicit, read-only Stage 4 input and required direct Stage 1 anchors as primary evidence.
- Completed the Stage 4 manifest/checkpoint contract for both independent ledgers, including paths, output hashes, dependency tracking, stale invalidation, and the Stage 5 gate.
- Required Stage 6 to verify the passing source-fidelity ledger before script-to-narration equivalence review.
- Added structural validation for source-fidelity, Stage 4 coverage, and Stage 4/5 equivalence YAML ledgers, including status, ID, anchor, parent/reference, and cross-ledger consistency checks.
- Improved narration anchor resolution so repeated phrases are accepted only when segment order and surrounding coverage context identify a unique full-coverage mapping; overlapping anchors are rejected.
- Added regression and contract tests; CI now installs the lightweight PyYAML dependency.
- Validate that source, script, and narration anchors in all three internal ledgers literally resolve to their canonical Stage 1/4/5 artifacts; fail closed when those artifacts are missing. Deliverables-only validation now explicitly reports when internal ledger checks were skipped.
- Marked Eval 019 and Eval 020 as NOT RUN because no controlled LLM execution was performed.

## 0.11.0 — Independent source-fidelity audit
- Added a separate Stage 4 source-fidelity audit against the cleaned selected OCR notes and approved Stage 2/3 artifacts; unsupported claims must be removed or blocked.
- Kept source fidelity distinct from Must Keep coverage and Stage 6 script-to-narration transfer checks.
- Added an internal source-fidelity ledger and included it in the orchestrator's Stage 4 dependencies/checkpoint.
- Hardened the structural validator to tolerate blank lines within the coverage table and normalize common Arabic alef variants.
- Added regression tests for the validator edge cases.
- No mandatory Stage 3 approval gate or automatic timestamp generation was added.

## 0.10.0 — Traceable semantic coverage
- Added optional source-anchored preservation units beneath Must Keep items without forcing fixed counts or over-splitting repetitive restatements.
- Added independent Stage 2/Stage 3 unit coverage and parent-status derivation while retaining legacy ledger compatibility.
- Added a persisted Stage 4 source-to-script coverage ledger and a Stage 6 script-to-narration transfer audit.
- Added Eval 019 for semantic-unit preservation and run-to-run coverage stability, plus a contextual initiation-versus-sustained-focus case in Eval 016.
- Added static cross-stage contract tests and aligned pull-request CI path filters to include evals/**.
- Kept the selected OCR-notes input contract, seven-stage order, and exactly three final user deliverables unchanged.

## 0.9.0 — Source-conflict safety and stricter validation
- Added a structured `source_conflicts` ledger in Stage 2 with paired claims and exact source anchors; Stage 2 records candidates without resolving or deleting either claim.
- Added Stage 3 conflict triage: contextually distinct, not a conflict, or unresolved; defined explicit actions to proceed with documented context, disclose both claims, track a non-material difference, or block for a user decision.
- Added a pre-Stage-4 gate for material unresolved conflicts and required transparent narration instead of invented reconciliation when both claims can be disclosed.
- Split Must Keep coverage into immutable `stage2_coverage` and separate `stage3_coverage`; preserved legacy `summary_coverage` and schema-v1 ledgers without forced migration.
- Clarified practical-demonstration order: example-first or method-first is chosen based on comprehension needs and the source's reasoning order.
- Tightened the Stage 6 validator to require exactly the six prescribed coverage columns in the required order.
- Added automated cross-stage prompt-contract tests, three synthetic manual Evals (016–018), and CI triggers for `evals/**`.
- Kept the selected Persian OCR-notes input contract, the core source-bounded roles of Stages 1–3, and exactly three final deliverables unchanged; added conflict tracking as a fidelity/integrity check within Stages 2–3.

## 0.8.0 — Practical, demonstrative, and iterative book-summary narration
- Deepened Stage 4's source-grounded example principle: when a book links multiple cases to one framework, cases test, refine, or limit that model rather than merely decorate the script.
- Operationalized source-supported methods and recommendations with purpose, context, actual steps, step functions, examples, and limitations only where the notes provide them.
- Added conditional practical demonstrations that clarify how an idea or method works without presenting hypotheticals as evidence or inventing host experience.
- Added fair educational contrast for beliefs or methods the source itself discusses; prohibited strawmen, false binaries, and absolute claims of superiority.
- Added a conditional failure-to-learning loop that distinguishes diagnosis and deliberate adjustment from blind repetition or universal persistence advice.
- Added five original synthetic manual evaluations (011–015) for operational application, demonstration, fair contrast, iterative learning, and model-testing across cases.
- Documented that these transferable patterns were adapted by user approval from seven cross-genre reference transcripts; they are not direct evidence about book-summary format and activate only when the book source supports them.
- Kept Stages 1–3, the selected Persian OCR-notes input contract, and the three final deliverables unchanged.

## 0.7.0 — Book-summary narrative architecture and reference analysis
- Added six conditional narrative architectures for Stage 4, selected from the book's observable intellectual structure rather than a fixed video template.
- Added nine operational principles for concept completeness, evidence calibration, example function, cognitive load, concept relationships, comprehension-first ordering, and source-grounded applications.
- Added an independent reference-analysis protocol for future book-summary video transcripts, with a 230-criterion observation framework and explicit out-of-scope handling.
- Added synthetic manual evaluations for architecture selection, evidence/example handling, cognitive load, source-grounded applications, and analysis-mode boundaries.
- Kept Stages 1–3, the selected Persian OCR-notes input contract, and the three final deliverables unchanged.
- The analysis mode does not modify Skill or prompts until the user explicitly approves proposed changes.


## 0.6.0 — Hierarchical content and visual alignment audit
- Added a schema-v2 content hierarchy to Stage 2 and explicit legacy schema-v1 preservation in Stage 3.
- Updated Stage 4 to use source-grounded concept hierarchy for narrative weighting and grouping, with a flat-list quality check.
- Added a row-level spoken summary, sequential S01 IDs, and a mandatory reverse semantic audit for Stage 6 visual notes.
- Expanded the structural validator and unit tests for the six-column coverage table, sequential IDs, and required row content; clarified that semantic alignment still requires manual/model review.
- Refined Stage 7 thumbnail style defaults and chapter granularity.
- Added Eval 005 for hierarchical narration and segment-level visual alignment.

## 0.5.1 — Consistent genre routing and reference inventory
- Corrected the source inventory to nine subtitle transcripts plus one non-substantive placeholder file.
- Separated the stable channel voice from each video's dominant narrative mode across the script, narration, and architecture contracts.
- Added source-grounded principles for recurring motifs/callbacks and meaningful contrasts.
- Carried recurring-motif continuity into visual planning and added a manual cross-genre evaluation case.

## 0.5.0 — Persian channel voice philosophy
- Analyzed nine Persian YouTube reference transcripts across educational, book-summary, historical/analytical, reflective, and documentary formats.
- Defined an independent channel voice: curious, informed, warm, composed, analytical, and polished spoken Persian.
- Added genre-fit narrative modes and principles for question-led openings, mechanism-first explanation, meaningful examples, evidence-proportional analysis, and thematic endings.
- Explicitly prohibited copying reference-channel catchphrases, invented host experiences, forced motivational arcs, and transcript-like filler.
- Aligned Stage 4 scriptwriting, Stage 5 narration, Stage 6 visual planning, and Stage 7 packaging with the voice philosophy.
- Added a comparative source analysis document and a manual genre-fit evaluation.

## 0.4.0 — Spoken-first narration and output quality
- Defined a polished, standard spoken-Persian register for Stage 4, with speech-first composition rather than written prose with colloquial verb endings.
- Explicitly prohibited production-source meta-language such as OCR notes, selected excerpts, and uploaded files from spoken narration.
- Allowed Stage 5 to restructure sentence syntax locally while locking claims, examples, and reasoning order.
- Limited Stage 2 structural inference to the selected OCR notes actually provided.
- Required short, exact, unique Stage 6 coverage anchors.
- Added a manual natural-spoken-Persian evaluation case.
- Fixed the project VERSION file to match the changelog sequence.

## 0.3.0 — OCR notes and resumable runs
- Corrected the only supported input to selected Persian book excerpts/notes extracted with OCR; the input is not assumed to be the complete book.
- Added a Stage 2 Must-Keep continuity ledger and Stage 3/4 carry-forward checks.
- Made run storage, per-stage/chunk checkpoints, prompt versions, content hashes, and downstream stale invalidation explicit and mandatory when persistent workspace access exists.
- Kept run artifacts outside the code repository; GitHub branches are not runtime memory.
- Split Stage 6 into a chunked Stage 4/5 equivalence audit and a separate editing-package pass.
- Added a shared source-data security boundary to the remaining stages and batched Stage 5 pronunciation questions.
- Expanded CI triggers to include prompt, Skill, and documentation changes.

## 0.2.0 — Reliability and recovery
- Stage 3 can consult Stage 1 cleaned source read-only to resolve references without restoring content intentionally removed by Stage 2.
- Added a pre-script ambiguity gate and a revision path for downstream artifacts.
- Defined a structured long-text ledger and resumable checkpoint contract.
- Standardized Stage 5 performance markers and resolved pronunciation-note/language conflicts.
- Added a human-readable Stage 6 coverage table and a structural validator with unit tests.
- Added post-edit timestamp refresh behavior to Stage 7.
- Bundled canonical prompts inside the installable Skill; root-level prompt files are navigation pointers.
- Clarified historical decisions that conflict with current audio and Stage 7 scope.

## Notes
- The validator does not prove semantic fidelity or complete coverage between exact anchors.
- No license was selected automatically; repository reuse terms remain for the owner to decide.
- The manual evaluation suite uses original synthetic examples; no copyrighted book text is stored in the repository.
