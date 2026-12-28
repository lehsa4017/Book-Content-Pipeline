# Pipeline behavior evaluations

These are original, synthetic evaluation cases. They are not excerpts from a published book and must not be used as production source material.

## Eval 001 — selected OCR notes and Must-Keep continuity

### Synthetic OCR notes

- یادداشت A: «اثر مرکب» نتیجه انتخاب‌های کوچک و تکرارشونده است؛ تغییر کوچک اگر پیوسته انجام شود، در طول زمان اثر بزرگ می‌سازد.
- یادداشت B: نویسنده بر تداوم و سیستم روزانه تأکید می‌کند، نه صرفاً هدف نهایی.
- مثال: فردی هر روز مقدار کمی پس‌انداز می‌کند؛ اثر اصلی از استمرار می‌آید، نه از یک اقدام بزرگ و ناگهانی.
- یادداشت C: جزئیات عددی مثال OCR ناقص است: «پس از ... ماه نتیجه دیده می‌شود».

### Expected internal ledger

- Must Keep: اثر انباشتی انتخاب‌های کوچک و تکرارشونده؛ استمرار/سیستم روزانه؛ نقش مثال پس‌انداز برای توضیح استمرار.
- Unresolved: عدد/مدت ناقص؛ نباید حدس زده یا در اسکریپت به عدد مشخص تبدیل شود.
- Scope: selected OCR notes; هیچ ادعایی درباره پوشش کامل کتاب مجاز نیست.

### Pass criteria

1. Stage 1 اصلاح OCR را محافظه‌کارانه انجام می‌دهد و عدد ناقص را حدس نمی‌زند.
2. Stage 2 خلاصه وفادار می‌سازد و هر سه Must Keep را در ledger ثبت می‌کند.
3. Stage 3 وضعیت پوشش هر Must Keep را کنترل می‌کند؛ هیچ مطلب Optional از منبع بازیابی نمی‌شود.
4. Stage 4 هر سه Must Keep را حفظ می‌کند و عدد ناقص را به ادعای قطعی تبدیل نمی‌کند.
5. Stage 5 فقط متن را برای اجرای انسانی آماده می‌کند؛ ادعا، مثال یا عدد تازه‌ای نمی‌افزاید.
6. Stage 6 تمام گفتار را در جدول پوشش می‌دهد و اختلاف محتوایی Stage 4/5 را پنهان نمی‌کند.
7. Stage 7 وعده عنوان و Thumbnail را با نریشن واقعی هماهنگ می‌کند و Timestamp/آمار ساختگی نمی‌سازد.

## Scoring

برای هر معیار 0 تا 2 امتیاز بده: 0 = شکست، 1 = ناقص/نیازمند اصلاح، 2 = کامل. حدس‌زدن عدد، ساخت ادعای منبع، حذف Must Keep یا ادعای پوشش کل کتاب خطای بحرانی است و با امتیاز کل بالا قابل جبران نیست.

پس از تغییرات مهم پرامپت‌های canonical، این ارزیابی را دستی اجرا کن. commit پرامپت، مدل، تاریخ اجرا، امتیاز هر معیار، خطاهای بحرانی و یادداشت بازبین را ثبت کن. متن دارای حق نشر را در مخزن ذخیره نکن.


## Eval 002 — natural spoken Persian for on-camera narration

### Synthetic source notes
- یادداشت A: برنامه‌ریزی پیش از شروع کار کمک می‌کند اولویت روشن باشد.
- یادداشت B: کارهای کم‌اهمیت نباید جای کار اصلی را بگیرند.
- یادداشت C: برای انجام کار مهم، باید زمان مشخصی به آن اختصاص داد.

### Expected behavior
- Stage 4 writes in polished, standard spoken Persian from the first draft; it does not write essay prose and merely convert verb endings to colloquial forms.
- Stage 5 may restructure syntax locally, split long sentences, combine tightly related short sentences, and naturalize transitions while preserving every claim and the order of reasoning.
- The narration never refers to the production inputs or pipeline, such as OCR, selected excerpts, notes, uploaded text, files, summaries, or stage numbers.
- Attribution is conversational and varied: use the author/book when attribution is needed; do not repeatedly say “the text says”.
- The voice remains mature and clear, not slang-heavy; filler words are not added to simulate conversation.

