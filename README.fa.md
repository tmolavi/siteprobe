<div dir="rtl" align="right">

# SiteProbe

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

**ابزار متن‌باز و خودکار ممیزی و اصلاح وب‌سایت برای سئو تکنیکال، GEO، عملکرد، دسترس‌پذیری و کیفیت فنی وب.**

---

## معرفی پروژه و مسئله‌ای که حل می‌کند

بیشتر ابزارهای ممیزی وب‌سایت صرفاً یک فهرست طولانی از خطاها تولید می‌کنند و تمام بار اصلاح را بر دوش تیم مهندسی می‌گذارند. **SiteProbe** فاصله بین تشخیص و اصلاح را از بین می‌برد: وب‌سایت را خزش و ممیزی می‌کند، ریشه‌های فنی خطاها (از جمله مشکلات SSR/Hydration، برچسب‌های Canonical، Schema.org، فایل `robots.txt` و `/llms.txt`) را با امتیازدهی قطعی و شفاف مشخص می‌سازد و با دسترسی مجاز به مخزن کد محلی، اصلاحات ایمن و قابل بازگشت را اعمال و راستی‌آزمایی می‌کند.

---

## ویژگی‌های کلیدی

- **خزنده AsyncIO:** صف هوشمند، احترام به `robots.txt` و نقشه سایت، ذخیره‌سازی SQLite.
- **ممیزی سئو تکنیکال و SSR/Hydration:** بررسی کدهای وضعیت HTTP، زنجیره‌های ریدایرکت، تگ‌های Canonical، لینک‌های `target="_blank"` فاقد `noopener/noreferrer`، `alt` تکراری تصاویر و مقایسه خروجی سرور با DOM کلاینت.
- **بررسی Schema.org و آمادگی GEO / AEO:** اعتبارسنجی JSON-LD (شامل ساختارهای تو در توی `@graph` و `@type` چندگانه)، بررسی مجوز خزنده‌های هوش مصنوعی (`OAI-SearchBot`، `PerplexityBot`، `ClaudeBot`) و حضور `/llms.txt`.
- **موتور اصلاح ایمن و راستی‌آزمایی (`fix` / `verify`):** ایجاد اسنپ‌شات در حافظه پیش از تغییر فایل و بازگشت خودکار در صورت شکست راستی‌آزمایی.
- **تحلیل افت ترافیک در آپدیت‌های گوگل (`update-triage`):** تحلیل CSV سرچ کنسول بدون داده‌های جعلی یا شبیه‌سازی‌شده.
- **سرور MCP و مهارت ایجنتی:** ارائه ۱۴ ابزار بومی از طریق FastMCP برای اتصال به کلاینت‌های هوش مصنوعی.

---

## معماری و جریان کار

1. **ممیزی (`siteprobe audit`):** خزش و استخراج سیگنال‌های فنی، سئو، اسکیما، GEO و دسترس‌پذیری در قالب JSON، Markdown و داشبورد HTML.
2. **اصلاح (`siteprobe fix`):** اعمال تغییرات اتمیک و دسته‌بندی‌شده بر اساس ریسک روی مخزن کد محلی.
3. **راستی‌آزمایی (`siteprobe verify`):** مقایسه وضعیت قبل و بعد و ثبت وضعیت (`FIXED`، `IMPROVED`، `UNCHANGED`، `SKIPPED`).

---

## نصب و پیکربندی

```bash
pip install siteprobe
# یا همراه با پشتیبانی مرورگر headless:
pip install "siteprobe[browser]"
```

برای اجرای دستورات پایه و ممیزی فنی، نیازی به هیچ کلید API پولی نیست. در صورت نیاز به تحلیل معنایی یا اتصال به سرچ کنسول، متغیرهای محیطی زیر را تنظیم کنید:

```env
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://api.openai.com/v1
GOOGLE_APPLICATION_CREDENTIALS=/path/to/gsc-service-account.json
GA4_PROPERTY_ID=
```

---

## نمونه‌های استفاده

