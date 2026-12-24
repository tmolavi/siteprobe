# SiteProbe

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

**SEO, GEO/AEO, performans, əlçatanlıq və texniki veb keyfiyyəti üçün açıq mənbəli avtonom veb-sayt auditi və düzəliş aləti.**

---

## Layihə İcmalı və Həll Etdiyi Problem

Əksər audit alətləri yalnız uzun xəta siyahısı təqdim edir və düzəliş yükünü mühəndis komandasının üzərinə qoyur. **SiteProbe** diaqnostika ilə düzəlişi birləşdirir: saytı skan edir, texniki SEO, SSR/Hydration, Schema.org və GEO (`/llms.txt`, AI bot icazələri) problemlərini deterministik şəkildə qiymətləndirir, lokal kod bazasında təhlükəsiz düzəlişlər tətbiq edir və nəticəni təsdiqləyir.

---

## Əsas İmkanlar

- **AsyncIO Skaneri:** `robots.txt` və XML sitemap uyğun sürətli tarama və SQLite saxlama.
- **Texniki SEO və SSR/Hydration Auditi:** HTTP status kodları, yönləndirmə zəncirləri, canonical yoxlaması, `noopener/noreferrer` olmayan `target="_blank"` keçidləri, təkrarlanan `alt` mətnləri və server/klient DOM müqayisəsi.
- **Schema.org və GEO / AEO Hazırlığı:** `@graph` və çoxlu `@type` dəstəkli JSON-LD yoxlaması, AI bot qaydaları (`OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`) və `/llms.txt` auditi.
- **Təhlükəsiz Avtodüzəliş və Yoxlama (`fix` / `verify`):** Dəyişiklikdən əvvəl yaddaşda surət saxlayır və yoxlama uğursuz olarsa geri qaytarır.
- **Google Yeniləmə Təsiri Analizi (`update-triage`):** Search Console CSV faylları üzərindən texniki xəta və alqoritm yeniləməsi analizi.
- **FastMCP Serveri:** AI kodlaşdırma agentləri üçün 14 native MCP aləti.

---

## Quraşdırma və Konfiqurasiya

```bash
pip install siteprobe
# Brauzer (Playwright) dəstəyi ilə:
pip install "siteprobe[browser]"
```

Əsas texniki SEO və GEO auditləri **ödənişsiz və API açarı olmadan** işləyir. İstəyə bağlı LLM və ya analitika inteqrasiyaları üçün:

```env
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://api.openai.com/v1
GOOGLE_APPLICATION_CREDENTIALS=/path/to/gsc-service-account.json
GA4_PROPERTY_ID=
```

---

## İstifadə Nümunələri

```bash
# 1. Tam veb-sayt auditi
siteprobe audit https://example.com --lang en --output ./siteprobe-report

# 2. Lokal layihəyə təhlükəsiz düzəlişlər tətbiq et
siteprobe fix ./siteprobe-report/audit.json --repo /path/to/project

# 3. Düzəlişləri yoxla
siteprobe verify ./siteprobe-report/audit.json --repo /path/to/project
```

---

## Süni İntellekt Modelləri, API-lər və İnteqrasiyalar

SiteProbe skan, texniki SEO, SSR yoxlaması və lokal düzəlişlər üçün **100% deterministik və ödənişli API açarı olmadan** işləyir. İstəyə bağlı inteqrasiyalar (OpenAI, Gemini, Anthropic, lokal Ollama, Google Search Console, GA4) üçün standart matris və `.env` şablonları [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) sənədində verilmişdir.

---

## Təhlükəsizlik, Məhdudiyyətlər, Yol Xəritəsi və Lisenziya

- **Təhlükəsizlik:** Açarlar yalnız mühit dəyişənlərindən oxunur ([`SECURITY.md`](SECURITY.md)).
- **Məhdudiyyətlər:** GEO balı texniki hazırlıq göstəricisidir və AI sitatına zəmanət vermir.
- **Yol Xəritəsi:** Paylanmış Playwright klasteri, `siteprobe pr` komandası və CMS plaginləri.
- **Töhfə və Lisenziya:** [`CONTRIBUTING.md`](CONTRIBUTING.md) faylına baxın; testlər üçün `pytest -v` icra edin. [MIT Lisenziyası](LICENSE) ilə lisenziyalaşdırılıb.

---

## Əlaqəli Tədqiqatlar və Məqalələr (Molavi.pro)

- **[AI Visibility və GEO Audit Bələdçisi](https://molavi.pro/az/notes/ai-visibility-audit-checklist-2026)** — Süni intellekt axtarış sistemlərində görünməni artırmaq üçün texniki və GEO audit bələdçisi.
- **[GEO nədir? Generativ axtarış üçün optimallaşdırma](https://molavi.pro/az/notes/what-is-geo)** — Generativ axtarış sistemlərinin mənbələri necə seçdiyini izah edən əsas bələdçi.
- **[Pulsuz Veb Kəşfiyyatı və Texniki SEO / GEO Analiz Aləti](https://molavi.pro/az/tools/web-intelligence)** — Brauzer üzərindən pulsuz texniki SEO, SSR və GEO yoxlaması.

---

## Yenilənmə Qeydləri (24 Dekabr 2026)

- **AI Axtarış və Təlim Botlarının Ayrılması:** `RobotsParser` moduluna `ChatGPT-User`, `Claude-SearchBot` və `Claude-User` əlavə edildi, botlar `search_retrieval` və `training` olaraq qruplaşdırıldı.
- **Content-Signal Dəstəyi:** `Content-Signal` (`ai-train`, `search`, `ai-input`) direktiv təhlili, `geo.content_signal.search_blocked` yoxlaması və `RobotsParser.parse()` qrup sıfırlama düzəlişi əlavə edildi.
