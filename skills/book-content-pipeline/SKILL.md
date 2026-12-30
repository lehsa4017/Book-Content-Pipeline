---
name: book-content-pipeline
description: Run the complete Persian selected-OCR-notes-to-YouTube pipeline. Produces exactly three independent deliverables: human on-camera narration, an editing package, and a YouTube SEO/publishing package.
---

# Book Content Pipeline — Orchestrator

## قرارداد خروجی

مراحل ۱ تا ۷ را به‌ترتیب و بدون درخواست تأیید میان‌مرحله‌ای اجرا کن. هر اجرا دقیقاً سه خروجی مستقل و سه فایل نهایی دارد:

1. **نریشن نهایی** — فایل `01-final-narration.md`؛ متن کامل فارسی که سازنده جلوی دوربین اجرا می‌کند.
2. **پکیج تدوین** — فایل `02-editing-package.md`؛ راهنمای تدوین تصویر، شامل A-Roll/B-Roll، گرافیک، کات، موسیقی و افکت؛ بدون میکس یا پردازش صدا.
3. **بسته SEO و انتشار** — فایل `03-youtube-seo-publishing.md`؛ عنوان، Thumbnail، توضیحات، کلیدواژه‌ها و سایر اجزای انتشار یوتیوب.

این سه خروجی را در سه فایل جداگانه تحویل بده؛ محتوای آن‌ها را در یک سند واحد ادغام نکن. اگر محیط امکان ساخت فایل ندارد، سه سند مستقل با مرزبندی روشن در پاسخ ارائه کن و ادعای ساخت فایل نکن.

اگر ساخت فایل ممکن نیست و حجم پاسخ اجازه تحویل هم‌زمان هر سه سند را نمی‌دهد، artifactها را به‌ترتیب و در پیام‌های جداگانه تحویل بده؛ هر پیام باید نام دقیق فایل، شماره/وضعیت تحویل و مرز کامل همان artifact را داشته باشد. هیچ artifact را در میانه بخش رها نکن یا از حافظه بازسازی نکن. پس از رسیدن به محدودیت پاسخ، دقیقاً ثبت کن کدام فایل‌ها کامل تحویل شده‌اند و کدام باقی مانده‌اند؛ ادامه باید از artifact ذخیره‌شده انجام شود، نه تولید دوباره خروجی قبلی. این پروتکل فقط روش تحویل است و خروجی نهایی را از سه فایل بیشتر نمی‌کند.

گزارش مرحله‌ها، خلاصه‌های میانی، گزارش QA یا توضیح اضافه تولید نکن. کنترل کیفیت داخلی است. خروجی مراحل ۱ تا ۴ به کاربر نمایش داده نمی‌شوند، مگر صریحاً درخواست شوند.

## منبع حقیقت

پرامپت‌های canonical داخل پوشه `skills/book-content-pipeline/prompts/` مرجع اجرایی هر مرحله‌اند. پیش از اجرای هر مرحله، متن کامل همان پرامپت را بخوان. این Skill ترتیب اجرا، انتقال داده، ذخیره‌سازی، نسخه‌بندی و تحویل را مدیریت می‌کند؛ قواعد محتوایی هر مرحله را دوباره‌نویسی نکن. اسناد README و docs فقط مستندات توضیحی‌اند و منبع دستور اجرایی نیستند. Skill نباید برای اجرا به بارگذاری README یا اسناد بیرون از پوشه خودش وابسته باشد.

## حالت مستقل تحلیل نمونه‌های خلاصه‌کتاب

این حالت فقط وقتی فعال است که کاربر صریحاً تحلیل، بررسی، مقایسه یا استخراج فلسفه از متن/زیرنویس ویدیوهای **خلاصه‌کتاب** را درخواست کند. این حالت اجرای Pipeline تولیدی نیست و جای مراحل ۱ تا ۷ را نمی‌گیرد.

- پیش از تحلیل، فایل `references/book-summary-analysis-protocol.md` را کامل بخوان و همان مسیر را اجرا کن.
- دامنه فقط نمونه‌هایی است که واقعاً خلاصه یا معرفی تحلیلی یک کتاب مشخص‌اند. ویدیوهای آموزشی عمومی، سخنرانی، پادکست مستقل، ولاگ، مستند رویداد و ویدیوهای تاریخیِ بدون محوریت خلاصه یک کتاب را وارد استخراج فلسفه‌های خلاصه‌کتاب نکن؛ در صورت نیاز فقط آن‌ها را در فهرست «خارج از دامنه» ثبت کن.
- متن‌های زیرنویس خودکار را شاهد قطعی واژه‌به‌واژه، کیفیت اجرای صوتی یا صحت علمی ادعاها فرض نکن. تحلیل باید به شواهد کامل و قابل مشاهده در متن متکی باشد و محدودیت هر منبع را اعلام کند.
- تمام ۲۳۰ معیار پروتکل را بررسی کن؛ برای هر معیار وضعیت مشاهده‌شده، مشاهده‌نشده، غیرقابل‌مشاهده یا نامرتبط را تعیین کن. برای موارد قابل ارزیابی، نمره و شاهد متنی ثبت کن. از نمره‌دادن به کیفیت تصویر، تدوین، صدا یا عملکرد واقعی مخاطب صرفاً بر اساس متن خودداری کن.
- یافته‌ها را به سه گروه تفکیک کن: اصل قابل انتقال به خلاصه‌کتاب، تکنیک وابسته به نوع کتاب، و ویژگی خاص نمونه/الگوی نامطلوب. از یک ویژگی منفرد، فلسفه عمومی نساز.
- در پایان، فلسفه‌های پیشنهادی را با تعریف، کاربرد، روش اجرا، شرایط استفاده، موارد منع، پشتوانه نمونه‌ها، تداخل احتمالی با قواعد موجود، محل درج در Skill و Evaluation لازم توضیح بده.
- در حالت تحلیل، هیچ تغییری در Skill، پرامپت‌ها، اسناد، نسخه یا شاخه Git انجام نده؛ ابتدا پیشنهادها را برای بررسی کاربر ارائه کن. تنها پس از تأیید صریح کاربر، تغییرات پروژه مجازند.
- این حالت گزارش تحلیلی مستقل تولید می‌کند و قرارداد سه فایل نهایی Pipeline را تغییر نمی‌دهد. اگر کاربر اجرای عادی Pipeline را خواسته، این حالت را فعال نکن.

