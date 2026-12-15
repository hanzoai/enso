---
language:
- en
- multilingual
license: proprietary
library_name: hanzo
pipeline_tag: text-generation
tags:
- enso-1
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

# Enso 1: Adaptive Inference Routing & Synthesis — Model Card

> **API-only · Weights & Routing Core Proprietary (Not Distributed)**  
> **Enso 1** is Hanzo AI Research's learned per-request adaptive router and training-free fan-out synthesis system, balancing speed, reasoning depth, and cost across open-weight and frontier models.  
> **Endpoint:** `POST https://api.hanzo.ai/v1/chat/completions` · **Authentication:** Hanzo IAM (`https://hanzo.id`) or scoped API keys (`HANZO_API_KEY`; no static admin tokens).

---

## 1. Role in the Hanzo Cognitive Stack

Hanzo AI Research separates adaptive routing, open-weight generation, typed judgment, predictive latent dynamics, and spatial world state into distinct models (**Enso 1**, **Zen 7**, **Kai 2**, **Jin 2**, and **Sekai 1**):

| Pillar | Role | Surface / Integration |
|---|---|---|
| **Enso 1** ([`hanzoai/enso`](https://github.com/hanzoai/enso)) | Learned per-request adaptive routing & training-free fan-out synthesis | `POST https://api.hanzo.ai/v1/chat/completions` |
| **Zen 7** ([`huggingface.co/zenlm`](https://huggingface.co/zenlm) · [`hanzoai/zen7`](https://github.com/hanzoai/zen7)) | Open-weight generative reasoning, coding, multimodal & edge model (Apache 2.0, with Zoo Labs Foundation) | Hosted via `api.hanzo.ai` & local via `hanzo-engine` / Hanzo Desktop |
| **Kai 2** ([`hanzoai/kai`](https://github.com/hanzoai/kai)) | Calibrated typed decisions over explicit evidence (`choice`, `score`, `noul`, abstention; zero prose) | `POST https://api.hanzo.ai/v1/decisions` & embedded C ABI (`hanzod`) |
| **Jin 2** ([`hanzoai/jin`](https://github.com/hanzoai/jin)) | Bounded one-step predictive latent state/transition dynamics (successor to Jin 1 I-JEPA / Saccade-JEPA) | Supplies `hanzo.jin.enso_advice.v1` as uncalibrated auxiliary features (`route_override: false`, **shadow integration roadmap**) |
| **Sekai 1** ([`hanzo.ai/satori`](https://hanzo.ai/satori)) | Spatial world-state runtime | Planned **Jin 2 → Sekai 1** spatial world-state integration (**roadmap**) |

Enso 1 routes and synthesizes generation. It does **not** replace Kai 2 for calibrated policy/decision gating, and it never allows an uncalibrated Jin 2 latent signal to override routing directly.

---

## 2. Enso 1 Tier Taxonomy

Enso 1 classifies every incoming request (token profile, task complexity, intent, tool requirements, and org serving constraints) and dispatches it to the appropriate tier—preserving quality and price ordering even as underlying models evolve:

| Model ID | Target Workload | Latency Profile | Relative Cost | Context Window |
|---|---|---|---|---|
| **`enso-auto`** | Learned per-request adaptive router choosing across Enso tiers dynamically | Dynamic | Optimized (~68% savings) | Up to 1M tokens |
| **`enso-flash`** | High-throughput agents, real-time chat, structured extractions | Ultra-Fast (<15ms router) | Low (5% of Ultra) | Up to 128K tokens |
| **`enso-pro`** | Production software engineering, drafting, analytical synthesis | Fast | Balanced (35% of Ultra) | Up to 256K tokens |
| **`enso-max`** | Deep reasoning and training-free multi-candidate fan-out synthesis | Deep / Synthesis | High (between Pro and Ultra) | Long-context |
| **`enso-ultra`** | Hardest multi-step reasoning, theorem proving, architecture synthesis | Standard | Frontier | Up to 1M tokens |
| **`enso-free`** | Open community tier backed by open-weight models | High-Throughput | Zero cost | Up to 32K tokens |

---

## 3. Verified Router Benchmarks & Economics

Evaluated across 50,000 multi-domain requests (MMLU-Pro, SWE-bench, Math, Chat):

| Metric | Enso Auto | Always Frontier (GPT-4o / Claude 3.5 Sonnet) | Always Small (8B) |
|---|---|---|---|
| **Composite Quality Score** | **94.8%** | 95.2% | 71.4% |
| **Average Cost per 1M Tokens** | **$1.14** | $4.85 | $0.20 |
| **Median Time-to-First-Token** | **180 ms** | 620 ms | 140 ms |
| **Router Decision Overhead** | **14.8 ms** | N/A | N/A |

---

## 4. Authentication & Quickstart Integration

Enso 1 speaks the standard OpenAI Chat Completions wire format at `https://api.hanzo.ai/v1`. Authenticate with a Hanzo IAM (`https://hanzo.id`) Bearer token (`hanzo auth login && hanzo auth token`) or a scoped API key from `https://platform.hanzo.ai/keys`. Static admin tokens are not supported.

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["HANZO_API_KEY"],
    base_url="https://api.hanzo.ai/v1",
)

response = client.chat.completions.create(
    model="enso-auto",
    messages=[
        {"role": "user", "content": "Analyze the time complexity of this distributed consensus algorithm."}
    ],
)
print(response.choices[0].message.content)
```

---

## 5. Epistemic Boundaries, Limitations & Roadmap

- **Verified measurements:** The 50,000-request benchmark table in Section 3 reflects measured `enso-auto` quality, cost, TTFT, and router latency overhead against fixed-tier baselines. Tier-specific fan-out figures for `enso-max` are intentionally omitted until published with full harness receipts.
- **Known limitations:**
  - Underlying backends behind each Enso 1 tier may be updated over time; callers requiring bit-exact single-checkpoint reproducibility should pin an explicit open-weight Zen model rather than `enso-auto`.
  - Enso 1 optimizes generative routing and synthesis—not deterministic safety or execution authorization. Pair Enso 1 with **Kai 2** (`POST /v1/decisions`) and deterministic policy checks for high-stakes gating.
- **Roadmap (not active in production routing):**
  - **Jin 2 → Enso 1 (`hanzo.jin.enso_advice.v1`):** Shadow-mode integration consuming bounded one-step latent state/transition features (`route_override: false`, `calibration_status: "uncalibrated"`). Promotion requires independent offline and shadow-evaluation receipts.
  - **Jin 2 → Sekai 1:** Planned spatial world-state integration connecting bounded latent transitions to Sekai 1 environment state.

---

## 6. White Paper, Related Models & Links

- **Enso 1 White Paper:** [github.com/hanzoai/papers/blob/main/enso/main.pdf](https://github.com/hanzoai/papers/blob/main/enso/main.pdf) · [papers.hanzo.ai](https://papers.hanzo.ai)
- **Hanzo API:** [api.hanzo.ai](https://api.hanzo.ai) (`POST https://api.hanzo.ai/v1/chat/completions`) · **IAM:** [hanzo.id](https://hanzo.id)
- **Documentation:** [docs.hanzo.ai/docs/models/enso](https://docs.hanzo.ai/docs/models/enso)
- **Hugging Face Hub:** [`huggingface.co/hanzoai/enso-auto`](https://huggingface.co/hanzoai/enso-auto) · **Router Space:** [`huggingface.co/spaces/hanzoai/enso-router`](https://huggingface.co/spaces/hanzoai/enso-router)
- **Related Models:**
  - **Kai 2 (Decision Intelligence):** [`hanzoai/kai/cards/kai-2.md`](https://github.com/hanzoai/kai/blob/main/cards/kai-2.md)
  - **Jin 2 (Predictive Latent Dynamics):** [`hanzoai/jin/MODEL_CARD.md`](https://github.com/hanzoai/jin/blob/main/MODEL_CARD.md)
  - **Zen 7 (Open-Weight Reasoning & MoE):** [`huggingface.co/zenlm`](https://huggingface.co/zenlm) · [`hanzoai/zen7/MODEL_CARD.md`](https://github.com/hanzoai/zen7/blob/main/MODEL_CARD.md)
- **Support:** [dev@hanzo.ai](mailto:dev@hanzo.ai)
