# SiteProbe

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

**SEO, GEO/AEO, performans, erişilebilirlik ve teknik web kalitesi için açık kaynaklı otonom web sitesi denetleyici ve düzeltici.**

---

## Proje Özeti ve Çözdüğü Sorun

Çoğu SEO denetim aracı yalnızca uzun hata listeleri üretir ve düzeltme yükünü mühendislik ekibine bırakır. **SiteProbe** tanı ile düzeltmeyi birleştirir: siteyi tarar, teknik SEO, SSR/Hydration, Schema.org ve GEO (`/llms.txt`, yapay zeka bot izinleri) sorunlarını deterministik olarak puanlar, yerel kod tabanında güvenli ve geri alınabilir düzeltmeler uygular ve sonuçları doğrular.

---

## Temel Özellikler

- **AsyncIO Tarayıcı:** `robots.txt` ve XML site haritası uyumlu hızlı tarama ve SQLite depolama.
- **Teknik SEO ve SSR/Hydration Denetimi:** HTTP durum kodları, yönlendirme zincirleri, canonical kontrolleri, `noopener/noreferrer` eksik `target="_blank"` bağlantıları, yinelenen `alt` metinleri ve sunucu/istemci DOM karşılaştırması.
- **Schema.org ve GEO / AEO Hazırlık Kontrolü:** `@graph` ve çoklu `@type` destekli JSON-LD doğrulaması, AI bot yönergeleri (`OAI-SearchBot`, `PerplexityBot`, `ClaudeBot`) ve `/llms.txt` denetimi.
- **Güvenli Otomatik Düzeltme ve Doğrulama (`fix` / `verify`):** Değişiklik öncesi bellek içi anlık görüntü alır ve doğrulama başarısız olursa otomatik geri alır.
- **Google Güncelleme Etki Triyajı (`update-triage`):** Search Console CSV verileriyle teknik sorun ve algoritma güncellemesi analizi.
- **FastMCP Sunucusu:** Yapay zeka kodlama ajanları için 14 yerel MCP aracı.

---

## Kurulum ve Yapılandırma

```bash
pip install siteprobe
# Opsiyonel tarayıcı (Playwright) desteği ile:
pip install "siteprobe[browser]"
```

Temel teknik SEO ve GEO denetimleri **ücretsiz ve API anahtarı gerektirmeden** çalışır. İsteğe bağlı LLM veya analitik entegrasyonları için `.env` değişkenlerini tanımlayabilirsiniz:

```env
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://api.openai.com/v1
GOOGLE_APPLICATION_CREDENTIALS=/path/to/gsc-service-account.json
GA4_PROPERTY_ID=
```

---

## Kullanım Örnekleri

```bash
# 1. Kapsamlı web sitesi denetimi çalıştır
siteprobe audit https://example.com --lang tr --output ./siteprobe-report

# 2. Yerel projeye güvenli düzeltmeleri uygula
siteprobe fix ./siteprobe-report/audit.json --repo /path/to/project

# 3. Düzeltmeleri doğrula
siteprobe verify ./siteprobe-report/audit.json --repo /path/to/project

# 4. Search Console güncelleme triyajı
siteprobe update-triage --csv examples/update-impact/sample-input.csv
```

---

## Yapay Zeka Modelleri, API'ler ve Entegrasyonlar

SiteProbe tarama, teknik SEO, SSR/hydration denetimi ve yerel kod düzeltmeleri için **%100 deterministik olarak ve ücretli API anahtarı olmadan** çalışır. İsteğe bağlı eklentiler:
- **Anlamsal LLM Analizi (Opsiyonel):** OpenAI (`gpt-4o-mini`), Google (`gemini-2.5-flash`), Anthropic (`claude-sonnet-4-5`) veya yerel Ollama gibi OpenAI uyumlu sağlayıcılar.
- **Analitik API'ler (Opsiyonel):** Kullanıcı kimlik bilgileriyle Google Search Console ve GA4 (hiçbir zaman sahte veri üretilmez).

Tüm sağlayıcı matrisi ve yapılandırma standartları için [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) belgesine bakın.

---

## Güvenlik, Sınırlamalar, Yol Haritası ve Lisans

- **Güvenlik:** Kimlik bilgileri yalnızca ortam değişkenlerinden okunur ([`SECURITY.md`](SECURITY.md)).
- **Sınırlamalar:** GEO puanı teknik hazırlık ölçütüdür; yapay zeka atıf garantisi vermez.
- **Yol Haritası:** Dağıtık Playwright kümesi, `siteprobe pr` komutu ve WordPress/Shopify eklentileri.
- **Katkı ve Lisans:** Katkılar için [`CONTRIBUTING.md`](CONTRIBUTING.md) dosyasını inceleyin; testler için `pytest -v` çalıştırın. [MIT Lisansı](LICENSE) altında sunulmaktadır.

---

## İlgili Araştırmalar ve Makaleler (Molavi.pro)

- **[Google AI Görünürlüğü ve AI Visibility Denetim Rehberi](https://molavi.pro/tr/notes/ai-visibility-audit-checklist-2026)** — Yapay zeka arama motorlarında marka görünürlüğünü artırmak için pratik teknik ve GEO denetim rehberi.
- **[GEO Nedir? Üretken Motor Optimizasyonu](https://molavi.pro/tr/notes/what-is-geo)** — Üretken arama sistemlerinin kaynakları nasıl seçtiğini ve alıntıladığını açıklayan temel rehber.
- **[Ücretsiz Web İstihbaratı ve Teknik SEO / GEO Analiz Aracı](https://molavi.pro/tr/tools/web-intelligence)** — Tarayıcı üzerinden anlık teknik SEO, SSR ve GEO kontrolü.

---

## Güncelleme Notları (24 Aralık 2026)

- **Yapay Zeka Arama ve Eğitim Botu Ayrımı:** `RobotsParser` modülüne `ChatGPT-User`, `Claude-SearchBot` ve `Claude-User` eklendi; botlar `search_retrieval` ve `training` olarak ayrıştırıldı.
- **Content-Signal Desteği:** `Content-Signal` (`ai-train`, `search`, `ai-input`) yönerge ayrıştırması, `geo.content_signal.search_blocked` denetimi ve `RobotsParser.parse()` grup sıfırlama düzeltmesi eklendi.
