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
