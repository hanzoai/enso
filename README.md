# Enso 1

[![Open in Hanzo](https://hanzo.app/badges/open-in-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/enso&ref=main&action=open) [![Edit with Hanzo](https://hanzo.app/badges/edit-with-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/enso&ref=main&action=edit)

**Enso 1** is Hanzo AI Research's learned per-request adaptive routing and training-free fan-out synthesis system. Every request sent to `https://api.hanzo.ai/v1/chat/completions` is classified, priced against your org's serving policy, and dispatched to the tier that fits its speed, depth, and cost requirements—keeping tier ordering stable as underlying open-weight and frontier models evolve.

| Model | Role |
|---|---|
| `enso-auto` | Learned per-request adaptive router across tiers |
| `enso-flash` | High volume, low latency, low cost |
| `enso-pro` | Everyday engineering and analytical synthesis |
| `enso-max` | Deep reasoning and training-free multi-candidate fan-out synthesis |
| `enso-ultra` | Hardest multi-step reasoning and top-tier accuracy |

Enso 1 is proprietary and API-only: weights and routing internals are not distributed here. Authentication uses **Hanzo IAM** ([`hanzo.id`](https://hanzo.id)) or scoped API keys (`HANZO_API_KEY`; no static admin tokens).

- **Model Card:** [Architecture, Benchmarks & Economics](MODEL_CARD.md) · [Hugging Face Hub](https://huggingface.co/hanzoai/enso-auto)
- **White Paper:** [Enso 1 (`enso/main.pdf`)](https://github.com/hanzoai/papers/blob/main/enso/main.pdf) · [papers.hanzo.ai](https://papers.hanzo.ai)
- **API & Docs:** [api.hanzo.ai](https://api.hanzo.ai) · [docs.hanzo.ai/docs/models/enso](https://docs.hanzo.ai/docs/models/enso) · [hanzo.ai/models/enso](https://hanzo.ai/models/enso)
- **Related Hanzo Models (Enso 1 · Zen 7 · Kai 2 · Jin 2 · Sekai 1):**
  - [Zen 7 (`huggingface.co/zenlm`)](https://huggingface.co/zenlm) · [`hanzoai/zen7`](https://github.com/hanzoai/zen7/blob/main/MODEL_CARD.md) — open-weight generation (Apache 2.0, with Zoo Labs Foundation)
  - [Kai 2 (`hanzoai/kai`)](https://github.com/hanzoai/kai/blob/main/cards/kai-2.md) — calibrated typed decisions (`POST /v1/decisions`)
  - [Jin 2 (`hanzoai/jin`)](https://github.com/hanzoai/jin/blob/main/MODEL_CARD.md) — bounded latent dynamics, successor to Jin 1 I-JEPA / Saccade-JEPA (`hanzo.jin.enso_advice.v1` shadow roadmap; planned Jin 2 → Sekai 1 spatial world-state integration)

## Use Enso 1 through the Hanzo API

```bash
curl https://api.hanzo.ai/v1/chat/completions \
  -H "Authorization: Bearer $HANZO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "enso-auto", "messages": [{"role": "user", "content": "Hello"}]}'
```

The API speaks the OpenAI wire format, so any OpenAI SDK works with
`base_url="https://api.hanzo.ai/v1"`.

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
- **`ConfidenceGate`**: Evaluates Kai decision margins ($\Delta = P_{(1)} - P_{(2)}$) against threshold $\tau$ for low-latency fast decisions vs. LLM escalation.
