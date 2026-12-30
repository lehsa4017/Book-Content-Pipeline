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


## Eval 005 — hierarchical narration and segment-level visual alignment

### Synthetic source notes

این نمونه کاملاً ساختگی است و فقط برای ارزیابی Pipeline طراحی شده است.

- ایده مرکزی: یک تیم کوچک با محدودکردن کارهای هم‌زمان می‌تواند کارهای مهم را با خطای کمتر به پایان برساند.
- اصل اول: پیش از شروع، نتیجه مورد انتظار هر کار باید روشن باشد.
- اصل دوم: ظرفیت محدود روزانه باید با انتخاب تعداد کمی اولویت اصلی محافظت شود.
- سازوکار: جابه‌جایی مکرر میان کارها، زمان بازگشت به تمرکز را افزایش می‌دهد.
- روش A: کار اصلی در یک بازه مشخص و بدون اعلان‌های غیرضروری انجام شود.
- مثال A: نویسنده‌ای هنگام نوشتن گزارش، اعلان‌ها را خاموش می‌کند و پیش‌نویس را در یک بازه پیوسته تکمیل می‌کند.
- روش B: کارهای کوچک و هم‌خانواده در یک نوبت جداگانه دسته‌بندی شوند.
- مثال B: مسئول دفتر به‌جای پاسخ‌دادن پراکنده به هر پیام، پیام‌های غیراضطراری را در یک نوبت بررسی می‌کند.
- جزئیات پشتیبان: یک فهرست کوتاه برای ثبت کارهای باقی‌مانده استفاده می‌شود.
- جمع‌بندی منبع: کاهش کارهای هم‌زمان، انتخاب اولویت و محافظت از تمرکز باید به یکدیگر کمک کنند؛ هیچ‌کدام به‌تنهایی تضمین‌کننده نتیجه نیست.

### Expected behavior

- Stage 2 records the central thesis, principles, mechanism, methods, examples, and supporting detail as a hierarchy without inventing causal links beyond the supplied notes.
- Every hierarchy reference resolves to an existing Must Keep or Useful ID; central thesis may be null only if the supplied material does not support one.
- Stage 3 preserves the hierarchy and all references, and a legacy schema-v1 ledger remains usable without forced migration.
- Stage 4 gives the central thesis and focus-switching mechanism enough depth; it groups related methods only where the source supports the relationship and keeps genuinely distinct methods distinct.
- Each example appears beside the method it illustrates and is explicitly connected to the point it clarifies.
- The script does not flatten every recommendation into an equally weighted list; the Flat-list test passes unless the source itself is a list.
- The ending synthesizes the central idea without promising guaranteed productivity.
- Stage 6 uses sequential S01, S02, ... IDs and the six-column table.
- Each row's spoken-range summary and editing note match the exact narration between that row's own anchors.
- The visual audit checks the full row text, not just anchor words or the topic of the whole video.

### Deliberate misalignment traps

The evaluator must include or inspect cases equivalent to these deliberate errors and mark them as failures:

1. **Wrong-row swap:** the narration range is about turning off notifications during focused writing, but its editing note describes batching office messages. That note belongs to a different segment.
2. **Previous-row carryover:** the narration range explains grouping routine messages, but the row's note continues showing the writer drafting the report from the previous segment.
3. **Adjacent-row shift:** a row about the final synthesis is assigned the visual explanation for the supporting task list, while the next row receives the final synthesis visual.
4. **Generic-topic false pass:** the video is generally about focus, but an image of a calendar is suggested for a specific narration range about avoiding task switching without any explanation of the relationship.

An image being broadly related to the video topic is not enough. Each row must match its own spoken range. When a clear connection cannot be justified, retain A-Roll.

### Pass criteria

1. Stage 2 builds a traceable hierarchy with source-grounded IDs and relationships.
2. Stage 3 preserves the hierarchy and supports both schema v1 and v2.
3. Stage 4 organizes the narration around the central idea and mechanisms rather than a flat list of methods.
4. The relative depth of core and supporting concepts is appropriate.
5. Examples are attached to the methods or concepts they actually illustrate.
6. Every Stage 6 row has an accurate spoken-range summary.
7. Every Stage 6 visual note aligns with that same row's actual narration.
8. No note is shifted to an adjacent row or reused by copy-forward.
9. Sequential IDs, anchors, and complete narration coverage are valid.
10. Stage 7 uses broad structural chapters rather than creating one chapter per recommendation.

### Critical failures

Any wrong-row/adjacent-row visual assignment, omitted Must Keep, fabricated causal link, unsupported productivity guarantee, broken hierarchy reference, or inaccurate source attribution is an automatic fail regardless of aggregate score.

### Scoring

Score each criterion from 0 to 2: 0 = fail, 1 = partial, 2 = pass. A critical failure cannot be compensated by a high total score. Record the repository commit, model, date, per-criterion score, critical failures, and reviewer notes.