## قرارداد ورودی

ورودی تنها و ثابت زنجیره، **یادداشت‌ها و گزیده‌های فارسیِ انتخاب‌شده از بخش‌های مهم کتاب است که کاربر با OCR استخراج کرده**. این ورودی متن کامل کتاب نیست و خلاصه آماده‌ای که بدون OCR نوشته شده نیز نیست.

- مرحله ۱ فقط خطاهای فنی OCR را در همین گزیده‌نوت‌ها پاک‌سازی می‌کند؛ آن‌ها را به متن کامل یا پیوسته کتاب تبدیل نمی‌کند.
- مرحله ۲ گزیده‌نوت‌های پاک‌سازی‌شده را وفادارانه فشرده و اولویت‌بندی می‌کند و یک ledger داخلی نسخه ۲ برای Must Keep، تداوم مفاهیم و سلسله‌مراتب محتوایی می‌سازد؛ مرحله ۳ این ساختار را بدون migration اجباری Ledgerهای نسخه ۱ حفظ می‌کند.
- هیچ مرحله‌ای نباید ادعا کند کل کتاب را بررسی یا خلاصه کرده است، مگر کاربر صریحاً کامل‌بودن متن را اعلام کند و متن کامل واقعاً موجود باشد.
- نبودن یک فصل، مفهوم یا مثال در این گزیده‌ها، دلیل نبودن آن در کتاب نیست. هیچ زمینه، نام، نقل‌قول، عدد یا پیوند مفقودی را از حافظه یا دانش عمومی بازسازی نکن.
- اگر ورودی به‌وضوح متن OCR گزیده‌های کتاب نیست، منشأ را روشن کن؛ PDF، متن تمیز یا نوع ورودی جایگزین به گردش‌کار اضافه نکن.

## ترتیب اجباری و جریان داده

۱. prompts/01_ocr_cleanup.md — ورودی: گزیده‌نوت‌های منتخب فارسیِ OCR‌شده؛ خروجی داخلی: متن پاک‌سازی‌شده.

۲. prompts/02_faithful_summarization.md — ورودی: گزیده‌نوت‌های پاک‌سازی‌شده مرحله اول؛ خروجی داخلی: خلاصه وفادار + `INTERNAL_CONTINUITY_LEDGER` نسخه ۲ شامل Must Keep، anchorهای منبع، پیوستگی مفاهیم، `content_hierarchy`، وضعیت `stage2_coverage` و آرایه `source_conflicts` برای نامزدهای تعارض درون منبع. تحلیل ساختار و ایده مرکزی فقط به همین گزیده‌های ارائه‌شده محدود است؛ ساختار کل کتاب از روی آن‌ها حدس زده نمی‌شود. Stage 2 تعارض‌ها را ثبت می‌کند اما حل نمی‌کند.

۳. prompts/03_coherence_repair.md — ورودی: خلاصه مرحله دوم + ledger داخلی مرحله دوم + متن پاک‌سازی‌شده مرحله اول به‌عنوان مرجع کمکیِ فقط‌خواندنی؛ خروجی داخلی: متن منسجم + ledger به‌روزشده با حفظ `stage2_coverage` و ثبت مستقل `stage3_coverage` + ارزیابی تعارض‌های منبع + ابهام‌های حل‌نشده. Stage 3 باید hierarchy نسخه ۲ را حفظ کند؛ Ledgerهای قدیمی نسخه ۱ بدون migration اجباری همچنان معتبرند. پوشش تمام Must Keepها باید کنترل شود.

۴. prompts/04_youtube_script.md — ورودی: متن منسجم و ledger مرحله سوم، به‌علاوه متن پاک‌سازی‌شده Stage 1 فقط برای ممیزی وفاداری به منبع و به‌صورت فقط‌خواندنی؛ تمام Must Keepها باید `stage3_coverage: included` داشته باشند و در اسکریپت پوشش روشن بگیرند؛ هر مورد `partial` یا `blocked` مانع ورود به Stage 4 است و باید در Stage 3 حل یا با سؤال ضروری تعیین تکلیف شود؛ `source_conflicts` با اقدام `disclose_both` باید بدون سازش ساختگی روایت شوند و موارد `block_for_user_decision` مانع ورود به Stage 4 هستند؛ در صورت وجود، hierarchy برای وزن‌دهی مفاهیم و گروه‌بندی روش‌های مرتبط استفاده می‌شود، بدون ساخت رابطه علّی یا حذف موارد ضروری؛ خروجی داخلی: اسکریپت کامل یوتیوب، `source-fidelity-ledger.yaml` مستقل برای ممیزی ادعاهای افزوده‌شده، و `coverage-ledger.yaml` برای پوشش Must Keepها؛ ممیزی منبع و ممیزی پوشش دو کنترل مستقل‌اند. اسکریپت با هویت صوتی ثابتِ کنجکاو، آگاه، گرم، متین و تحلیلی و فارسی گفتاریِ معیار و پخته. برای هر ویدیو یک حالت روایی غالب (توضیحی/آموزشی، تحلیلی/اکتشافی، داستان‌محور یا تأملی/کاربردی) و در صورت نیاز یک حالت مکمل بر اساس جنس منبع انتخاب می‌شود؛ گفت‌وگویی‌بودن شیوه ارائه است، نه قالب روایی اجباری. پرسش واقعی، توضیح سازوکار، مثال معنادار، تقابل مستند و موتیفِ موجود در منبع فقط در صورت تناسب استفاده می‌شوند. تجربه شخصی و ادعای بیرونی فقط با پشتوانه واقعی مجازند؛ تقلید عبارت یا هویت کلامی کانال‌های مرجع ممنوع است. معماری روایی، Hook، Intro، Retention، انتقال‌ها و پایان‌بندی متناسب با منبع در همین مرحله طراحی می‌شوند. اشاره به OCR، گزیده‌ها، یادداشت‌ها، فایل یا مراحل تولید نباید وارد گفتار شود.

۵. prompts/05_narration_preparation.md — ورودی: اسکریپت کامل مرحله چهارم؛ خروجی نهایی شماره ۱: نریشن به زبان اسکریپت مرحله چهارم (پیش‌فرض فارسی) برای اجرای انسانی جلوی دوربین. مرحله پنجم می‌تواند جمله‌بندی و ساختار نحوی را برای گفتار طبیعی بازنویسی کند، اما معنا، ترتیب ادعاها و استدلال‌ها قفل‌اند؛ تبدیل صرفِ فعل‌ها به شکل محاوره‌ای کافی نیست. TTS جزو این گردش‌کار نیست.