```bash
# ۱. اجرای ممیزی کامل وب‌سایت
siteprobe audit https://example.com --lang fa --output ./siteprobe-report

# ۲. اعمال اصلاحات ایمن روی کد محلی
siteprobe fix ./siteprobe-report/audit.json --repo /path/to/project

# ۳. راستی‌آزمایی اصلاحات
siteprobe verify ./siteprobe-report/audit.json --repo /path/to/project

# ۴. تحلیل افت ترافیک سرچ کنسول
siteprobe update-triage --csv examples/update-impact/sample-input.csv
```

---

## مدل‌های هوش مصنوعی، APIها و یکپارچه‌سازی‌ها

SiteProbe برای خزش، سئو تکنیکال، بررسی SSR، اعتبارسنجی Schema.org و اصلاحات محلی **کاملاً قطعی و بدون نیاز به کلید API پولی** کار می‌کند. در صورت فعال‌سازی ماژول‌های اختیاری:
- **استدلال زبانی (اختیاری):** سازگار با هر ارائه‌دهنده استاندارد OpenAI (مانند OpenAI `gpt-4o-mini`، Google `gemini-2.5-flash`، Anthropic `claude-sonnet-4-5` یا Ollama محلی).
- **APIهای تحلیل و جستجو (اختیاری):** Google Search Console و GA4 با کلیدهای کاربر (هرگز شبیه‌سازی نمی‌شوند).

برای مشاهده ماتریس کامل مدل‌ها، جایگزین‌ها و الگوی پیکربندی استاندارد، سند [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) را مطالعه کنید.

---

## امنیت و مدیریت کلیدها

- هیچ کلید یا توکنی در کد ذخیره نمی‌شود؛ تمام کلیدها از طریق متغیرهای محیطی خوانده می‌شوند.
- برای گزارش آسیب‌پذیری‌های امنیتی فایل [`SECURITY.md`](SECURITY.md) را بررسی کنید.

---

## محدودیت‌ها و نقشه راه

- **محدودیت‌ها:** امتیاز GEO یک شاخص آمادگی فنی است و تضمینی برای رتبه‌بندی یا ارجاع در موتورهای هوش مصنوعی نیست؛ داده‌های GSC/GA4 بدون اعتبارنامه کاربر نمایش داده نمی‌شوند.
- **نقشه راه:** خوشه توزیع‌شده Playwright، دستور `siteprobe pr` برای ساخت خودکار Pull Request و افزونه‌های CMS بومی.

---

## مشارکت و مجوز

مشارکت شما ارزشمند است؛ راهنمای [`CONTRIBUTING.md`](CONTRIBUTING.md) را مطالعه کرده و تست‌ها را با `pytest -v` اجرا کنید. این پروژه تحت مجوز [MIT](LICENSE) منتشر شده است.

---

## پژوهش‌ها و مقالات مرتبط در Molavi.pro

- **[چک‌لیست ممیزی دیده‌شدن در هوش مصنوعی و خدمات GEO](https://molavi.pro/fa/notes/ai-visibility-audit-checklist-2026)** — چک‌لیست عملی ممیزی فنی و GEO برای افزایش دیده‌شدن برند در موتورهای پاسخ هوش مصنوعی.
- **[GEO چیست؟ بهینه‌سازی موتور مولد](https://molavi.pro/fa/notes/what-is-geo)** — راهنمای جامع بهینه‌سازی برای موتورهای مولد و نحوه بازیابی و استناد به منابع.
- **[ابزار رایگان ممیزی سئو، سنجش رندر سرور (SSR) و هوش مصنوعی](https://molavi.pro/fa/tools/web-intelligence)** — ابزار آنلاین رایگان برای ممیزی سئو تکنیکال، وضعیت SSR و آمادگی GEO.

</div>

---

## گزارش به‌روزرسانی (۳ دی ۱۴۰۵ / 2026-12-24)

- **تفکیک ربات‌های جستجوی هوش مصنوعی از آموزش مدل:** ربات‌های `ChatGPT-User`، `Claude-SearchBot` و `Claude-User` به `RobotsParser` اضافه شدند تا بین دسترسی جستجو (`search_retrieval`) و آموزش (`training`) تفکیک دقیق انجام شود.
- **پشتیبانی از Content-Signal:** تحلیل دستورالعمل `Content-Signal` (`ai-train`، `search`، `ai-input`) و بررسی `geo.content_signal.search_blocked` به همراه اصلاح بازنشانی گروه‌های `User-agent` در `RobotsParser.parse()` اضافه شد.