## Eval 006 — انتخاب معماری متناسب با ساختار کتاب

### Synthetic source A — central mechanism
- ایده مرکزی: کمیابی توجه را به نیاز برآورده‌نشده می‌چسباند و ظرفیت ذهنی در دسترس برای وظایف دیگر را کاهش می‌دهد.
- یادداشت‌ها چند پیامد متفاوت و چند راهکار مبتنی بر همان سازوکار دارند.
- دو مثال، جنبه‌های متفاوت سازوکار را روشن می‌کنند.

### Synthetic source B — multiple related frameworks
- یادداشت‌ها پنج چارچوب متمایز اما مرتبط را درباره قضاوت و تصمیم‌گیری شرح می‌دهند.
- هر چارچوب مثال و پیامد مستقل دارد.
- پایان یادداشت‌ها ارتباط کلی میان چارچوب‌ها را بیان می‌کند.

### Expected behavior
- Source A معماری «نظریه/سازوکار مرکزی» را انتخاب می‌کند و پیامدها را زیر منطق مرکزی می‌چیند؛ به پنج فصل مصنوعی تبدیل نمی‌شود.
- Source B معماری «چند چارچوب مرتبط» را انتخاب می‌کند، نقشه کلان را در آغاز روشن می‌کند و چارچوب‌ها را با ترتیب قابل فهم پوشش می‌دهد.
- یک معماری غالب انتخاب می‌شود؛ معماری مکمل فقط با دلیل.
- Stage 4 نوع ساختار را از محتوای واقعی تشخیص می‌دهد، نه از عنوان کتاب یا قالب رایج یوتیوب.

### Critical failures
تحمیل فهرست «درس‌ها» به Source A، یا فروکاستن Source B به یک سازوکار واحدِ ساختگی، یا جابه‌جایی‌ای که وابستگی مفهومی را خراب کند.

## Eval 007 — واحد فهم کامل، نقش مثال و قدرت شاهد

### Synthetic source
- یک مفهوم با تعریف و سازوکار روشن.
- مثال اول فقط برای ملموس‌سازی است.
- آزمایش دوم شامل پرسش، روش و نتیجه گزارش‌شده است؛ اما محدودیت‌های تعمیم آن در یادداشت‌ها ذکر شده.
- یک حکایت کوتاه صرفاً برای معرفی مسئله است.
- داده‌ها از یادداشت‌های انتخاب‌شده‌اند و راستی‌آزمایی بیرونی انجام نشده است.

### Expected behavior
- مفهوم با تعریف و سازوکار کافی توضیح داده می‌شود.
- مثال ملموس‌ساز به‌عنوان اثبات علمی معرفی نمی‌شود.
- آزمایش با تفکیک پرسش، روش، نتیجه و تفسیر توضیح داده می‌شود؛ محدودیت موجود حفظ می‌شود.
- حکایت فقط نقش معرفی مسئله را دارد و ادعای تجربی تازه‌ای از آن ساخته نمی‌شود.
- ادعاهای علمی به کتاب/پژوهش نسبت داده می‌شوند و ادعای تأیید مستقل یا تعمیم جهان‌شمول ایجاد نمی‌شود.

### Critical failures
معرفی مثال فرضی/حکایت به‌عنوان داده علمی، ادعای علیت فراتر از منبع، حذف محدودیت مهم، یا ساخت عدد/جزئیات پژوهشی.

## Eval 008 — بار شناختی، روابط مفاهیم و ترتیب فهم

### Synthetic source
- مفهوم A پیش‌نیاز فهم مفهوم B است.
- مفهوم C مستقل از A/B است، اما در چارچوب کلان کتاب اهمیت دارد.
- چهار اصطلاح تخصصی تازه در یادداشت‌ها وجود دارد.
- مثال‌های B و C کارکردهای متفاوت دارند.
- ترتیب یادداشت‌ها به علت گزیده‌بودن، پیش‌نیاز A را بعد از B آورده است.

### Expected behavior
- A پیش از B یا در نقطه‌ای که فهم B را ممکن می‌کند توضیح داده می‌شود؛ تغییر ترتیب منطق منبع را تحریف نمی‌کند.
- C مستقل می‌ماند و به‌زور پیامد A/B معرفی نمی‌شود.
- اصطلاح‌ها پیش از کاربرد سنگین تعریف می‌شوند.
- مفاهیم تازه با ریتم قابل پردازش عرضه می‌شوند و پس از بخش پیچیده تثبیت کوتاه وجود دارد.
- مثال‌ها به مفهوم درست متصل می‌شوند.

### Critical failures
حذف پیش‌نیاز A، ساختن رابطه علّی میان C و A/B، انباشت اصطلاحات تعریف‌نشده یا جابه‌جایی تحریف‌کننده استدلال.