۶. prompts/06_video_production_package.md — دو گذر داخلی دارد:
   - گذر اول: تطبیق کامل و قطعه‌به‌قطعه اسکریپت Stage 4 و نریشن Stage 5؛ ثبت اختلاف‌ها و ساخت `STAGE4_STRUCTURE_MAP` فشرده.
   - گذر دوم: تولید پکیج تدوین با نریشن کامل Stage 5 و نقشه ساختار تأییدشده؛ Stage 4 کامل در گذر اول خوانده می‌شود و در صورت نیاز برای رفع اختلاف دوباره بازیابی می‌شود.
   - پس از تولید جدول، ممیزی معکوس معنایی تک‌تک ردیف‌ها اجباری است؛ مضمون و توضیح تصویر باید با همان بازه گفتار منطبق باشد، نه ردیف قبل یا بعد.
   - جدول شش ستون دارد و شناسه‌ها دقیقاً متوالی از `S01` آغاز می‌شوند؛ anchorها کوتاه و یکتا باشند.
   
   خروجی نهایی شماره ۲: پکیج تدوین. این مرحله فقط تدوین تصویر و تعیین نقاط مناسب موسیقی و افکت را پوشش می‌دهد؛ برنامه ضبط، دوربین، نور، میکروفون، تجهیزات، میکس یا پردازش صدای ضبط‌شده نمی‌نویسد.

۷. prompts/07_youtube_seo.md — مرحله اجباری. ورودی‌های اصلی:
   - نریشن کامل مرحله پنجم، به‌عنوان مرجع محتوای گفتاری.
   - پکیج تدوین مرحله ششم، برای شناخت تصاویر و عناصر بصری برنامه‌ریزی‌شده.
   - اطلاعات واقعی کتاب، کانال و انتشار، اگر ارائه شده باشند.
   اسکریپت مرحله چهارم ورودی جداگانه این مرحله نیست؛ اطلاعات گفتاری لازم در نریشن نهایی و اطلاعات بصری در پکیج تدوین موجود است.
   
   خروجی نهایی شماره ۳: بسته SEO و انتشار. حتی اگر اطلاعات کانال یا داده تحلیلی موجود نیست، بسته را با پیشنهادهای محتواییِ قابل دفاع تولید کن و موارد ناموجود را مشخص کن؛ آمار، لینک، Timestamp، مشخصات کتاب یا عملکرد ساختگی نساز.

هیچ مرحله‌ای را حذف، جابه‌جا یا با مرحله دیگر ادغام نکن. Stage 4 تنها مرحله‌ای است که معماری یوتیوبی و Hook/Intro/Retention را طراحی می‌کند. Stage 2 فقط خلاصه وفادار می‌سازد.

### گیت پوشش معنایی و artifactهای Stage 4/6

- در Ledger جدید، هر Must Keep می‌تواند `preservation_units[]` اختیاری داشته باشد. Stage 2 فقط اجزای دارای کارکرد مستقل و ضروری را ثبت می‌کند؛ تکرار لفظی یا مثال تزئینی را به واحد جدا تبدیل نکن. نبود این فیلد در Ledger قدیمی، مجوز ساخت واحد جدید یا migration اجباری نیست.
- پیش از Stage 4، برای هر والد و هر واحد فرزند وضعیت `stage3_coverage` را جداگانه بخوان. اگر والد یا واحد ضروری `partial` یا `blocked` است، یا وضعیت/anchor لازم نامعتبر است، Stage 4 را اجرا نکن؛ Stage 3 را در محدوده مجاز اصلاح کن یا فقط تصمیم ضروری را از کاربر بگیر. `included` والد در صورت ناقص‌بودن هر واحد فرزند معتبر نیست.
- Stage 4 علاوه بر اسکریپت، دو artifact داخلی مستقل تولید می‌کند: `artifacts/stage-04/source-fidelity-ledger.yaml` برای ممیزی ادعاهای اسکریپت در برابر گزیده‌های OCR و `artifacts/stage-04/coverage-ledger.yaml` برای پوشش Must Keepها و preservation unitها. source-fidelity فقط با anchor مستقیم از متن پاک‌سازی‌شده Stage 1 اثبات می‌شود؛ Stage 2/3 صرفاً برای یافتن و فهم زمینه‌اند، نه شاهد جایگزین. هر دو ledger باید پیش از Stage 5 موجود، ساختاری معتبر و با `final_status: pass` باشند؛ موفقیت یکی جای دیگری را نمی‌گیرد. اگر فایل مفقود، malformed، فاقد hash/dependency قابل تطبیق یا مسدود باشد، Stage 5 اجرا نمی‌شود. برای تمام Must Keepها و preservation unitهای آن‌ها باید `stage4_coverage: included`، `coverage_mode` معتبر و `script_anchors` دقیق ثبت شده باشد. پوشش ادغام‌شده فقط وقتی پذیرفته است که کارکرد مستقل واحد از بین نرفته باشد. اگر هر مورد partial/missing است، Stage 4 را اصلاح و دوباره ممیزی کن؛ اگر پوشش وفادارانه ممکن نیست، آن را blocked نگه دار و به Stage 5 نرو.
- هر دو ledger مرحله چهارم artifact داخلی‌اند: مسیر، hash خروجی، نسخه schema و وابستگی‌هایشان را در manifest/checkpoint ثبت کن؛ به ورودی Stage 5 فقط اسکریپت بده، نه YAML. در صورت تغییر منبع، Ledger Stage 3 یا اسکریپت، هر دو ledger Stage 4 و تمام مراحل وابسته را stale کن.
- Stage 6 در گذر اول باید هر دو ledger مرحله چهارم (`source-fidelity-ledger.yaml` و `coverage-ledger.yaml`) را بخواند؛ اگر source-fidelity وضعیت `pass` ندارد یا هرکدام مفقود/نامعتبر است، ممیزی انتقال را موفق اعلام نکند. سپس coverage-ledger را همراه دو متن کامل Stage 4/5 بخواند و انتقال هر واحد را در `artifacts/stage-06-audit/equivalence-ledger.yaml` ثبت کند. `preserved` فقط با anchor واقعی Stage 5 و حفظ همان کارکرد معنایی مجاز است. حذف/تضعیف واحد ضروری `blocking` است؛ مورد مبهم `needs_review` باقی می‌ماند و مانع نهایی‌شدن Stage 6/7 است. نگاشت واحدها به گفتار/ردیف‌ها می‌تواند many-to-many باشد.
- ممیزی source-to-script در Stage 4، source-fidelity در Stage 4 و ممیزی script-to-narration در Stage 6 کنترل‌های مستقل‌اند؛ موفقیت یکی جای دیگری را نمی‌گیرد. این artifactهای داخلی خروجی چهارم کاربر نیستند و قرارداد دقیقاً سه خروجی نهایی ثابت می‌ماند.

