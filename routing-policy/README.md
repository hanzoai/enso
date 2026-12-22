# Evidence-Gated Contextual Routing & Compute Budgets (#1)
Offline propensity-scored (IPS) replay evaluator, 4M/10M tiny specialist router baselines vs. static rules and unconstrained oracle (with negative-result SLA regression), signed policy artifacts, canary promotion, and automatic rollback.
## Commands
- Generate baseline receipt: python routing-policy/src/router.py
- Run unit tests: python -m unittest discover -s routing-policy/tests -v