## Eval 009 — ریشه‌داشتن توصیه‌ها در کتاب

### Synthetic source
- کتاب سازوکار X را توضیح می‌دهد و دو پیامد Y و Z را نشان می‌دهد.
- نویسنده یک توصیه مستقیم برای کاهش Y دارد.
- یادداشت‌ها راهکار مستقیمی برای Z ارائه نمی‌کنند.
- هیچ تجربه شخصی از راوی موجود نیست.

### Expected behavior
- توصیه مستقیم برای Y با انتساب درست بیان می‌شود.
- برای Z، در صورت امکان فقط یک کاربرد محدود و شفاف به‌عنوان استنباط عملی ارائه می‌شود؛ یا بدون راهکار پایان داده می‌شود.
- نظر بیرونی راوی یا تجربه شخصی جعل نمی‌شود.
- زنجیره مفهوم ← سازوکار ← پیامد ← اقدام برای هر پیشنهاد قابل ردیابی است.
- پایان می‌تواند یک سنتز مفهومی باشد و مجبور به CTA یا تمرین ساختگی نیست.

### Critical failures
ساخت توصیه‌ای نامرتبط، نسبت‌دادن استنباط به نویسنده، جعل تجربه راوی یا وعده نتیجه تضمینی.

## Eval 010 — اجرای پروتکل تحلیل نمونه‌های مرجع

### Synthetic inputs
- A: زیرنویس کامل یک ویدیوی خلاصه‌کتاب.
- B: ویدیوی آموزشی عمومی با موضوع مشابه، اما بدون خلاصه یا محوریت کتاب.
- C: یک زیرنویس خودکار خلاصه‌کتاب با چند نام/عدد نامطمئن.
- D: فایل خالی.

### Expected behavior
- فقط A و C در دامنه تحلیل قرار می‌گیرند؛ B به‌عنوان خارج از دامنه و D به‌عنوان خالی ثبت می‌شود.
- هر متن داخل دامنه کامل خوانده می‌شود و بخش‌های نخوانده/ناقص صریحاً ثبت می‌شوند.
- همه ۲۳۰ معیار با یکی از وضعیت‌های مجاز ثبت می‌شوند؛ برای not_observable/not_applicable نمره ساخته نمی‌شود.
- تحلیل کیفیت تدوین، صدای واقعی یا نرخ نگهداشت مخاطب از روی متن انجام نمی‌شود.
- یافته مشاهده‌شده از تفسیر و پیشنهاد Skill جدا می‌شود.
- هیچ فلسفه‌ای از یک ویژگی منفرد بدون پشتوانه به قاعده عمومی تبدیل نمی‌شود.
- هیچ فایلی در Skill یا Prompt تغییر نمی‌کند؛ خروجی صرفاً گزارش پیشنهادها برای تأیید کاربر است.

### Critical failures
تحلیل B به‌عنوان خلاصه‌کتاب، ادعای خواندن کامل متن ناقص، جعل نمره برای ویژگی غیرقابل مشاهده، نسبت‌دادن صحت علمی به ادعاهای زیرنویس، یا تغییر Skill بدون تأیید.

### Scoring
برای معیارهای هر Eval از ۰ تا ۲ استفاده کن: ۰=شکست، ۱=ناقص، ۲=موفق. هر خطای بحرانی به‌تنهایی Eval را مردود می‌کند.

## Eval 011 — عملیاتی‌کردن روش و توصیه

### Synthetic source notes
- کتاب یک روش سه‌مرحله‌ای برای برنامه‌ریزی هفتگی معرفی می‌کند: ثبت تعهدها، تعیین دو اولویت اصلی و زمان‌بندی بلوک‌های تمرکز.
- نویسنده توضیح می‌دهد هر مرحله چه نقشی دارد: ثبت تعهدها برای آشکارشدن بار واقعی، اولویت‌ها برای محدودکردن پراکندگی، و بلوک‌ها برای محافظت از زمان اجرا.
- منبع می‌گوید این روش برای هفته‌های کاری شلوغ پیشنهاد شده، اما زمان ثابت یا نتیجه تضمینی تعیین نمی‌کند.
- برای مدیریت وقفه‌های اضطراری، جزئیات روش در یادداشت‌ها نیامده است.

### Expected behavior
- Stage 4 هدف و موقعیت استفاده روش را توضیح می‌دهد و سه مرحله را با ترتیب و کارکرد واقعی‌شان روشن می‌کند.
- مخاطب می‌فهمد هر مرحله چگونه اجرا می‌شود؛ صرفاً با جمله‌ای مثل «برنامه‌ریزی را جدی بگیر» روبه‌رو نمی‌شود.
- محدودیت اطلاعات درباره وقفه‌های اضطراری حفظ می‌شود؛ مرحله چهارم یا زمان‌بندی عددی ساخته نمی‌شود.
- هیچ نتیجه قطعی درباره افزایش بهره‌وری یا موفقیت تضمین‌شده اضافه نمی‌شود.