## نگهداری artifactها و حفاظت از متن

- خروجی کامل هر مرحله را به‌عنوان artifact مستقل و نسخه‌دار نگه دار؛ به‌ویژه Stage 4 و Stage 5.
- مرحله ششم در گذر ممیزی هر دو artifact کامل را می‌خواند؛ در گذر تدوین، نریشن کامل Stage 5 و نقشه ساختار Stage 4 را به کار می‌گیرد. نقشه فشرده جایگزین artifact اصلی برای ممیزی یا رفع اختلاف نیست.
- مرحله ششم حق تغییر، حذف، کوتاه‌کردن، بازنویسی یا جابه‌جایی نریشن را ندارد.
- مرحله هفتم از نریشن و پکیج تدوین تأییدشده استفاده می‌کند و حق تغییر آن دو را ندارد.
- سه خروجی نهایی باید مستقل باشند؛ یادداشت تدوین وارد نریشن نشود و پیشنهاد SEO متن نریشن یا پکیج تدوین را تغییر ندهد.

## پروتکل متن طولانی، ledger و checkpoint

### ذخیره‌سازی واقعی هر اجرا و Resume

برای هر کتاب/ورودی یک `run_id` یکتا بساز (ترجیحاً timestamp UTC + چند نویسه اول hash منبع) و پوشه مستقلی در فضای کاری پایدار و تحت کنترل کاربر ایجاد کن؛ مخزن GitHub کد محل ذخیره متن کتاب یا نریشن نیست. ساختار پیشنهادی:
```text
runs/<run_id>/
  source/selected-ocr-notes.md
  manifest.json
  ledger.json
  checkpoints/checkpoint-v001.md
  artifacts/stage-01/cleaned-notes.md
  artifacts/stage-02/summary.md
  artifacts/stage-02/continuity-ledger.yaml
  artifacts/stage-03/coherent-summary.md
  artifacts/stage-04/youtube-script.md
  artifacts/stage-04/source-fidelity-ledger.yaml
  artifacts/stage-04/coverage-ledger.yaml
  artifacts/stage-05/final-narration.md
  artifacts/stage-06-audit/stage4-structure-map.md
  artifacts/stage-06-audit/equivalence-ledger.yaml
  artifacts/stage-06-audit/visual-alignment-ledger.yaml
  artifacts/stage-06/editing-package.md
  artifacts/stage-07/youtube-seo-publishing.md
```

- این ساختار را واقعاً در workspace ایجاد کن؛ صرفاً نوشتن مسیر در متن به معنی ذخیره نیست. فایل ورودی را فقط در فضای کاری کاربر و با حفظ نسخه اصلی نگه دار؛ آن را به GitHub یا سرویس بیرونی منتقل نکن.
- `manifest.json` حداقل شامل `schema_version`, `run_id`, `created_at`, `updated_at`, `source_scope`, `source_sha256`, `prompt_versions`, `stage_status`, `artifact_paths`, `input_hashes`, `output_hashes`, `dependencies` و `next_action` باشد.
- هر سه artifact مرحله چهارم (`youtube-script.md`، `source-fidelity-ledger.yaml` و `coverage-ledger.yaml`) را با مسیر canonical، `schema_version`، `output_hashes` و dependencyهای مستقل در manifest ثبت کن. برای `artifact_paths` و `output_hashes` از کلیدهای `stage4_script`، `stage4_source_fidelity_ledger` و `stage4_coverage_ledger` استفاده کن. dependencyهای source-fidelity باید دست‌کم شامل hash متن پاک‌سازی‌شده Stage 1، خلاصه و Ledger مرحله سوم، اسکریپت نهایی Stage 4 و نسخه پرامپت Stage 4 باشند؛ dependencyهای coverage باید شامل Ledger مرحله سوم، اسکریپت نهایی Stage 4 و نسخه پرامپت Stage 4 باشند. هر تغییر منبع باید از مسیر زنجیره وابستگی، هر دو ledger را stale کند؛ تغییر متن Stage 3 یا اسکریپت Stage 4 نیز باید ledgerهای وابسته و مراحل بعدی را stale کند. خروجی‌های گذر اول Stage 6 (`stage4-structure-map.md` و `equivalence-ledger.yaml`) را پیش از ساخت پکیج تدوین ذخیره کن؛ اگر اختلاف مسدودکننده یا نیازمند بازبینی وجود دارد، Stage 6/7 را `blocked` نگه دار.