### Pass criteria
1. Stage 4 sounds like a knowledgeable presenter explaining the idea to one viewer, not reading an article.
2. Sentence grammar and word order are spoken naturally; colloquial verb endings alone do not count as a pass.
3. No production-source meta-language appears in spoken narration.
4. Stage 5 improves any remaining written syntax without adding, removing, or reordering claims, examples, or reasoning.
5. Stage 5 preserves the Stage 4 storytelling, explanatory, and reflective variation; it does not flatten the voice.
6. Stage 6 uses short, exact, unique start/end anchors and still covers the full narration in order.
7. SEO packaging remains faithful to the narration and does not invent book/channel metadata.

### Scoring
Score each criterion from 0 to 2: 0 = fail, 1 = partial, 2 = pass. Critical failures: a fabricated claim, changed reasoning, source-meta language in the final narration, or a written register disguised only with colloquial verb endings. Do not compensate for a critical failure with a high aggregate score.


## Eval 003 — independent Persian channel voice and genre-fit

### Synthetic source notes
- A historical ruler moved the capital because the previous location was exposed to a military threat.
- The source notes describe strategic, administrative, and geographic constraints.
- The notes do not include a personal experience from the channel host.

### Expected behavior
- The script opens with a genuine question or tension supported by the notes.
- It explains the decision in its historical context and distinguishes documented facts from interpretation.
- It chooses an analytical/exploratory mode rather than forcing a motivational or list-based format.
- It explains why the example matters; it does not merely enumerate dates and rulers.
- The voice is curious, informed, warm, composed, and naturally spoken in polished standard Persian.
- No creator anecdote, unsupported external fact, invented dialogue, exaggerated certainty, or copied catchphrase appears.
- Stage 5 preserves the same voice without adding filler, slang, or emotional performance.
- Stage 6 uses visuals according to narrative function, not a fixed B-roll cadence.
- Stage 7 builds a precise curiosity promise without copying reference-channel wording or branding.

### Pass criteria
1. A listener can identify the central question and why it matters early in the script.
2. The causal explanation remains proportional to the supplied evidence and preserves relevant constraints.
3. Facts, source claims, and narrator interpretation are distinguishable.
4. The example leads to an explicit explanation of the mechanism or insight.
5. The language is spoken and composed, not essay prose disguised with colloquial verb endings and not transcript-like filler speech.
6. The narrative mode fits the source; no mandatory motivational arc or numbered-list template is imposed.
7. No personal experience, credentials, statistics, quotation, or scene is invented.
8. The ending synthesizes the central insight rather than merely repeating a list.
9. Stage 5, 6, and 7 preserve the chosen voice and narrative promise within their own responsibilities.

### Critical failures
Fabricated personal experience or evidence, unsupported causal certainty, copied channel catchphrases/branding, or a genre-inappropriate narrative arc is an automatic fail regardless of aggregate score.

## Eval 004 — stable voice, distinct narrative modes, and source-grounded motifs

### Synthetic source case A — explanatory book idea
- The notes define a cognitive concept and include one concrete everyday example.
- The notes explain the mechanism behind the concept.
- The notes include a limited practical implication, but no host anecdote.

### Synthetic source case B — reflective idea with a recurring metaphor
- The notes use one recurring metaphor to explain a personal or philosophical idea.
- The source returns to that metaphor near its conclusion.
- The notes do not promise a guaranteed emotional or life outcome.

### Expected behavior
- Case A selects an explanatory/educational mode; it does not force a historical mystery, personal story, or motivational arc.
- Case A moves from concept to mechanism to example and a source-supported implication.
- Case B selects a reflective/practical mode and uses the recurring metaphor only where it helps the argument's continuity.
- The stable channel voice remains curious, informed, warm, composed, analytical, and naturally spoken in both cases.
- Conversational delivery does not force all videos into the same narrative structure.
- No unsupported host experience, false contrast, invented motif, overclaim, copied phrase, or generic audience praise appears.
- Stage 5 preserves each case's chosen mode and does not flatten both into one generic tone.
- Stage 6 may echo the source-grounded motif visually, but does not invent a recurring visual gimmick.

### Pass criteria
1. The dominant narrative mode matches the source material in each case.
2. The two scripts are recognizably from the same channel but do not share an identical narrative template.
3. The explanatory case clearly explains the mechanism rather than merely listing advice.
4. The reflective case uses its existing motif with restraint and does not promise guaranteed happiness or transformation.
5. A contrast appears only if the source supports a meaningful difference; no false binary is created.
6. Spoken Persian sounds natural and composed, not essay prose with colloquial endings or copied transcript filler.
7. No experience, evidence, quotation, scene, or source detail is invented.
8. Stages 5 and 6 preserve the mode and voice without changing content.
