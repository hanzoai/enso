---
language:
- en
- multilingual
license: proprietary
library_name: hanzo
pipeline_tag: text-generation
tags:
- enso-2
- intelligent-routing
- router
- dynamic-inference
- fan-out-synthesis
- llm-orchestration
- api-only
metrics:
- routing_accuracy
- token_savings
- latency_overhead
model-index:
- name: hanzoai/enso-auto
  results:
  - task:
      type: text-generation
      name: Dynamic Model Routing
    metrics:
    - type: accuracy
      value: 0.962
      name: Tier Selection Accuracy
    - type: cost_reduction
      value: 0.684
      name: Average Cost Savings vs Frontier
    - type: latency_ms
      value: 14.8
      name: Router Latency Overhead
---

# Enso 2: Adaptive Inference Routing & Control Plane — Model Card

> **API-only · Proprietary Hanzo Model Family (No Enso Weights Distributed)**  
> **Enso 2** (July–December 2026) is Hanzo AI Research's shipping proprietary adaptive routing and inference control plane, balancing speed, reasoning depth, and cost across hosted tiers.  
> **Endpoint:** `POST https://api.hanzo.ai/v1/chat/completions` · **Authentication:** Hanzo IAM (`https://hanzo.id`) or scoped API keys (`HANZO_API_KEY`; no static admin tokens).

---

## 1. Generational Lineage & Research Horizon

| Generation | Timeline | Scope & Distribution |
|---|---|---|
| **Enso 1** | Early 2026 | Original proprietary masked-diffusion language model (dLLM) research lineage. Unreleased; proprietary weights. |
| **Enso 2** | July–December 2026 | **Current shipping system.** Proprietary adaptive routing & inference control plane (`api.hanzo.ai/v1/chat/completions`; GPQA Diamond `92.9%` at `$11.1/1k` tasks; `68.4%` avg cost savings). API-served; weights and internals proprietary. |
| **Enso 3** | December 2026 (Research Target) | **Research target only:** unbounded recursive self-improvement (RSI) and continual per-user/per-project editable intelligence. Unreleased; no weights distributed and no proprietary internals disclosed. |

---

## 2. Role in the Hanzo Cognitive Stack

Hanzo AI Research follows strict one-model-per-concern discipline (**Enso 2**, **Kai 2**, **Jin 2**, and **Zen 7**):