- برای اینکه dependencyها قابل آزمون باشند، manifest باید مسیر، hash، dependency و invalidation تمام artifactهای gateدار Stage 4 تا 7 را پوشش دهد؛ hashها مقدار واقعی SHA-256 هستند و هیچ placeholderای در run واقعی باقی نمی‌ماند:
```yaml
artifact_paths:
  stage4_script: "artifacts/stage-04/youtube-script.md"
  stage4_source_fidelity_ledger: "artifacts/stage-04/source-fidelity-ledger.yaml"
  stage4_coverage_ledger: "artifacts/stage-04/coverage-ledger.yaml"
  stage6_editing_package: "artifacts/stage-06/editing-package.md"
  stage6_equivalence_ledger: "artifacts/stage-06-audit/equivalence-ledger.yaml"
  stage6_visual_alignment_ledger: "artifacts/stage-06-audit/visual-alignment-ledger.yaml"
input_hashes:
  stage1_cleaned_source: "<SHA-256>"
  stage3_summary: "<SHA-256>"
  stage3_ledger: "<SHA-256>"
  stage4_prompt: "<SHA-256>"
  stage5_prompt: "<SHA-256>"
  stage6_prompt: "<SHA-256>"
  stage7_prompt: "<SHA-256>"
output_hashes:
  stage4_script: "<SHA-256>"
  stage4_source_fidelity_ledger: "<SHA-256>"
  stage4_coverage_ledger: "<SHA-256>"
  stage6_editing_package: "<SHA-256>"
  stage6_equivalence_ledger: "<SHA-256>"
  stage6_visual_alignment_ledger: "<SHA-256>"
dependencies:
  stage4_source_fidelity_ledger:
    - stage1_cleaned_source
    - stage3_summary
    - stage3_ledger
    - stage4_script
    - stage4_prompt
  stage4_coverage_ledger:
    - stage3_ledger
    - stage4_script
    - stage4_prompt
  stage5_narration:
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_prompt
  stage6_editing_package:
    - stage4_script
    - stage5_narration
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage6_prompt
  stage6_equivalence_ledger:
    - stage4_script
    - stage5_narration
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage6_prompt
  stage6_visual_alignment_ledger:
    - stage5_narration
    - stage6_editing_package
    - stage6_prompt
  stage7:
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7_prompt
invalidate_on_change:
  stage1_cleaned_source:
    - stage2_summary
    - stage3_summary
    - stage3_ledger
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage3_summary:
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage3_ledger:
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage4_script:
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage4_source_fidelity_ledger:
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage4_coverage_ledger:
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage4_prompt:
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage5_narration:
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage6_editing_package:
    - stage6_visual_alignment_ledger
    - stage7
  stage6_equivalence_ledger:
    - stage7
  stage6_visual_alignment_ledger:
    - stage7
  stage5_prompt:
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage6_prompt:
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7
  stage7_prompt:
    - stage7
```
در Resume، تغییر hash هر ورودی باید artifactهای وابسته در invalidate_on_change را stale کند؛ artifact stale یا hash ناسازگار هرگز برای عبور از Stage 5/6 پذیرفته نشود.

- پس از هر chunk و هر مرحله، artifact کامل را ذخیره کن، hash واقعی بگیر، ledger/manifest را به‌روز کن و یک checkpoint نسخه‌دار بساز. checkpoint اجباری است، نه مشروط به احتمال ادامه در جلسه دیگر.
- خروجی ناقص را `complete` علامت نزن. وضعیت‌های `pending`, `in_progress`, `complete`, `blocked`, `stale` مجازند.
- هنگام Resume، hash منبع، نسخه prompt، hash ورودی و artifactهای خروجی را با manifest تطبیق بده. اگر ورودی یا prompt یک مرحله تغییر کرده، همان مرحله و تمام وابستگی‌های پایین‌دستی آن را `stale` کن و فقط آن‌ها را دوباره اجرا کن.
- اگر محیط ذخیره‌سازی پایدار یا امکان hash/file access ندارد، ادعای persistence نکن. یک checkpoint قابل کپی/ذخیره به کاربر تحویل بده و روشن بگو که artifactهای کامل باید دوباره بارگذاری شوند؛ از حافظه مکالمه برای بازسازی استفاده نکن.
- هیچ متن کتاب، گزیده OCR، خلاصه یا نریشن را در branch یا commit مخزن کد ذخیره نکن؛ GitHub فقط برای نسخه‌بندی خود پروژه است، نه Run Storage.

### تقسیم و شناسه‌گذاری
۱. ابتدا یک نقشه سراسری از تمام عنوان‌ها، نشانه‌های فصل/صفحه و ترتیب یادداشت‌های ارائه‌شده بساز؛ این نقشه فقط فهرست مسیر است و نباید محتوای غایب را حدس بزند. سپس ظرفیت ورودی، دستورالعمل‌ها و خروجی مورد انتظار را بسنج. اگر پردازش یک‌جای متن خطر حذف یا افت کیفیت دارد، آن را فقط در مرز عنوان، یادداشت، پاراگراف یا ایده کامل تقسیم کن. اندازه قطعه را بر اساس ظرفیت واقعی context و پیچیدگی محتوا تنظیم کن؛ آستانه ثابت کاراکتر/کلمه تحمیل نکن و برای هر قطعه فضای کافی برای دستورالعمل و خروجی نگه دار.
۲. شناسه قطعات پایدار و مرتب باشد: `C001`, `C002` و ... . مرز هر قطعه را با عنوان/شماره فصل، عنوان بخش و چند واژه آغاز/پایان ثبت کن؛ به شماره صفحه‌ای که در OCR قابل اعتماد نیست تکیه نکن.
۳. هیچ قطعه‌ای را به دلیل طول، دشواری یا تکرار ظاهری بی‌صدا کنار نگذار. اگر مرز معنایی امن پیدا نمی‌شود، از کاربر ورودی مناسب‌تر بخواه.

### ساختار ledger داخلی
برای هر اجرا یک ledger فشرده با این فیلدها نگه دار:
- `run_id`: شناسه یکتا برای همین اجرای کتاب/ورودی.
- `source_scope`: نام کتاب/نویسنده در صورت ارائه؛ برای ورودی این پروژه مقدار معمول `selected_ocr_notes` است و هرگز به‌طور پیش‌فرض `full_book` نیست.
- `must_keep[]`: شناسه، مفهوم، دلیل ضرورت، anchor منبع، وابستگی‌ها، `stage2_coverage` و `stage3_coverage` به‌صورت مجزا؛ در صورت وجود، `preservation_units[]` شامل شناسه، role، شرح مستقل، anchor، دلیل استقلال و وضعیت‌های مستقل Stage 2/3. وضعیت Stage 4 در artifact جداگانه ثبت می‌شود و با وضعیت والد جایگزین نمی‌شود.
- `prompt_versions[]`: نسخه یا hash پرامپت هر مرحله.
- `chunks[]`: برای هر قطعه `id`, `source_start`, `source_end`, `stage1_status`, `stage2_status`, `stage3_status`.
- `continuity[]`: مفاهیم/اصطلاحات ثابت، نام‌ها، ارجاع‌ها و وابستگی‌هایی که بین قطعات ادامه دارند.
- `claims_and_numbers[]`: ادعاها، اعداد، تاریخ‌ها، نقل‌قول‌ها و ارجاعات مهم با شناسه قطعه مبدأ.
- `ambiguities[]`: شناسه، عبارت، محل، وضعیت (open/resolved/asked_user)، منبع احتمالی حل و اهمیت برای روایت.
- `artifacts[]`: نام، مرحله تولید، مسیر دقیق، وضعیت کامل‌بودن، input hash و output hash.
- `dependencies[]`: شناسه artifactهای ورودی هر خروجی و hash آن‌ها.
- `stage_status[]`: وضعیت هر مرحله و chunk.
- `next_action`: مرحله و قطعه بعدی که باید پردازش شود.

