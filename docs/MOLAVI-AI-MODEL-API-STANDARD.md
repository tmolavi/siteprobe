# Molavi Public Ecosystem — AI Models & API Standard

**Version:** 1.0.0  
**Scope:** All public open-source repositories in the [Molavi GitHub Ecosystem](https://github.com/tmolavi)  
**Design Principle:** Provider-agnostic, independently usable, zero private-service dependencies, and local/free-first where deterministic or open-weights alternatives suffice.

---

## 1. Purpose & Boundary Policy

This standard defines recommended AI models, external APIs, provider evaluations, and integration patterns for public Molavi repositories across **SEO**, **GEO (Generative Engine Optimization)**, **AEO (Answer Engine Optimization)**, **AI Search Visibility**, **Web & News Intelligence**, **Content Automation**, and **MCP / Agent Tooling**.

### Mandatory Public Repository Rules
1. **No Private Dependencies:** Every public repository must run standalone using standard open APIs, user-supplied credentials, or local/free fallbacks.
2. **Provider Independence:** Core business logic must never hardcode a single vendor SDK or model string; all providers must be swappable via configuration and environment variables.
3. **Zero Hardcoded Secrets:** All credentials are injected via `.env` / environment variables and never committed to source control.
4. **Deterministic First:** Tasks that can be solved deterministically (HTML parsing, Schema.org validation, robots/sitemap checks, keyword clustering heuristics, SSR vs. CSR diffing) must **not** require paid LLM calls.

---

## 2. Capability Matrix & Recommendations

> **Verification Note:** Model identifiers, endpoints, and capabilities below reflect documented provider offerings. Pricing, rate limits, and model availability change frequently—always verify against each provider's official pricing and API documentation before production deployment.

| # | Capability | Primary | Alternative | Budget / Free-Tier | Local / Zero-Cost Option |
|---|---|---|---|---|---|
| 1 | **General LLM** | OpenAI `gpt-4o` / `gpt-4.1` | Anthropic `claude-sonnet-4-5` | Google `gemini-2.5-flash` / DeepSeek `deepseek-chat` | Ollama (`qwen2.5:14b`, `llama3.1:8b`) |
| 2 | **Fast LLM** | Google `gemini-2.5-flash-lite` / `gemini-2.5-flash` | Groq (`llama-3.3-70b-versatile`) | Cerebras (`llama-3.3-70b`) / OpenAI `gpt-4o-mini` | Ollama (`qwen2.5:7b`, `llama3.2:3b`) |
| 3 | **Advanced LLM** | Anthropic `claude-opus-4-1` / `claude-sonnet-4-5` | OpenAI `o3` / `gpt-4.1` | Google `gemini-2.5-pro` / DeepSeek `deepseek-reasoner` | Ollama (`deepseek-r1:32b`, `qwen2.5:32b`) |
| 4 | **Embeddings** | OpenAI `text-embedding-3-large` | Google `text-embedding-004` / Cohere `embed-multilingual-v3.0` | OpenAI `text-embedding-3-small` / Jina `jina-embeddings-v3` | `BAAI/bge-m3` (via Ollama or `sentence-transformers`) |
| 5 | **Reranking** | Cohere `rerank-v3.5` | Jina `jina-reranker-v2-base-multilingual` | Voyage `rerank-2-lite` | `BAAI/bge-reranker-v2-m3` (local) |
| 6 | **Structured Output** | OpenAI (`response_format: json_schema`) | Google Gemini (`responseSchema`) | Anthropic (Tool Use / JSON) / Mistral (`json_object`) | Ollama (`format: "json"` + Pydantic validation) |
| 7 | **ASR (Speech-to-Text)** | OpenAI `whisper-1` / `gpt-4o-transcribe` | Deepgram `nova-3` | Groq (`whisper-large-v3-turbo`) | `faster-whisper` (`large-v3`) |
| 8 | **TTS (Text-to-Speech)** | OpenAI `gpt-4o-mini-tts` / `tts-1-hd` | ElevenLabs `eleven_multilingual_v2` | `edge-tts` (free, unofficial Microsoft Edge endpoint) | Piper TTS / Kokoro-82M (local) |
| 9 | **Translation** | Anthropic `claude-sonnet-4-5` / OpenAI `gpt-4o` | Google `gemini-2.5-flash` | DeepSeek `deepseek-chat` / Qwen `qwen-plus` | NLLB-200 / `qwen2.5:14b` via Ollama |
| 10 | **Image Generation** | Google Imagen 3 (`imagen-3.0-generate-002`) | OpenAI `gpt-image-1` | Black Forest Labs `FLUX.1 [schnell]` (via fal/Replicate) | ComfyUI + FLUX.1 / SDXL (local GPU) |
| 11 | **Search APIs** | Tavily Search API | Brave Search API / Exa.ai | Serper.dev (Google SERP) / SearXNG | Self-hosted SearXNG |
| 12 | **News APIs** | GDELT Project API (free, global) | NewsAPI.org / GNews API | Direct RSS / Atom + Sitemap News feeds | Local RSS/Atom aggregator (`feedparser`) |
| 13 | **Analytics APIs** | Google Search Console API + GA4 Data API | Plausible Stats API | Umami API / Matomo API | Local server-log / telemetry JSONL |
| 14 | **CMS APIs** | WordPress REST API (`/wp-json/wp/v2`) | Ghost Admin/Content API | Directus / Strapi REST & GraphQL | Static Markdown + Git / Hugo / Next.js MDX |

---

## 3. Detailed Capability Specifications

### 3.1 General LLM (Reasoning, Generation & Analysis)
- **Primary:** OpenAI (`gpt-4o` / `gpt-4.1`) — `https://api.openai.com/v1/chat/completions` ([Docs](https://platform.openai.com/docs))
- **Alternative:** Anthropic (`claude-sonnet-4-5`) — `https://api.anthropic.com/v1/messages` ([Docs](https://docs.anthropic.com))
- **Budget:** Google Gemini (`gemini-2.5-flash`) or DeepSeek (`deepseek-chat`) — `https://api.deepseek.com/v1/chat/completions`
- **Languages:** Strong EN, FA, TR, AZ, AR support on OpenAI, Claude, and Gemini; DeepSeek and Qwen are strong in EN/ZH and solid in FA/AR/TR (verify AZ quality per task).
- **Context Window:** 128K–1M tokens depending on model (OpenAI `gpt-4.1` up to 1M; Gemini 2.5 up to 1M; Claude 200K).
- **Structured Output:** Native JSON Schema on OpenAI & Gemini; strict tool-use schema on Anthropic.

### 3.2 Fast LLM (Low-Latency & Economical Operations)
- **Primary:** Google `gemini-2.5-flash` / `gemini-2.5-flash-lite` — `https://generativelanguage.googleapis.com/v1beta` ([Docs](https://ai.google.dev/gemini-api/docs))
- **Alternative:** Groq (`llama-3.3-70b-versatile`) — `https://api.groq.com/openai/v1/chat/completions` ([Docs](https://console.groq.com/docs))
- **Budget:** Cerebras (`llama-3.3-70b`) — `https://api.cerebras.ai/v1/chat/completions` ([Docs](https://inference-docs.cerebras.ai)) or OpenAI `gpt-4o-mini`
- **Best For:** Classification, query fan-out, intent tagging, quick HTML/text summarization, CI fixtures.
- **Limitations:** Groq/Cerebras focus on open-weights models (Llama/Qwen/Mixtral), which have lower Persian/Azerbaijani nuance than frontier proprietary models.

### 3.3 Advanced LLM (Complex Analysis & Research)
- **Primary:** Anthropic `claude-opus-4-1` / `claude-sonnet-4-5`
- **Alternative:** OpenAI `o3` / `gpt-4.1`
- **Budget:** Google `gemini-2.5-pro` or DeepSeek `deepseek-reasoner`
- **Best For:** Multi-document synthesis, GEO benchmark evaluation, citation provenance verification, architectural auditing.

### 3.4 Embeddings (Semantic Search & Similarity)
- **Primary:** OpenAI `text-embedding-3-large` (3072 dims, reducible) — `https://api.openai.com/v1/embeddings`
- **Alternative:** Cohere `embed-multilingual-v3.0` (1024 dims, 100+ languages including FA/TR/AR) or Google `text-embedding-004`
- **Budget:** OpenAI `text-embedding-3-small` or Jina `jina-embeddings-v3`
- **Local:** `BAAI/bge-m3` (1024 dims, dense+sparse+multi-vector, strong multilingual EN/FA/TR/AR)

### 3.5 Reranking (Search Result Relevance)
- **Primary:** Cohere `rerank-v3.5` — `https://api.cohere.com/v2/rerank` ([Docs](https://docs.cohere.com/reference/rerank))
- **Alternative:** Jina `jina-reranker-v2-base-multilingual` — `https://api.jina.ai/v1/rerank`
- **Local:** `BAAI/bge-reranker-v2-m3`
- **Best For:** RAG chunk reranking in `mcp-geo-server`, `tm-second-brain`, and `answerpath-geo`.

### 3.6 Structured Output (Reliable JSON & Schema Validation)
- **Primary:** OpenAI Structured Outputs (`response_format: {"type": "json_schema", "json_schema": ...}`)
- **Alternative:** Google Gemini (`generationConfig.responseSchema` + `responseMimeType: "application/json"`)
- **Budget:** Anthropic forced `tool_choice` with JSON Schema input, or Mistral `response_format: {"type": "json_object"}` + client-side Pydantic/Zod validation.
- **Rule:** Always validate parsed JSON against a strict **Pydantic v2** (Python) or **Zod** (TypeScript) schema on the client, with automatic repair/retry on validation failure.

### 3.7 ASR (Speech-to-Text)
- **Primary:** OpenAI `gpt-4o-transcribe` / `whisper-1` — `https://api.openai.com/v1/audio/transcriptions`
- **Alternative:** Deepgram `nova-3` (real-time WebSocket & batch) — `https://api.deepgram.com/v1/listen`
- **Budget:** Groq `whisper-large-v3-turbo` (OpenAI-compatible `/audio/transcriptions`)
- **Local:** `faster-whisper` (`large-v3`)
- **Multilingual Note:** Verify Persian (`fa`) and Azerbaijani (`az`) accuracy per model; `whisper-large-v3` and `gpt-4o-transcribe` provide strong multilingual coverage.

### 3.8 TTS (Text-to-Speech)
- **Primary:** OpenAI `gpt-4o-mini-tts` / `tts-1-hd` — `https://api.openai.com/v1/audio/speech`
- **Alternative:** ElevenLabs `eleven_multilingual_v2` (high naturalness across 29+ languages)
- **Budget / Free:** `edge-tts` (Python CLI/async library; zero API key, supports `fa-IR`, `tr-TR`, `ar-SA`, `en-US`; note: unofficial consumer endpoint, not for strict SLA production).
- **Local:** Piper TTS / Kokoro-82M.

### 3.9 Translation (Multilingual Content: EN, FA, TR, AZ, AR)
- **Primary:** Anthropic `claude-sonnet-4-5` / OpenAI `gpt-4o` (best technical terminology & RTL/LTR markdown preservation)
- **Alternative:** Google `gemini-2.5-flash`
- **Budget:** DeepSeek `deepseek-chat` or Qwen `qwen-plus`
- **Rule:** Technical documentation (`README.*.md`) must preserve Markdown links, code blocks, CLI flags, and RTL directionality (`fa`, `ar`) without translating identifiers.

### 3.10 Image Generation (Editorial & Visual Assets)
- **Primary:** Google Imagen 3 (`imagen-3.0-generate-002`) via Gemini API
- **Alternative:** OpenAI `gpt-image-1` — `https://api.openai.com/v1/images/generations`
- **Budget:** `FLUX.1 [schnell]` via fal.ai or Replicate
- **Local:** ComfyUI + FLUX.1 / SDXL

### 3.11 Search APIs (Web Research & Source Discovery)
- **Primary:** Tavily Search API (`https://api.tavily.com/search`) — AI-agent-native clean snippets & citations
- **Alternative:** Brave Search API (`https://api.search.brave.com/res/v1/web/search`) or Exa.ai (`https://api.exa.ai/search`)
- **Budget:** Serper.dev (Google SERP JSON) or self-hosted **SearXNG** (zero API cost)

### 3.12 News APIs (News Discovery & Aggregation)
- **Primary:** GDELT Project 2.0 Doc API (`https://api.gdeltproject.org/api/v2/doc/doc`) — free, global, multilingual
- **Alternative:** NewsAPI.org (`https://newsapi.org/v2/everything`) or GNews API
- **Zero-Cost Standard:** Direct RSS 2.0 / Atom feeds + XML News Sitemaps via `feedparser` / `httpx` (used in `news-traffic-engine`, `ivna-app`, `geo-aeo-news-engine`).

### 3.13 Analytics APIs (Traffic & Search Performance)
- **Primary:** Google Search Console API (`webmasters/v3` / `searchconsole/v1`) + Google Analytics 4 Data API (`analyticsdata/v1beta`)
- **Alternative:** Plausible Analytics Stats API (`https://plausible.io/api/v1/stats/...`)
- **Self-Hosted:** Umami API / Matomo Reporting API

### 3.14 CMS APIs (Publishing & Content Synchronization)
- **Primary:** WordPress REST API (`/wp-json/wp/v2/posts`) with Application Passwords
- **Alternative:** Ghost Admin API (JWT) / Content API
- **Headless / Budget:** Directus / Strapi REST & GraphQL, or Git-backed Markdown/MDX

---

## 4. Provider Evaluation Summary

| Provider | OpenAI-Compatible? | Key Strengths | Key Limitations / Caveats | Docs & Pricing Reference |
|---|---|---|---|---|
| **OpenAI** | Native | Industry-standard JSON Schema, embeddings, ASR/TTS, wide SDK support | Higher cost on flagship reasoning (`o3`, `gpt-4o`) | [platform.openai.com/docs](https://platform.openai.com/docs) |
| **Google Gemini** | OpenAI-compat endpoint available | 1M context window, fast/economical Flash tier, strong search grounding | Regional availability & rate-limit tiers vary by billing tier | [ai.google.dev](https://ai.google.dev) |
| **Anthropic Claude** | Via adapter / LiteLLM | Top-tier long-context reasoning, coding, and nuanced multilingual prose | No native embeddings, ASR, or TTS; separate Messages API schema | [docs.anthropic.com](https://docs.anthropic.com) |
| **DeepSeek** | Yes (`/v1/chat/completions`) | Very cost-effective reasoning (`deepseek-reasoner`) and chat | Data residency/privacy considerations; no multimodal audio/image | [api-docs.deepseek.com](https://api-docs.deepseek.com) |
| **Qwen (DashScope)** | Yes (compatible-mode) | Strong multilingual & coding open/hosted models | Endpoint region (`intl` vs `cn`) must be configured explicitly | [alibabacloud.com/help/en/model-studio](https://www.alibabacloud.com/help/en/model-studio) |
| **Groq** | Yes (`/openai/v1`) | Ultra-low-latency LPU inference + fast `whisper-large-v3-turbo` | Limited to hosted open-weights models; strict TPM limits on free tier | [console.groq.com/docs](https://console.groq.com/docs) |
| **Cerebras** | Yes (`/v1`) | Extremely high token/s throughput for Llama/Qwen | Smaller model catalog; no embeddings/audio | [inference-docs.cerebras.ai](https://inference-docs.cerebras.ai) |
| **Mistral** | Yes (`/v1`) | European data residency, strong open-weights & `mistral-large` | Smaller ecosystem for audio/image | [docs.mistral.ai](https://docs.mistral.ai) |
| **OpenRouter** | Yes (`/api/v1`) | Single API key across 100+ models; easy fallback routing | Extra hop latency; per-provider privacy policies still apply | [openrouter.ai/docs](https://openrouter.ai/docs) |
| **AvalAI** | Yes (`/v1`) | Unified OpenAI-compatible gateway with regional payment & multi-model access | Third-party aggregator; verify SLA & model routing headers | [docs.avalai.ir](https://docs.avalai.ir) |
| **Ollama (Local)** | Yes (`/v1`) | 100% private, zero API cost, offline-capable | Requires local RAM/VRAM; slower on CPU-only hosts | [ollama.com](https://ollama.com) |

---

## 5. Standard Integration Architecture

Every public Molavi repository that integrates AI models or external APIs should implement the following 6-layer pattern:

1. **Configuration via Environment Variables:** Never hardcode endpoints or keys. Support `OPENAI_BASE_URL` / `LLM_BASE_URL` overrides so any OpenAI-compatible provider (OpenAI, Gemini, Groq, Cerebras, DeepSeek, OpenRouter, AvalAI, Ollama) works out of the box.
2. **Provider Adapter Interface:** Abstract `generate()`, `generate_structured(schema)`, and `embed()` behind a thin protocol/interface.
3. **Fallback Chain:** Configure an ordered list of `(provider, model)` pairs (e.g., `primary -> fallback -> local/deterministic`).
4. **Resilience (Retries, Timeouts & Rate Limits):** Use bounded timeouts (e.g., `30s` connect/read), exponential backoff with jitter on HTTP `429` / `503`, and clear error messages without leaking credentials.
5. **Schema Validation:** Validate all structured LLM outputs with **Pydantic v2** (Python) or **Zod** (TypeScript) before downstream use.
6. **Usage & Cost Telemetry:** Log `provider`, `model`, `prompt_tokens`, `completion_tokens`, `latency_ms`, and `estimated_cost_usd` locally (structured JSONL/logs) without sending telemetry to private servers.

### Standard `.env.example` Template

```ini
# --- Provider-Agnostic LLM Configuration ---
# Supported examples: openai | anthropic | gemini | deepseek | groq | cerebras | mistral | openrouter | avalai | ollama
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://api.openai.com/v1
LLM_TIMEOUT_SECONDS=30
LLM_MAX_RETRIES=3

# --- Optional Fallback Provider ---
LLM_FALLBACK_PROVIDER=ollama
LLM_FALLBACK_MODEL=qwen2.5:7b
LLM_FALLBACK_BASE_URL=http://localhost:11434/v1

# --- Optional Embeddings & Search ---
EMBEDDING_PROVIDER=openai
EMBEDDING_MODEL=text-embedding-3-small
SEARCH_API_PROVIDER=tavily
SEARCH_API_KEY=

# --- Optional Analytics (GSC / GA4) ---
GSC_CREDENTIALS_PATH=
GA4_PROPERTY_ID=
```

---

## 6. Privacy & Data Handling Guidelines

- **PII & Confidential Content:** Do not send customer PII, unpublished credentials, or private internal documents to third-party APIs without user consent and a zero-data-retention (ZDR) agreement.
- **Local-First Option:** Repositories handling sensitive site/enterprise data (`answerpath-geo`, `sage-audit`, `siteprobe`, `molavi-web-intelligence`, `tm-second-brain`) must support full operation in **deterministic** or **local Ollama** mode without external cloud calls.
- **Auditability:** For GEO/SEO benchmarks (`geo-scope`), always record the exact `provider`, `model_id`, `timestamp_utc`, and `temperature` alongside every observation for reproducibility.