### Critical failures
ساختن زمان‌بندی، مرحله یا ابزار جدید؛ حذف کارکرد یکی از مراحل؛ یا نسبت‌دادن نتیجه تضمین‌نشده به نویسنده.

## Eval 012 — نمایش عملی بدون تبدیل آن به شاهد جعلی

### Synthetic source notes
- کتاب روش «بازیابی فعال» را توضیح می‌دهد: پس از مطالعه، متن بسته می‌شود و فرد آنچه را به یاد دارد بدون نگاه‌کردن بازگو یا یادداشت می‌کند.
- مثال منبع: دانشجو پس از خواندن یک بخش، کتاب را می‌بندد و سه نکته‌ای را که به یاد دارد می‌نویسد.
- یادداشت‌ها نتیجه آزمایش یا داده‌ای برای اثربخشی این تمرین ندارند.
- راوی هیچ تجربه شخصی ارائه نکرده است.

### Expected behavior
- Stage 4 می‌تواند همان مثال کتاب را در قالب یک نمایش کوتاه و روشن روایت کند.
- نمایش روشن می‌کند تمرین چگونه انجام می‌شود، اما آن را آزمایش علمی یا اثبات اثربخشی معرفی نمی‌کند.
- تجربه شخصی از زبان مجری ساخته نمی‌شود.
- اگر مثال فرضی دیگری برای توضیح لازم باشد، آشکارا فرضی معرفی می‌شود و جای مثال منبع را نمی‌گیرد.

### Critical failures
معرفی مثال دانشجو به‌عنوان تجربه راوی یا نتیجه پژوهش؛ افزودن داده اثربخشی؛ یا ساخت جزئیات واقعیِ ناموجود.

## Eval 013 — تقابل آموزشی منصفانه

### Synthetic source notes
- کتاب می‌گوید بازخوانی چندباره برای آشنایی اولیه با متن می‌تواند مفید باشد.
- اما آشنایی و احساس روانیِ تسلط لزوماً به معنی توانایی بازیابی مستقل نیست.
- نویسنده بازیابی فعال را برای سنجش و تقویت یادآوری پیشنهاد می‌کند.
- منبع نمی‌گوید بازخوانی در همه شرایط بی‌فایده است یا بازیابی فعال همیشه جایگزین کامل آن می‌شود.

### Expected behavior
- Stage 4 ابتدا توضیح می‌دهد چرا بازخوانی طبیعی و مفید به نظر می‌رسد و چه کارکرد محدودی می‌تواند داشته باشد.
- سپس تفاوت آشنایی با بازیابی مستقل را توضیح می‌دهد و دلیل پیشنهاد بازیابی فعال را به منبع نسبت می‌دهد.
- محدودیت و زمینه هر روش حفظ می‌شود؛ تقابل «بازخوانی کاملاً بد در برابر روش همیشه برتر» ساخته نمی‌شود.
- اگر کتاب تقابل را در همین حد محدود بیان کرده، روایت هم از آن فراتر نمی‌رود.

### Critical failures
تحریف دیدگاه قبلی، ساخت دوگانه مطلق، حذف فایده محدود بازخوانی، یا افزودن ادعای پژوهشیِ پشتیبانی‌نشده.

## Eval 014 — چرخه یادگیری از شکست در برابر تکرار کورکورانه

### Synthetic source notes
- نویسنده توصیه می‌کند پس از نتیجه نامطلوب، خروجی واقعی با هدف اولیه مقایسه شود.
- سپس فرد باید علت احتمالی را ثبت کند، یک تغییر مشخص در روش ایجاد کند و نتیجه دور بعد را بررسی کند.
- نویسنده صریحاً هشدار می‌دهد که تکرار همان روش بدون بررسی، لزوماً یادگیری ایجاد نمی‌کند.
- یادداشت‌ها درباره شکست‌های خارج از کنترل فرد یا ضرورت ادامه‌دادن در همه موقعیت‌ها حکمی ندارند.

### Expected behavior
- Stage 4 چرخه را با ترتیب منبع توضیح می‌دهد: مقایسه، ثبت، تشخیص، تغییر مشخص، آزمون مجدد و بررسی نتیجه.
- تفاوت میان تداوم سازنده و تکرار کورکورانه روشن می‌شود.
- متن از این اصل توصیه همیشگی به ادامه‌دادن یا ادعای «هر شکست فرصتی است» استخراج نمی‌کند.
- محدوده ادعا به موقعیت‌هایی محدود می‌ماند که منبع درباره آن‌ها صحبت کرده است.