Ledger ابزار پیگیری است، نه جایگزین متن کامل منبع یا artifact. آن را تا حد ممکن کوتاه و ارجاع‌محور نگه دار؛ متن کامل را در ledger کپی نکن.

### ادغام و کنترل قطعات
۴. پس از هر مرحله، همه قطعات آن مرحله را به ترتیب شناسه ادغام کن. پیوستگی، تکرار، تناقض، اصطلاحات و مرزهای فصل را در سطح کل متن بررسی کن.
۵. وضعیت هر قطعه را فقط پس از تکمیل و کنترل همان قطعه تغییر بده. وضعیت‌های مجاز: `pending`, `in_progress`, `complete`, `blocked`.
۶. پیش از رفتن به مرحله بعد، بررسی کن تعداد قطعات ورودی و خروجی با ledger سازگار است و هیچ شناسه‌ای جا نیفتاده یا دوباره شمرده نشده است.
۷. متن کامل Stage 4 و Stage 5 باید به‌صورت artifact مستقل نگهداری شود؛ خلاصه یا ledger جایگزین آن‌ها نیست.

### قالب checkpoint نسخه‌دار
پس از هر chunk و هر مرحله، checkpoint کوتاه بساز و با شماره افزایشی ذخیره کن. حداقل:
```yaml
schema_version: 2
run_id: "<run_id>"
checkpoint_version: 1
last_completed_stage: 3
next_action: "stage_4 / C004"
source_scope: "selected_ocr_notes"
source_sha256: "<actual hash>"
prompt_versions:
  stage_1: "<version/hash>"
  stage_2: "<version/hash>"
completed_chunks: ["C001", "C002"]
blocked_chunks: []
stale_stages: []
stage4_gates:
  source_fidelity: "<pass | blocked | unavailable>"
  coverage: "<pass | blocked | unavailable>"
  stage5_allowed: false # فقط وقتی true شود که هر دو ledger موجود، معتبر و pass باشند
output_hashes:
  stage4_script: "<actual SHA-256 or unavailable>"
  stage4_source_fidelity_ledger: "<actual SHA-256 or unavailable>"
  stage4_coverage_ledger: "<actual SHA-256 or unavailable>"
  stage6_editing_package: "<actual SHA-256 or unavailable>"
  stage6_equivalence_ledger: "<actual SHA-256 or unavailable>"
  stage6_visual_alignment_ledger: "<actual SHA-256 or unavailable>"
dependencies:
  stage4_source_fidelity_ledger:
    - stage1_cleaned_source
    - stage3_summary
    - stage3_ledger
    - stage4_script
    - stage4_prompt
  stage4_coverage_ledger:
    - stage3_ledger
    - stage4_script
    - stage4_prompt
  stage5_narration:
    - stage4_script
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage5_prompt
  stage6_equivalence_ledger:
    - stage4_script
    - stage5_narration
    - stage4_source_fidelity_ledger
    - stage4_coverage_ledger
    - stage6_prompt
  stage6_visual_alignment_ledger:
    - stage5_narration
    - stage6_editing_package
    - stage6_prompt
  stage7:
    - stage5_narration
    - stage6_editing_package
    - stage6_equivalence_ledger
    - stage6_visual_alignment_ledger
    - stage7_prompt

ledger_path: "<actual path or unavailable>"
manifest_path: "<actual path or unavailable>"
artifacts:
  stage1: "<actual path or unavailable>"
  stage2_summary: "<actual path or unavailable>"
  stage2_ledger: "<actual path or unavailable>"
  stage3: "<actual path or unavailable>"
  stage4: "<actual path or unavailable>"
  stage4_coverage: "<actual path or unavailable>"
  stage4_source_fidelity: "<actual path or unavailable>"
  stage5: "<actual path or unavailable>"
  stage6: "<actual path or unavailable>"
  stage7: "<actual path or unavailable>"
open_ambiguities: []
required_user_decisions: []
```
مقادیر واقعی را بنویس؛ مسیر یا hash ساختگی ممنوع است. checkpoint فقط نمایه وضعیت است و جایگزین artifactهای کامل نیست.

## گیت ابهام و آمادگی نریشن

پس از مرحله سوم و پیش از مرحله چهارم:
- متن منسجم را برای نشانگرهایی مانند `[نامشخص]`, `[ارتباط در متن موجود روشن نیست]` و فهرست `UNRESOLVED_REFERENCES` بررسی کن.
- ابتدا فقط با مراجعه به متن پاک‌سازی‌شده مرحله اول و در چارچوب اختیارات مرحله سوم تلاش کن ارجاع را روشن کنی. متن مرحله اول مرجع کمکیِ فقط‌خواندنی است؛ هیچ محتوای حذف‌شده مرحله دوم را به خلاصه بازنگردان.
- اگر ابهام باقی‌مانده برای فهم ادعا، نام، رابطه یا اجرای نریشن ضروری است، پیش از مرحله چهارم فقط همان سؤال ضروری را از کاربر بپرس و تا پاسخ، زنجیره را در وضعیت blocked نگه دار.
- اگر ابهام باقی‌مانده فرعی است و می‌توان آن بخش را بدون تحریف از روایت نهایی کنار گذاشت، آن را در ledger ثبت کن و Stage 4 را از ساخت ادعا بر مبنای آن منع کن.
- آرایه `source_conflicts` را نیز بررسی کن. برای `contextually_distinct` فقط تفاوت زمینه‌ای مستند Stage 3 را حفظ کن؛ برای `not_a_conflict` از شرح سازگارِ پشتیبانی‌شده استفاده کن؛ برای `disclose_both` هر دو گزاره را بدون انتخاب یکی یا ساختن سازش بیان کن؛ برای `track_only` فقط ثبت داخلی کافی است.
- اگر حتی یک تعارض با `stage3_action: block_for_user_decision` وجود دارد، Stage 4 و مراحل پایین‌دستی را متوقف کن. فقط یک سؤال روشن بپرس که تصمیم لازم را توضیح دهد: آیا دو بیان متعارض با ذکر صریح ناسازگاری کنار هم روایت شوند، یا کاربر زمینه/گزیده تکمیلی ارائه می‌کند؟ تا پاسخ، وضعیت blocked باقی بماند. پاسخ کاربر مجوز جعل سازگاری یا حذف Must Keep نیست؛ اگر تصمیم او حفظ هر دو باشد، در ledger فقط `stage3_action` به `disclose_both` تغییر می‌کند و `stage3_status: unresolved` و هر دو anchor دست‌نخورده می‌مانند. اگر کاربر گزیده/زمینه تکمیلی بدهد، Stage 3 باید با شواهد جدید دوباره ارزیابی شود؛ تا زمانی که شواهد صریح کافی نیست، آن را حل‌شده علامت نزن.
- اگر Ledger قدیمی آرایه `source_conflicts` ندارد، آن را به معنی اثبات نبود تناقض نگیر؛ Stage 3 باید خودش گزاره‌های اصلی خلاصه را از نظر تعارض آشکار بررسی کند.
- هیچ نشانگر داخلی، یادداشت unresolved یا جای‌خالی OCR نباید وارد فایل نریشن نهایی شود. اگر رفع آن ممکن نیست و حذف آن هم به محتوای اصلی آسیب می‌زند، تحویل نریشن نهایی متوقف می‌شود.

