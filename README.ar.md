<div dir="rtl" align="right">

# SiteProbe

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

**أداة مفتوحة المصدر ومستقلة لتدقيق المواقع الإلكترونية وإصلاحها تقنياً في مجالات SEO وGEO/AEO والأداء وإمكانية الوصول.**

---

## نظرة عامة والمشكلة التي يعالجها المشروع

تكتفي معظم أدوات التدقيق بإصدار قوائم طويلة من الأخطاء وتترك عبء الإصلاح على فريق الهندسة. يربط **SiteProbe** بين التشخيص والإصلاح: يقوم بالزحف إلى الموقع وتقييم السيو التقني وSSR/Hydration وSchema.org وجاهزية GEO (`/llms.txt` وصلاحيات زواحف الذكاء الاصطناعي) بدرجات حتمية واضحة، ثم يطبّق إصلاحات آمنة وقابلة للتراجع على الشيفرة المحلية ويتحقق من نجاحها.

---

## المزايا الرئيسية

- **زاحف AsyncIO:** طابور ذكي متوافق مع `robots.txt` وخرائط الموقع مع تخزين SQLite.
- **تدقيق السيو التقني وSSR/Hydration:** فحص رموز HTTP، وسلاسل إعادة التوجيه، والروابط القانونية، وروابط `target="_blank"` المفتقرة لـ `noopener/noreferrer`، وتكرار نصوص `alt`، ومقارنة مخرجات الخادم مع DOM العميل.
- **التحقق من Schema.org وجاهزية GEO / AEO:** فحص JSON-LD (بما في ذلك هياكل `@graph` وتعدد `@type`) وتوجيهات زواحف الذكاء الاصطناعي (`OAI-SearchBot` و`PerplexityBot` و`ClaudeBot`) وملف `/llms.txt`.
- **محرك الإصلاح الآمن والتحقق (`fix` / `verify`):** إنشاء لقطة احتياطية في الذاكرة قبل تعديل الملفات والتراجع التلقائي عند فشل التحقق.
- **تحليل تأثير تحديثات Google (`update-triage`):** تحليل ملفات CSV الخاصة بـ Search Console دون أي بيانات وهمية.
- **خادم FastMCP:** توفير 14 أداة مدمجة لوكلاء البرمجة بالذكاء الاصطناعي.

---

## التثبيت والإعداد

```bash
pip install siteprobe
# أو مع دعم المتصفح (Playwright):
pip install "siteprobe[browser]"
```

تعمل عمليات التدقيق التقني وGEO الأساسية **بشكل مجاني تماماً ودون الحاجة إلى أي مفتاح API مدفوع**. يمكن تفعيل التكاملات الاختيارية عبر متغيرات البيئة:

```env
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://api.openai.com/v1
GOOGLE_APPLICATION_CREDENTIALS=/path/to/gsc-service-account.json
GA4_PROPERTY_ID=
```

---

## أمثلة الاستخدام

```bash
# 1. تشغيل تدقيق شامل للموقع
siteprobe audit https://example.com --lang en --output ./siteprobe-report

# 2. تطبيق الإصلاحات الآمنة على المشروع المحلي
siteprobe fix ./siteprobe-report/audit.json --repo /path/to/project

# 3. التحقق من الإصلاحات
siteprobe verify ./siteprobe-report/audit.json --repo /path/to/project
```

---

## نماذج الذكاء الاصطناعي وواجهات API والتكاملات

يعمل SiteProbe **بشكل حتمي 100% دون الحاجة إلى مفاتيح مدفوعة** في الزحف والسيو التقني وفحص SSR والإصلاح المحلي. وللتكاملات الاختيارية (OpenAI أو Gemini أو Anthropic أو Ollama المحلي أو Google Search Console وGA4)، راجع الدليل القياسي الكامل في [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md).

---

## الأمان والقيود وخارطة الطريق والترخيص

- **الأمان:** تُقرأ المفاتيح حصرياً من متغيرات البيئة (انظر [`SECURITY.md`](SECURITY.md)).
- **القيود:** تمثل درجة GEO مؤشر جاهزية تقنية ولا تضمن الظهور أو الاستشهاد في محركات الذكاء الاصطناعي.
- **خارطة الطريق:** عنقود Playwright موزع، وأمر `siteprobe pr`، وإضافات CMS أصلية.
- **المساهمة والترخيص:** راجع [`CONTRIBUTING.md`](CONTRIBUTING.md) وشغّل الاختبارات عبر `pytest -v`. مرخّص بموجب [رخصة MIT](LICENSE).

---

## أبحاث ومقالات ذات صلة على Molavi.pro

- **[دليل تدقيق الظهور في الذكاء الاصطناعي (GEO)](https://molavi.pro/ar/notes/ai-visibility-audit-checklist-2026)** — قائمة تدقيق عملية لتحسين الظهور التقني وGEO في محركات الإجابة بالذكاء الاصطناعي.
- **[ما هو GEO؟ تحسين الظهور في المحركات التوليدية](https://molavi.pro/ar/notes/what-is-geo)** — دليل تأسيسي حول آلية استرجاع المصادر والاستشهاد بها في محركات البحث التوليدية.
- **[أداة مجانية لذكاء الويب وتحليل السيو وGEO](https://molavi.pro/ar/tools/web-intelligence)** — أداة تحليل مجانية عبر المتصفح لفحص السيو التقني وحالة SSR وجاهزية GEO.

</div>

---

## سجل التحديثات (24 ديسمبر 2026)

- **فصل روبوتات البحث عن روبوتات التدريب:** إضافة `ChatGPT-User` و`Claude-SearchBot` و`Claude-User` إلى `RobotsParser` مع تصنيفها إلى `search_retrieval` و`training`.
- **دعم Content-Signal:** إضافة تحليل توجيهات `Content-Signal` (`ai-train` و`search` و`ai-input`) وفحص `geo.content_signal.search_blocked` مع إصلاح إعادة ضبط مجموعات `User-agent`.