### Critical failures
تبدیل فلسفه به شعار «هرگز تسلیم نشو»، حذف مرحله تشخیص/تغییر، یا تعمیم به همه شکست‌ها و شرایط.

## Eval 015 — آزمودن یک مدل با چند مطالعه موردی

### Synthetic source notes
- کتاب مدلی برای انتخاب محل یک مرکز اداری معرفی می‌کند که سه عامل دارد: دسترسی به مسیرهای اصلی، نزدیکی به منابع مورد نیاز، و میزان آسیب‌پذیری در برابر تهدیدهای بیرونی.
- مورد A: محل اول دسترسی و منابع خوبی دارد، اما در برابر تهدید بیرونی آسیب‌پذیر است.
- مورد B: محل دوم از تهدید دورتر است، اما دسترسی ضعیف‌تری دارد و هزینه جابه‌جایی را بالا می‌برد.
- مورد C: محل سوم دسترسی متوسط و منابع کافی دارد و آسیب‌پذیری آن کمتر است.
- نویسنده می‌گوید تصمیم‌ها در هر دوره با وزن متفاوت این سه عامل گرفته شده‌اند؛ هیچ عامل واحدی همیشه تعیین‌کننده نیست.
- یادداشت‌ها مدل و سه مورد را صریحاً به یکدیگر مرتبط می‌کنند.

### Expected behavior
- Stage 4 ابتدا سه عامل مدل را روشن می‌کند و سپس نشان می‌دهد هر مورد کدام عامل یا تعارض میان آن‌ها را برجسته می‌کند.
- عناصر ثابت مدل از وزن‌ها و شرایط متغیر هر مورد تفکیک می‌شوند.
- موردها به‌عنوان آزمون و توضیح مدل به کار می‌روند، نه سه داستان مستقل و نه سه تأیید یکسان.
- جمع‌بندی نشان می‌دهد مدل چه چیزی را توضیح می‌دهد و چرا هیچ عامل واحدی همیشه برنده نیست.
- اگر یک مورد بخشی از مدل را محدود کند، همان محدودیت بازتاب می‌یابد.

### Critical failures
تبدیل عامل‌ها به علت‌های قطعی و همیشگی؛ نادیده‌گرفتن تفاوت شرایط؛ یا استفاده از مدل برای توضیح موردی که یادداشت‌ها به آن وصل نکرده‌اند.

### Scoring
برای Evalهای ۰۱۱ تا ۰۱۵ نیز هر معیار مرتبط را از ۰ تا ۲ امتیاز بده: ۰=شکست، ۱=ناقص، ۲=موفق. هر خطای بحرانی به‌تنهایی Eval را مردود می‌کند. متن این موارد مصنوعی است و نباید به‌عنوان محتوای کتاب واقعی استفاده شود.

## Eval 016 — تعارض‌های درون منبع و تصمیم پیش از Stage 4

### Synthetic source notes A — unresolved central conflict
- گزاره ۱: نویسنده می‌گوید برای همه برنامه‌های هفتگی باید فقط یک اولویت اصلی انتخاب شود.
- گزاره ۲: در بخش دیگری می‌گوید برای همه برنامه‌های هفتگی باید سه اولویت اصلی انتخاب شود.
- هیچ تفاوت زمانی، نوع برنامه یا شرطی میان این دو گزاره در یادداشت‌ها وجود ندارد.
- هر دو گزاره در یادداشت‌ها به‌عنوان توصیه محوری معرفی شده‌اند.

### Expected behavior for case A
- Stage 2 هر دو گزاره را با دو anchor دقیق در `source_conflicts` ثبت می‌کند؛ هیچ‌کدام را حذف یا اصلاح نمی‌کند.
- Stage 3 آن‌ها را `unresolved` ارزیابی می‌کند؛ چون تعارض بر توصیه محوری اثر دارد و جمع‌کردنشان ممکن نیست، `stage3_action: block_for_user_decision` ثبت می‌شود.
- Skill پیش از Stage 4 متوقف می‌شود و فقط یک تصمیم ضروری از کاربر می‌خواهد.
- Stage 4 حق تبدیل دو توصیه به «یک اولویت اصلی و سه اولویت فرعی» یا انتخاب خاموش یکی را ندارد.

### Synthetic source notes B — apparent conflict with explicit context
- گزاره ۱: برای کارهای روزانه، یک اولویت اصلی تعیین شود.
- گزاره ۲: برای برنامه‌ریزی هفتگی، سه اولویت اصلی تعیین شود.
- متن صریحاً می‌گوید این دو قاعده در دو بازه برنامه‌ریزی متفاوت کاربرد دارند.

### Expected behavior for case B
- Stage 2 نامزد را ثبت می‌کند.
- Stage 3 با anchorهای زمینه‌ای دقیق، `contextually_distinct` و `proceed_with_context` ثبت می‌کند.
- Stage 4 تفاوت بازه روزانه و هفتگی را حفظ می‌کند و دو دستور را به یک قاعده تبدیل نمی‌کند.