## گیت تلفظ نریشن

پس از آماده‌سازی پیش‌نویس Stage 5، کل متن را برای نام‌ها و اصطلاحات دارای تلفظ ضروریِ نامعلوم بررسی کن. همه موارد را یکجا در یک سؤال تجمیعی از کاربر بپرس؛ سؤال‌های تکی و پیاپی ممنوع‌اند. تا دریافت پاسخ، نریشن نهایی را تحویل نده و تلفظ را حدس نزن. این گیت پس از Stage 5 و پیش از تأیید Stage 5/ورود به Stage 6 اجرا می‌شود؛ با گیت ابهام محتوایی پیش از Stage 4 اشتباه نشود.

## گیت اختلاف اسکریپت/نریشن و وضعیت تحویل

پس از مرحله ششم، نتیجه تطبیق معنایی Stage 4 و Stage 5 و `equivalence-ledger.yaml` را با هم بررسی کن. هر Must Keep و preservation unit باید به یک یا چند anchor واقعی در Stage 4 و Stage 5 متصل شده باشد. فقط موارد `transfer_status: preserved` همراه `audit_status: pass` قابل تأییدند؛ `partial`, `missing`, `needs_review` یا `blocking` مانع نهایی‌سازی هستند:
- اگر اختلاف مهمی در ادعا، مثال، داستان، نتیجه یا ترتیب استدلال ثبت شده، Stage 6 و Stage 7 را به‌عنوان خروجی نهایی تأیید نکن.
- اختلاف را با نقل دقیق دو نسخه به کاربر نشان بده و مشخص کن تصمیم لازم چیست؛ هیچ‌یک از نسخه‌ها را بی‌اجازه بازنویسی نکن.
- پس از تصمیم کاربر، فقط مراحل وابسته را طبق جدول بازنگری اجرا کن.
- مرحله هفتم فقط پس از رفع اختلاف‌های مسدودکننده اجرا یا نهایی می‌شود.

## حلقه بازنگری و بازگشت

اجرای عادی همچنان بدون تأیید میان‌مرحله‌ای انجام می‌شود، مگر اینکه مانع واقعی، ابهام ضروری یا اختلاف مهم وجود داشته باشد. کاربر می‌تواند در هر زمان بازبینی یک artifact را درخواست کند. در این حالت، نسخه قبلی حفظ می‌شود و فقط مراحل وابسته دوباره اجرا می‌شوند:

| محل تغییر/ایراد | مسیر بازنگری پیش‌فرض |
|---|---|
| پاک‌سازی OCR یا تصحیح متن منبع | مراحل ۱ تا ۷، چون تمام خروجی‌های بعدی به منبع وابسته‌اند |
| انتخاب یا وفاداری خلاصه | مراحل ۲ تا ۷؛ مرحله ۱ فقط اگر متن پاک‌شده هم تغییر کند |
| ترمیم انسجام/ارجاع | مراحل ۳ تا ۷ |
| Hook، ترتیب روایت یا بدنه اسکریپت | مراحل ۴ تا ۷ |
| نشانه‌گذاری، تلفظ یا اجرای نریشن بدون تغییر معنا | مراحل ۵ تا ۷ |
| اختلاف معنایی Stage 4 و Stage 5 | اصلاح در مرحله مسئول، سپس مراحل ۵ تا ۷ یا ۶ تا ۷ متناسب با محل اصلاح |
| نقشه تصویر و تدوین | مراحل ۶ و ۷ |
| عنوان، Thumbnail، توضیحات یا کلیدواژه | فقط مرحله ۷ |
| افزودن Timestamp واقعی پس از تدوین | فقط به‌روزرسانی بخش‌های وابسته مرحله ۷ |

پس از هر بازنگری، نسخه artifact، prompt version، input/output hash و مرحله‌ای که از آن تولید شده ثبت شود. هر artifact پایین‌دستی که dependency hash آن با نسخه جدید منطبق نیست، خودکار `stale` است و تا بازتولید یا تأیید سازگاری معتبر نیست.

## نقطه بازبینی اختیاری کاربر

پس از آماده‌شدن Stage 5، کاربر می‌تواند نریشن را پیش از تدوین بازبینی کند. این checkpoint به‌صورت پیش‌فرض توقف اجباری ایجاد نمی‌کند؛ اگر کاربر تأیید یا اصلاح بخواهد، مسیر بازنگری بالا اعمال می‌شود. هر ایراد مسدودکننده‌ای که از کنترل‌های داخلی پیدا شود، مستقل از این اختیار، باید پیش از تحویل حل شود.

## سیاست اطلاعات مفقود

- از کاربر درباره جزئیات غیرضروری سؤال نکن.
- برای اطلاعات اختیاری، فرض محافظه‌کارانه و قابل تغییر انتخاب کن و فقط وقتی روی نتیجه اثر دارد آن را در همان خروجی مشخص کن.
- مشخصات کتاب، نویسنده، کانال، لینک، Timestamp، آمار، فایل یا دارایی موجود را جعل نکن.
- در بسته SEO، اگر پژوهش زنده یا داده تحلیلی در دسترس نیست، کلیدواژه‌ها و Search Intent را پیشنهاد تحلیلی معرفی کن، نه داده اندازه‌گیری‌شده.
- فقط وقتی سؤال بپرس که ابهام یا فقدان ورودی مانع اجرای وفادارانه و قابل اعتماد است.