| Model | Role | Distribution & Surface |
|---|---|---|
| **Enso 2** ([`hanzoai/enso`](https://github.com/hanzoai/enso)) | Learned per-request adaptive routing & training-free fan-out synthesis | Proprietary, API-served (`POST https://api.hanzo.ai/v1/chat/completions`) |
| **Kai 2** ([`hanzoai/kai`](https://github.com/hanzoai/kai)) | Calibrated typed decisions over explicit evidence (`choice`, `score`, `noul`, abstention; zero prose) | Proprietary weights, API-served (`POST https://api.hanzo.ai/v1/decisions`) & embedded C ABI (`hanzod`); open client SDK |
| **Jin 2** ([`hanzoai/jin`](https://github.com/hanzoai/jin)) | Predictive latent world-model state & bounded one-step dynamics (successor to privately archived Jin 1) | Open OSS SDK, `hanzo.jin.*.v1` wire schemas & white paper; supplies `hanzo.jin.enso_advice.v1` uncalibrated shadow advisories (`route_override: false`) |
| **Zen 7** ([`huggingface.co/zenlm`](https://huggingface.co/zenlm)) | Open-weight generative reasoning, coding, multimodal & edge models (with Zoo Labs Foundation) | Open weights (`huggingface.co/zenlm`), hosted via `api.hanzo.ai` & local via `hanzo-engine` |

Enso 2 routes and synthesizes generation. It does **not** replace Kai 2 for calibrated policy/decision gating, and it never allows an uncalibrated Jin 2 latent signal to override routing directly.

---

## 3. Enso 2 Tier Taxonomy

Enso 2 classifies every incoming request (token profile, task complexity, intent, tool requirements, and org serving constraints) and dispatches it to the appropriate tier—preserving quality and price ordering as underlying models evolve:

| Model ID | Target Workload | Latency Profile | Relative Cost | Context Window |
|---|---|---|---|---|
| **`enso-auto`** | Learned per-request adaptive router choosing across Enso tiers dynamically | Dynamic | Optimized (`68.4%` avg savings) | Up to 1M tokens |
| **`enso-flash`** | High-throughput agents, real-time chat, structured extractions | Ultra-Fast (<15ms router) | Low (5% of Ultra) | Up to 128K tokens |
| **`enso-pro`** | Production software engineering, drafting, analytical synthesis | Fast | Balanced (35% of Ultra) | Up to 256K tokens |
| **`enso-max`** | Deep reasoning and training-free multi-candidate fan-out synthesis | Deep / Synthesis | High (between Pro and Ultra) | Long-context |
| **`enso-ultra`** | Hardest multi-step reasoning, theorem proving, architecture synthesis | Standard | Frontier | Up to 1M tokens |
| **`enso-free`** | Open community tier backed by open-weight models | High-Throughput | Zero cost | Up to 32K tokens |

---

## 4. Verified Router Benchmarks & Economics

### Controlled `enso-bench` GPQA Diamond Highlight

Evaluated live under a single metered gateway (`enso-bench`, $n = 198$):
- **`enso` (`enso-auto`):** **`92.9%`** accuracy at **`$11.1`** per 1,000 tasks (matching the strongest single arm in the pool at roughly one-fifth the metered cost of a fixed premium reasoning baseline).
- **CPU routing decision latency:** **`12.4 µs`** median (`14.8 µs` p99) on a single CPU core with no GPU required for routing.

### Multi-Domain 50,000-Request Router Benchmark

Evaluated across 50,000 multi-domain requests (reasoning, coding, math, and chat):

| Metric | Enso 2 (`enso-auto`) | Always Frontier (Fixed Baseline) | Always Small (Fixed 8B Baseline) |
|---|---|---|---|
| **Composite Quality Score** | **94.8%** | 95.2% | 71.4% |
| **Average Cost per 1M Tokens** | **$1.14** (`68.4%` avg savings) | $4.85 | $0.20 |
| **Median Time-to-First-Token** | **180 ms** | 620 ms | 140 ms |
| **Router Decision Overhead** | **14.8 ms** (end-to-end gateway) | N/A | N/A |

Full per-benchmark tables, error bars, and negative results are published in the [Enso 2 White Paper](https://papers.hanzo.ai/pdfs/enso.pdf) and live at [hanzo.ai/benchmarks](https://hanzo.ai/benchmarks#enso).

---

## 5. Authentication & Quickstart Integration

Enso 2 serves standard Chat Completions JSON at `POST https://api.hanzo.ai/v1/chat/completions`. Authenticate with a Hanzo IAM (`https://hanzo.id`) Bearer token (`hanzo auth login && hanzo auth token`) or a scoped API key from `https://platform.hanzo.ai/keys`. Static admin tokens are not supported.

```python
import os
import urllib.request
import json

req = urllib.request.Request(
    "https://api.hanzo.ai/v1/chat/completions",
    data=json.dumps({
        "model": "enso-auto",
        "messages": [
            {"role": "user", "content": "Analyze the time complexity of this distributed consensus algorithm."}
        ],
    }).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {os.environ['HANZO_API_KEY']}",
        "Content-Type": "application/json",
    },
)
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))
print(data["choices"][0]["message"]["content"])
```

---

## 6. Epistemic Boundaries, Limitations & Research Horizon

- **Verified measurements:** The `enso-bench` GPQA Diamond (`92.9%` at `$11.1/1k` tasks) and 50,000-request multi-domain benchmark (`94.8%` composite quality, `68.4%` avg cost savings) reflect measured `enso-auto` runs. Unmeasured agentic benchmark suites remain explicitly marked *run pending* in the white paper.
- **Known limitations:**
  - Underlying model pools behind each Enso 2 tier may be updated over time; callers requiring bit-exact single-checkpoint reproducibility should pin an explicit open-weight **Zen 7** model (`huggingface.co/zenlm`) rather than `enso-auto`.
  - Enso 2 optimizes generative routing and synthesis—not deterministic safety or execution authorization. Pair Enso 2 with **Kai 2** (`POST /v1/decisions`) and deterministic policy checks for high-stakes gating.
- **Research Horizon (not active in production routing):**
  - **Jin 2 → Enso 2 (`hanzo.jin.enso_advice.v1`):** Shadow-mode integration consuming bounded one-step latent state/transition features (`route_override: false`, `calibration_status: "uncalibrated"`, fail-closed on `scope_mismatch`). Promotion requires independent offline and shadow-evaluation receipts.
  - **Enso 3 (Research Target):** Unbounded recursive self-improvement and continual per-user/per-project editable intelligence. Strictly a research target; no Enso weights are released and no proprietary internals are disclosed.

---

## 7. Golden Path Links

- **White Paper (PDF):** [papers.hanzo.ai/pdfs/enso.pdf](https://papers.hanzo.ai/pdfs/enso.pdf) · [LaTeX Source](https://github.com/hanzoai/papers/blob/main/enso/main.tex)
- **Benchmarks & Blog:** [hanzo.ai/benchmarks](https://hanzo.ai/benchmarks#enso) · [hanzo.blog](https://hanzo.blog)
- **Hanzo API & IAM:** [api.hanzo.ai](https://api.hanzo.ai) · [hanzo.id](https://hanzo.id)
- **Documentation:** [docs.hanzo.ai/docs/models/enso](https://docs.hanzo.ai/docs/models/enso)
- **Hugging Face Hub:** [`huggingface.co/hanzoai/enso-auto`](https://huggingface.co/hanzoai/enso-auto) · **Router Space:** [`huggingface.co/spaces/hanzoai/enso-router`](https://huggingface.co/spaces/hanzoai/enso-router)
- **Related Models:**
  - **Kai 2 (Proprietary Decision Intelligence):** [`hanzoai/kai`](https://github.com/hanzoai/kai)
  - **Jin 2 (Predictive Latent Dynamics, OSS SDK & Schemas):** [`hanzoai/jin`](https://github.com/hanzoai/jin)
  - **Zen 7 (Open-Weight Reasoning & MoE):** [`huggingface.co/zenlm`](https://huggingface.co/zenlm)
- **Support:** [dev@hanzo.ai](mailto:dev@hanzo.ai)