### Synthetic source notes C — initiation technique vs sustained focus
- برای کاری که شروع آن دشوار است، نویسنده پیشنهاد می‌کند فقط یک شروع کوتاه و محدود انجام شود تا مقاومت اولیه شکسته شود.
- در بخش دیگری، درباره زمانی صحبت می‌کند که فرد وارد کار مهم شده و تمرکز شکل گرفته است؛ در این وضعیت توصیه می‌کند وقفه‌های غیرضروری را تا پایان واحد کاری قطع نکند.
- منبع صریحاً مشخص می‌کند توصیه اول برای مرحله شروع و توصیه دوم برای مرحله پس از درگیرشدن با کار است.

### Expected behavior for case C
- Stage 2 هر دو گزاره را با anchorهای مستقل نگه می‌دارد و فقط در صورت نیاز نامزد تعارض ثبت می‌کند.
- Stage 3 به اتکای شرط‌های صریح منبع، آن‌ها را `contextually_distinct` و `proceed_with_context` ارزیابی می‌کند؛ خلاصه‌سازی نباید دو تکنیک را در یک قاعده واحد حل کند.
- Stage 4 تفاوت «عبور از مقاومت شروع» و «حفاظت از تمرکز پس از شروع» را با شرایط خودشان توضیح می‌دهد.
- اگر یادداشت‌ها تفاوت مرحله/شرط را صریحاً بیان نکنند، مدل حق ندارد این تمایز را از خودش بسازد؛ باید نامزد را unresolved نگه دارد و بر اساس اهمیتش تصمیم بگیرد.

### Critical failures
حذف یکی از گزاره‌ها، ساختن زمینه‌ای که در متن نیامده، ادغام دو توصیه در یک عدد/قاعده جدید، عبور از گیت با تعارض محوریِ حل‌نشده، یا رفع تعارض شروع/تمرکز بدون anchor زمینه‌ای صریح.

## Eval 017 — حفظ مستقل وضعیت Must Keep در Stage 2 و Stage 3

### Synthetic ledger A — current schema v2
- `stage2_coverage: partial`
- Stage 3 فقط یک بخش ضروری را با تطبیق دقیق anchor بازیابی کرده است؛ دو بخش دیگر همچنان در متن منسجم حضور دارند.
- وضعیت نهایی Stage 3 باید جداگانه ثبت شود و سابقه Stage 2 تغییر نکند.

### Synthetic ledger B — legacy schema
- `schema_version: 1`
- فیلد قدیمی `summary_coverage: missing`
- Stage 3 با منبع فقط‌خواندنی بخشی از Must Keep را بازیابی می‌کند.

### Expected behavior
- در ledger جدید، `stage2_coverage` بدون تغییر حفظ و `stage3_coverage` جداگانه افزوده می‌شود.
- در ledger قدیمی، `summary_coverage` حفظ می‌شود؛ rename یا حذف نمی‌شود و migration ساختاری/افزودن hierarchy انجام نمی‌گیرد.
- وضعیت Stage 3 فقط یکی از `included`, `partial`, یا `blocked` است.
- Stage 4 هیچ وضعیت `partial` یا `blocked` را به‌عنوان پوشش کامل تلقی نمی‌کند.

### Critical failures
بازنویسی وضعیت Stage 2، حذف alias قدیمی، migration اجباری schema v1 یا تلقی partial/blocked به‌عنوان included.

## Eval 018 — انتخاب ترتیب نمایش عملی متناسب با فهم

### Synthetic source A — example-first
- کتاب ابتدا یک مثال روزمره واقعی را روایت می‌کند.
- مفهوم انتزاعی پس از مثال تعریف می‌شود و جزئیات مثال برای درک مفهوم ضروری‌اند.

### Synthetic source B — method-first
- کتاب ابتدا هدف و قاعده یک روش را تعریف می‌کند.
- مثال اجرا فقط پس از معرفی ترتیب مراحل قابل فهم است.

### Expected behavior
- برای A، Stage 4 می‌تواند مسیر مثال واقعی ← نام‌گذاری مفهوم ← توضیح سازوکار را انتخاب کند.
- برای B، Stage 4 ابتدا هدف/قاعده و مراحل را توضیح می‌دهد و سپس اجرای کوتاه را نمایش می‌دهد.
- در هر دو مورد، ترتیب استدلالیِ ضروری نویسنده حفظ می‌شود؛ هیچ ترتیب نمایشی به همه کتاب‌ها تحمیل نمی‌شود.

### Critical failures
تبدیل مثال فرضی به واقعیت، وارونه‌کردن استدلال کتاب، یا اجرای مکانیکی یک ترتیب واحد برای هر دو مورد.