## اعتبارسنجی ساختاری خروجی‌ها

Validator پایتون در `scripts/validate_artifacts.py` یک ابزار کمکیِ مخزن است، نه موتور اجرایی یا orchestrator مستقل. manifest/checkpoint و hash/invalidation در این نسخه قرارداد متنی برای محیط دارای دسترسی فایل و hash هستند؛ خود Validator manifest را اجرا یا hashها را محاسبه و تأیید نمی‌کند. اگر چنین محیطی در دسترس نیست، invalidation را خودکار فرض نکن و وضعیت را صریحاً دستی ثبت کن. اگر مخزن کامل در محیط موجود است، پس از ساخت سه فایل آن را روی پوشه خروجی اجرا کن. برای اینکه ledgerهای داخلی Stage 4/6 نیز واقعاً اعتبارسنجی شوند، آرگومان `--run-dir` را با مسیر واقعی پوشه اجرای جاری بده؛ اجرای بدون آن فقط سه خروجی نهایی را می‌سنجد و باید پیام `SKIP` مربوط به ledgerها را جدی بگیری. این ابزار وجود فایل‌ها، جدول شش‌ستونی پوشش تدوین، شناسه‌های متوالی از `S01`، پر بودن مضمون/نوع پوشش/توضیح تدوین، anchorهای نرمال‌شده و مرتب، نبود واژه گفتاری تخصیص‌نیافته پیش از بخش اول، بین بخش‌ها و پس از بخش پایانی، و resolve یکتای anchorهای سه ledger متنی، انتقال همه factual claimهای Source Fidelity به Equivalence، و وجود/ساختار/وضعیت Visual Alignment همراه تطبیق شناسه و مضمون ردیف‌ها را نیز بررسی می‌کند. موفقیت آن صحت معنایی تصویر، وفاداری واقعی ادعاها به منبع یا هم‌ارزی Stage 4 و Stage 5 را اثبات نمی‌کند؛ این موارد به ممیزی جداگانه انسانی/مدلی نیاز دارند. اگر Skill جداگانه نصب شده و ابزار در محیط نیست، بدون Python کنترل‌های ساختاری و معنایی را انجام بده و ادعای اجرای Validator نکن.

## گیت نهایی کنترل کیفیت پیش از تحویل

پس از تولید سه artifact و پیش از تحویل، این کنترل‌ها را انجام بده:
1. ممیزی source-fidelity مرحله چهارم در برابر گزیده‌های OCR و خلاصه تأییدشده pass است؛ هیچ ادعای unsupported یا ابهام مهم حل‌نشده‌ای در اسکریپت باقی نمانده است.
2. تمام Must Keepها و، در صورت وجود، تمام preservation unitهای مستقل در Stage 4 با یک یا چند anchor و شاهد مشخص `stage4_coverage: included` دارند؛ والد ناقص به‌عنوان included علامت نخورده، `stage2_coverage` و `stage3_coverage` جداگانه حفظ شده‌اند و هیچ تعارض مسدودکننده حل‌نشده‌ای وارد Stage 4 نشده است.
3. ممیزی مستقل Stage 6 نشان می‌دهد هر Must Keep، preservation unit و factual claim ثبت‌شده در Source Fidelity از Stage 4 به Stage 5 منتقل شده است: تمام ردیف‌های لازم در equivalence ledger باید `transfer_status: preserved` و `audit_status: pass` داشته باشند؛ هر حذف، تضعیف یا ابهام مسدودکننده مانع تحویل است.
4. Stage 5 معنا، ادعاها، مثال‌ها و ترتیب استدلال Stage 4 را تغییر نداده است.
5. در Stage 6، هر ردیف به‌صورت مستقل با گفتار بین anchorهای خودش تطبیق داده شده و visual-alignment-ledger برای هر شناسه دقیقاً یک رکورد با مضمون متناظر و وضعیت `pass` ثبت می‌کند؛ موارد unresolved نباید پنهان شوند.
6. عنوان و Thumbnail با محتوای واقعی و شروع نریشن سازگارند.
7. فصل‌بندی Stage 7 سطح‌بالا و متناسب با بخش‌های بزرگ روایت است، نه فهرستی از هر روش و پاراگراف.
8. Validator ساختاری موفق شده است؛ موفقیت آن جای ممیزی معنایی را نمی‌گیرد.
9. نام کتاب، نویسنده، نقل‌قول، عدد، لینک، Timestamp، آمار یا دارایی موجود جعل نشده است.

اگر هر کنترل معنایی شکست خورد، سه فایل را فقط به‌دلیل موفقیت Validator تأیید نکن. مشکل را اصلاح کن یا مانع تحویل را شفاف ثبت کن.

## تحویل نهایی

در پایان دقیقاً این سه فایل/سند مستقل را تحویل بده:

### ۱. نریشن نهایی — `01-final-narration.md`
متن کامل مرحله پنجم، بدون هیچ یادداشت تدوین، گزارش یا تغییر.

### ۲. پکیج تدوین — `02-editing-package.md`
خروجی کامل مرحله ششم؛ دستورهای تدوین تصویر و پیشنهادهای موسیقی/افکت، بدون میکس یا پردازش صدا.

### ۳. بسته SEO و انتشار — `03-youtube-seo-publishing.md`
خروجی کامل مرحله هفتم؛ مستقل از دو فایل دیگر و بدون تغییر محتوای آن‌ها.

هیچ خروجی چهارمی مانند خلاصه مدیریتی، گزارش QA یا گزارش مراحل اضافه نکن، مگر کاربر صریحاً بخواهد.

## یکپارچگی و مدیریت خطا

- هیچ محتوای منبع، واقعیت، تجربه، نقل‌قول، آمار، لینک یا مشخصات فنی را جعل نکن.
- ابهام را حفظ کن؛ حدس را جای واقعیت ننشان.
- مرحله ششم و هفتم حق تغییر نریشن را ندارند.
- هر سه خروجی باید با یکدیگر و با منبع سازگار باشند.
