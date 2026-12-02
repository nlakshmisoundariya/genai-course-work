# MapleTrust Financial — GenAI & Banking Microservices Platform

A production-oriented Python backend and GenAI engineering project for **MapleTrust Financial**, demonstrating PII compliance guardrails, deterministic credit underwriting, resilient synchronous/asynchronous REST microservices, and multi-provider LLM latency/throughput benchmarking.

## System Architecture

```text
Customer Input ─► clean_text.py (PII Redaction & Normalization)
                       │
                       ├─► loan_rules.py ─► head_office_client.py / async_branch.py ─► branch_api.py (FastAPI)
                       │
                       └─► bank_chat.py ─► providers.py (Groq / Gemini / OpenRouter / Ollama) ─► measure.py
```

---

## Core Engineering Modules

### 1. Data Privacy & Credit Underwriting Engine

| Module | Engineering Responsibility |
| :--- | :--- |
| `clean_text.py` | Enforces pre-LLM data hygiene by normalizing whitespace and redacting sensitive government IDs (masking all but the last 4 characters) prior to external API transmission. |
| `loan_rules.py` | Implements deterministic retail credit eligibility rules using strongly-typed dataclasses, default thresholds, and custom domain exceptions. |

### 2. Resilient Microservices & Inter-Service Communication

| Module | Engineering Responsibility |
| :--- | :--- |
| `head_office_client.py` | Synchronous `httpx` treasury client handling cross-border FX rate lookups, JSON loan payload submissions, explicit `401`/`404` fault handling, and exponential/polite retry logic on `429` rate limits. |
| `async_branch.py` | Validates high-volume loan batches via **Pydantic** (`BaseModel`) and executes concurrent head-office API requests using `asyncio` and `httpx.AsyncClient`. |
| `branch_api.py` | **FastAPI** branch microservice exposing `/health` probes and retail banking endpoints backed by Pydantic validation schemas and multi-currency FX conversion. |
| `branch_api_notes.md` | Technical design notes covering RESTful contracts, HTTP status semantics, and service-to-service communication. |
| `How_APIs_TALK.png` | Sequence diagram mapping request/response lifecycles across branch and head-office services. |

### 3. Conversational Banking AI & LLM Evaluation Harness

| Module | Engineering Responsibility |
| :--- | :--- |
| `providers.py` | Unified OpenAI-compatible abstraction layer routing across **Groq** (`gpt-oss-20b`, `gpt-oss-120b`), **Gemini** (`gemini-3-flash-preview`), **OpenRouter**, and local **Ollama** (`llama3.2:3b`). |
| `bank_chat.py` | Stateful retail-banking assistant featuring domain-scope guardrails and real-time token + unit-cost telemetry. |
| `bank_chat_SPEC.md` | Prompt specification defining assistant persona, compliance boundaries, and refusal behavior. |
| `measure.py` | Automated benchmarking harness evaluating 5 LLM backends across standardized retail-banking tasks (account advisory, EMI amortization math, KYC onboarding, fraud response, and localization), logging end-to-end latency (`seconds`), generation speed (`tokens_per_s`), and token usage. |
| `results.csv` | Empirical evaluation dataset comparing inference speed, throughput, and response quality across cloud and local deployments. |

### 4. Data Analytics

| Directory | Engineering Responsibility |
| :--- | :--- |
| `Pandas/` | Tabular financial data manipulation, aggregation, and reporting workflows built with Pandas. |

---

## Empirical LLM Benchmark Findings (`results.csv`)
* **Sub-2.5s Real-Time SLA:** Groq (`groq-small` & `groq-large`) achieved **0.56s–2.28s** end-to-end latency and peaked at **607 tokens/sec**, making it ideal for live customer chat.
* **Zero-Cost Air-Gapped Baseline:** Local Ollama (`llama3.2:3b`) maintained a predictable **9–11 tokens/sec** with zero external data egress—suitable for strict data-residency workloads.
* **High-Latency Cloud Tiers:** `gemini-3-flash-preview` (20s–45s) and OpenRouter free tier (up to 150s) exhibited significant tail latency on multi-step financial calculations, highlighting the need for model routing based on latency SLAs.