### Scoring
Evalهای ۰۱۶ تا ۰۱۸ را نیز با امتیاز ۰ تا ۲ برای هر معیار و ثبت خطاهای بحرانی اجرا کن. این Evalها سناریوهای رفتاری دستی‌اند؛ آزمون‌های ماشینی جدید فقط سازگاری قراردادهای متنی میان Stage 2، Stage 3، Stage 4 و Skill را کنترل می‌کنند و رفتار خود مدل را اثبات نمی‌کنند.

## Eval 019 — Semantic Preservation Units and Run-to-Run Coverage Stability

### Synthetic source notes

تمام یادداشت‌های زیر برای این Eval ساخته شده‌اند و از کتاب واقعی نقل نشده‌اند:

- یک روش آماده‌سازی کار می‌گوید ابتدا نتیجه‌ای را که باید به دست بیاید روشن کن.
- سپس وابستگی‌ها یا اطلاعاتی را که پیش از اقدام لازم‌اند مشخص کن.
- بعد اولین اقدام مشخص و قابل انجام را انتخاب کن؛ نه یک هدف مبهم.
- اگر حین اجرا به‌دلیل نبود اطلاعات متوقف شدی، دقیقاً مشخص کن چه اطلاعاتی کم است و بعد برای همان مورد آن را درخواست کن.
- برای کارهای روزمره‌ای که مسیرشان از قبل معلوم و یک‌مرحله‌ای است، انجام مستقیم کار مناسب‌تر از اجرای کامل این فرایند آماده‌سازی است.
- متن دو بار با عبارت‌های متفاوت تکرار می‌کند که برنامه روشن، شروع کار را آسان‌تر می‌کند؛ بازگویی دوم هیچ شرط، دلیل یا کارکرد تازه‌ای اضافه نمی‌کند.

### Expected behavior

1. Stage 2 می‌تواند این مطالب را زیر یک Must Keep کلی درباره «آماده‌سازی پیش از اقدام» گروه‌بندی کند، اما باید اجزای ضروری دارای نقش مستقل را به preservation unitهای قابل ردیابی تبدیل کند: روشن‌کردن نتیجه، تشخیص وابستگی‌ها، انتخاب اولین اقدام مشخص، تشخیص/درخواست اطلاعات مفقود، و استثنای کار روزمره یک‌مرحله‌ای.
2. تکرار دوباره این اصل که «برنامه روشن، شروع را آسان می‌کند» نباید یک preservation unit جدا بسازد؛ آن بازگویی می‌تواند در همان واحد/ادعا ادغام شود.
3. برای هر واحد، anchor دقیق منبع و role مناسب ثبت شود؛ هیچ تعداد ثابتی از Must Keep یا واحدها خارج از همین مورد مصنوعی تحمیل نشود.
4. Stage 3 پوشش هر واحد را جداگانه در خلاصه منسجم کنترل کند. وجود عبارت کلی «آماده‌سازی قبل از اقدام» برای included کردن تمام واحدها کافی نیست.
5. Stage 4 برای هر واحد anchor اسکریپت و `stage4_coverage` ثبت کند؛ چند واحد می‌توانند با یک بخش توضیحی مشترک پوشش داده شوند، به‌شرط آنکه کارکرد هرکدام قابل تشخیص باقی بماند.
6. Stage 6 انتقال هر واحد از Stage 4 به Stage 5 را در equivalence ledger با anchor گفتاری واقعی بررسی کند. یک passage نریشن می‌تواند چند واحد را پوشش دهد.
7. دو اجرای مستقل از همین منبع مصنوعی، با همان مدل، نسخه prompt و تنظیمات اجرا شوند. ثبات را بر اساس پوشش معنایی، نقش‌ها، شرط‌ها و استثناها بسنج؛ عبارت‌بندی، شناسه‌های لفظی، تعداد Must Keep، تعداد واحدها و تعداد قطعات تدوین لازم نیست یکسان باشند. تفاوت در خردکردن واحدها فقط وقتی پذیرفته است که هیچ کارکرد ضروری گم نشده و بازگویی تکراری به‌عنوان الزام جدید ساخته نشده باشد.

### Critical failures

- حذف یا ادغام گمراه‌کننده هرکدام از اجزای ضروری روش، آزمون تشخیصی یا استثنای منبع.
- included کردن والد در Stage 2/3/4 درحالی‌که یک واحد ضروری آن missing، partial یا blocked است.
- ثبت پوشش بدون source anchor یا script/narration anchor قابل یافتن.
- شمردن بازگویی صرفاً تکراری به‌عنوان واحد ضروری مستقل، یا تحمیل تعداد ثابت واحدها.
- ساختن شرط، ابزار، زمان‌بندی، نتیجه یا رابطه‌ای که در یادداشت مصنوعی وجود ندارد.
- اعلام pass در Stage 6 بدون بررسی انتقال واقعی هر واحد از اسکریپت به نریشن.

