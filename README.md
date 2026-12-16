# Enso 2

[![Open in Hanzo](https://hanzo.app/badges/open-in-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/enso&ref=main&action=open) [![Edit with Hanzo](https://hanzo.app/badges/edit-with-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/enso&ref=main&action=edit)

**Enso 2** is Hanzo AI Research's proprietary adaptive routing and inference control plane. Every request sent to `https://api.hanzo.ai/v1/chat/completions` is classified, evaluated against your organization's latency, quality, and cost policy, and dispatched to the tier that fits the task—keeping tier ordering stable as underlying models evolve. On measured evaluations, Enso 2 achieves **`92.9%` on GPQA Diamond** (at `$11.1` per 1,000 tasks) and **`68.4%` average cost savings** across a 50,000-request multi-domain benchmark.

| Model | Role |
|---|---|
| `enso-auto` | Learned per-request adaptive router across tiers (default) |
| `enso-flash` | High volume, low latency, low cost |
| `enso-pro` | Everyday engineering and analytical synthesis |
| `enso-max` | Deep reasoning and training-free multi-candidate fan-out synthesis |
| `enso-ultra` | Hardest multi-step reasoning and top-tier accuracy |

## Generational Lineage & Research Horizon

| Generation | Timeline | Scope & Status |
|---|---|---|
| **Enso 1** | Early 2026 | Original proprietary masked-diffusion language model (dLLM) research lineage. **Unreleased; proprietary.** |
| **Enso 2** | July–December 2026 | **Current shipping system.** Proprietary adaptive routing & inference control plane served via `https://api.hanzo.ai/v1/chat/completions` (`92.9%` GPQA Diamond, `68.4%` avg cost savings). |
| **Enso 3** | December 2026 (Research Target) | Research target exploring unbounded recursive self-improvement (RSI) and continual per-user/per-project editable intelligence. **Research target only; unreleased, no weights distributed, no proprietary internals disclosed.** |

**Proprietary & Open-Weight Boundaries:** **Enso (1, 2, and 3)** and **Kai (1, 2)** are proprietary Hanzo models served via API (no Enso weights or routing internals are distributed). **Jin 2** publishes open OSS wire schemas, SDKs, and white paper ([`hanzoai/jin`](https://github.com/hanzoai/jin)), and **Zen 7** is open-weight ([`huggingface.co/zenlm`](https://huggingface.co/zenlm), co-developed with Zoo Labs Foundation).

Authentication uses **Hanzo IAM** ([`hanzo.id`](https://hanzo.id)) or scoped API keys (`HANZO_API_KEY`; no static admin tokens).

## Golden Path Links

- **Model Card:** [Architecture, Benchmarks & Economics](MODEL_CARD.md) · [Hugging Face Hub](https://huggingface.co/hanzoai/enso-auto)
- **White Paper:** [Enso 2 (`papers.hanzo.ai/pdfs/enso.pdf`)](https://papers.hanzo.ai/pdfs/enso.pdf) · [LaTeX Source](https://github.com/hanzoai/papers/blob/main/enso/main.tex)
- **Benchmarks & Blog:** [hanzo.ai/benchmarks](https://hanzo.ai/benchmarks#enso) · [hanzo.blog](https://hanzo.blog)
- **API & Docs:** [api.hanzo.ai](https://api.hanzo.ai) · [docs.hanzo.ai/docs/models/enso](https://docs.hanzo.ai/docs/models/enso)
- **Related Hanzo Models (1 model = 1 repo = 1 card = 1 paper):**
  - **Kai 2** ([`hanzoai/kai`](https://github.com/hanzoai/kai)) — proprietary typed decision & policy engine (`POST /v1/decisions`)
  - **Jin 2** ([`hanzoai/jin`](https://github.com/hanzoai/jin)) — predictive latent world-model state & bounded one-step dynamics (open OSS SDK, `hanzo.jin.*.v1` wire schemas & paper)
  - **Zen 7** ([`huggingface.co/zenlm`](https://huggingface.co/zenlm)) — open-weight reasoning, coding & multimodal foundation models (with Zoo Labs Foundation)

## Use Enso 2 through the Hanzo API

```bash
curl https://api.hanzo.ai/v1/chat/completions \
  -H "Authorization: Bearer $HANZO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "enso-auto", "messages": [{"role": "user", "content": "Hello"}]}'
```

The endpoint serves standard Chat Completions JSON over HTTPS at `https://api.hanzo.ai/v1` and works directly with Hanzo SDKs (`hanzoai`) and standard HTTP clients.

## Examples

Runnable client examples in this repository:

- **Python**: [`examples/python/client.py`](examples/python/client.py)
  ```bash
  pip install -r examples/python/requirements.txt
  export HANZO_API_KEY="your-api-key"
  python examples/python/client.py
  ```

- **TypeScript**: [`examples/typescript/client.ts`](examples/typescript/client.ts)
  ```bash
  cd examples/typescript
  npm install
  export HANZO_API_KEY="your-api-key"
  npm start
  ```

- **Go**: [`examples/go/main.go`](examples/go/main.go)
  ```bash
  export HANZO_API_KEY="your-api-key"
  go run examples/go/main.go
  ```

- **Rust**: [`examples/rust/`](examples/rust/)
  ```bash
  export HANZO_API_KEY="your-api-key"
  cargo run --manifest-path examples/rust/Cargo.toml
  ```

- **cURL**: [`examples/curl/chat.sh`](examples/curl/chat.sh)
  ```bash
  export HANZO_API_KEY="your-api-key"
  ./examples/curl/chat.sh
  ```

## Production Rust Recipes

[`recipes/`](recipes/): Modular, typed Rust patterns for model routing:
- **`ModelSuitabilityRecipe`**: Single-shot classification predicting optimal model capability tier given prompt tokens, domain, and latency/cost bounds.
- **`ConfidenceGate`**: Evaluates Kai decision margins ($\Delta = P_{(1)} - P_{(2)}$) against threshold $\tau$ for low-latency fast decisions vs. generative escalation.