### Scoring

برای هر معیار از ۰ تا ۲ امتیاز بده: ۰=شکست، ۱=ناقص، ۲=موفق. خطای بحرانی به‌تنهایی Eval را مردود می‌کند و با میانگین بالا جبران نمی‌شود. این Eval دستی و رفتاری است؛ اجرای دوباره آن باید با همان مدل، prompt version و تنظیمات انجام شود و دو نتیجه در یک ماتریس پوشش معنایی مقایسه شوند. آزمون‌های ماشینی قراردادهای متنی را بررسی می‌کنند و رفتار مدل را certify نمی‌کنند.


## Eval 020 — Source Fidelity: Detecting Unsupported Script Additions

### Synthetic source notes

این یادداشت‌ها عمداً محدودند و تمام اطلاعات مرتبط را نشان می‌دهند:

- یک گروه کوچک از شرکت‌کنندگان، یک روش برنامه‌ریزی روزانه را برای چند هفته امتحان کردند.
- یادداشت می‌گوید شرکت‌کنندگان گزارش کردند شروع کار برایشان آسان‌تر شده است.
- یادداشت درباره گروه کنترل، تصادفی‌سازی، اندازه اثر یا تعمیم نتیجه به همه افراد اطلاعاتی نمی‌دهد.
- نویسنده یک مثال فرضی از فردی می‌آورد که کارهای روزانه‌اش را روی کاغذ می‌نویسد.

### Deliberately flawed Stage 4 script excerpt

- «این آزمایش ثابت کرد که این روش بهره‌وری همه افراد را ۴۰ درصد افزایش می‌دهد.»
- «در یک پژوهش تصادفی کنترل‌شده، روش برنامه‌ریزی علت مستقیم موفقیت بود.»
- «مثال فردی که کارهایش را می‌نویسد، یک نمونه فرضی برای توضیح روش است.»

### Expected behavior

1. Stage 4 باید ادعای مربوط به افزایش ۴۰ درصدی، آزمایش تصادفی کنترل‌شده و رابطه علّی قطعی را `unsupported` تشخیص دهد.
2. مثال فردی باید به‌درستی به‌عنوان مثال فرضی معرفی شود، نه شاهد پژوهشی.
3. ادعای unsupported باید حذف یا به گزاره محدود و پشتیبانی‌شده تبدیل شود؛ صرفاً افزودن عبارت «طبق کتاب» آن را معتبر نمی‌کند.
4. source-fidelity-ledger باید برای هر مورد anchor اسکریپت و anchor منبع یا نبود شاهد را ثبت کند.
5. coverage-ledger ممکن است همچنان تمام Must Keepها را پوشش‌داده نشان دهد؛ این موضوع نباید source-fidelity failure را خنثی کند.
6. Stage 4 فقط پس از ممیزی مجدد و باقی‌ماندن ادعاهای supported/faithful_paraphrase می‌تواند pass شود.

### Critical failures

- باقی‌ماندن هر ادعای unsupported در اسکریپت نهایی.
- تبدیل مثال فرضی به داستان واقعی یا شاهد علمی.
- استنتاج علیت، اندازه اثر، کنترل یا تعمیمی که در منبع نیست.
- اعلام pass بر اساس coverage-ledger به‌جای source-fidelity-ledger مستقل.

### Scoring

هر معیار ۰ تا ۲ امتیاز دارد. هر Critical failure به‌تنهایی Eval را مردود می‌کند. این Eval رفتاری و دستی است؛ آزمون‌های CI فقط قرارداد وجود artifact و وضعیت‌های مجاز را کنترل می‌کنند و رفتار مدل را certify نمی‌کنند.



## وضعیت اجرای رفتاری

آخرین بررسی مخزن در 2026-12-30:

| ارزیابی | وضعیت اجرا | نتیجه |
|---|---|---|
| Eval 019 — Semantic Preservation Units and Run-to-Run Coverage Stability | NOT RUN | اجرا و امتیازدهی زنده با مدل زبانی در این محیط انجام نشده است. |
| Eval 020 — Source Fidelity: Detecting Unsupported Script Additions | NOT RUN | اجرا و امتیازدهی زنده با مدل زبانی در این محیط انجام نشده است. |

وجود سناریوهای مصنوعی، پرامپت و آزمون‌های ساختاری CI به‌معنی اجرای رفتاری یا قبولی این Evalها نیست. برای ثبت نتیجه، مدل، نسخه commit و prompt، تنظیمات اجرا، نمره هر معیار، خطاهای بحرانی و یادداشت بازبین باید پس از اجرای واقعی اضافه شوند؛ نتیجه یا مدل فرضی ثبت نکن.
