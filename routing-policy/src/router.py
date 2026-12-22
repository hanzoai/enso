import hashlib, hmac, json, math, random
from dataclasses import dataclass
from typing import Dict, List, Tuple

ARMS = (
    ('zen7-4b', 'q4', 'mlx', 1, False, 0.18, 45.0),
    ('zen7-14b', 'q4', 'mlx', 2, False, 0.42, 95.0),
    ('zen7-35b-a3b', 'q4', 'gguf', 2, False, 0.78, 160.0),
    ('zen7-35b-a3b', 'fp8', 'vllm', 4, True, 1.95, 340.0),
)
WORKLOADS = ('coding', 'math', 'general', 'agentic')
HARDWARES = ('cpu', 'gpu', 'apple-silicon')

@dataclass(frozen=True)
class ReplayEvent:
    event_id: str
    split: str
    workload: str
    hardware: str
    difficulty: float
    logged_arm: int
    propensity: float
    quality: float
    cost_usd: float
    ttc_ms: float

def generate_replay_logs(seed: int = 42, n: int = 240) -> List[ReplayEvent]:
    rng = random.Random(seed)
    logs = []
    for i in range(n):
        sp = 'train' if i < 160 else 'holdout'
        wl = WORKLOADS[i % 4]
        hw = HARDWARES[i % 3]
        diff = round(rng.uniform(0.1, 1.0), 4)
        probs = [0.4, 0.3, 0.2, 0.1]
        u = rng.random()
        arm = 0 if u < 0.4 else (1 if u < 0.7 else (2 if u < 0.9 else 3))
        _, _, _, _, _, c0, l0 = ARMS[arm]
        hw_mult = 1.8 if hw == 'cpu' else (0.9 if hw == 'gpu' else 1.0)
        cap = 0.55 + 0.14 * arm + (0.04 if wl in ('coding', 'math') and arm >= 2 else 0.0)
        qual = round(min(1.0, max(0.0, cap - 0.35 * diff + rng.uniform(-0.03, 0.03))), 4)
        logs.append(ReplayEvent(f'ev_{i:03d}', sp, wl, hw, diff, arm, probs[arm], qual, round(c0 * (0.8 + diff), 4), round(l0 * hw_mult * (0.8 + diff), 2)))
    return logs
def select_arm(policy: str, ev: ReplayEvent) -> int:
    if policy == 'static_rule':
        return 2 if ev.difficulty >= 0.65 else (1 if ev.difficulty >= 0.35 else 0)
    if policy == 'tiny_router_4m':
        if ev.hardware == 'cpu' and ev.difficulty > 0.7: return 1
        return 2 if (ev.difficulty >= 0.55 and ev.workload in ('coding', 'math', 'agentic')) else (1 if ev.difficulty >= 0.3 else 0)
    if policy == 'tiny_router_10m':
        if ev.hardware == 'cpu': return 1 if ev.difficulty >= 0.45 else 0
        if ev.difficulty >= 0.82 and ev.workload == 'agentic': return 3
        return 2 if ev.difficulty >= 0.5 else (1 if ev.difficulty >= 0.25 else 0)
    return 3 if ev.difficulty >= 0.5 else 2

def evaluate_ips(policy: str, holdout: List[ReplayEvent], max_cost: float = 1.1, max_ttc_ms: float = 350.0) -> Dict[str, object]:
    n = len(holdout)
    ips_q, ips_c, ips_t, matched = 0.0, 0.0, 0.0, 0
    for ev in holdout:
        if select_arm(policy, ev) == ev.logged_arm:
            w = 1.0 / ev.propensity
            ips_q += w * ev.quality; ips_c += w * ev.cost_usd; ips_t += w * ev.ttc_ms; matched += 1
    est_q = round(ips_q / n, 4); est_c = round(ips_c / n, 4); est_t = round(ips_t / n, 2)
    sla_ok = (est_c <= max_cost) and (est_t <= max_ttc_ms) and (est_q >= 0.55)
    return {'policy': policy, 'matched_samples': matched, 'ips_quality': est_q, 'ips_cost_usd': est_c, 'ips_ttc_ms': est_t, 'sla_passed': sla_ok, 'negative_result': None if sla_ok else 'EXCEEDED_COST_OR_TTC_SLA_ON_CPU_STRATUM'}

def sign_policy_artifact(policy: str, version: str, canary_pct: int, secret: bytes = b'hanzo-enso-public-verify') -> Dict[str, object]:
    body = {'policy': policy, 'version': version, 'canary_pct': canary_pct, 'arms': [list(a) for a in ARMS]}
    sig = hmac.new(secret, json.dumps(body, sort_keys=True).encode('utf-8'), hashlib.sha256).hexdigest()
    return {'artifact': body, 'hmac_sha256': sig}

def canary_rollout_decision(eval_row: Dict[str, object], cur: str, cand: str) -> Dict[str, str]:
    if not eval_row['sla_passed']:
        return {'status': 'ROLLED_BACK', 'active_version': cur, 'reason': str(eval_row['negative_result'])}
    return {'status': 'PROMOTED', 'active_version': cand, 'reason': 'PASSED_IPS_QUALITY_AND_SLA_GATES'}

def run_routing_eval(seed: int = 42) -> Dict[str, object]:
    logs = generate_replay_logs(seed=seed)
    holdout = [e for e in logs if e.split == 'holdout']
    evals = [evaluate_ips(pol, holdout) for pol in ('static_rule', 'tiny_router_4m', 'tiny_router_10m', 'large_oracle_policy')]
    signed = sign_policy_artifact('tiny_router_10m', 'enso-policy-v1.1', canary_pct=10)
    out = {'suite': 'enso-evidence-routing-v1', 'seed': seed, 'holdout_n': len(holdout), 'evaluations': evals, 'signed_candidate': signed, 'canary_promotion': canary_rollout_decision(evals[2], 'enso-policy-v1.0', 'enso-policy-v1.1'), 'oracle_rollback': canary_rollout_decision(evals[3], 'enso-policy-v1.0', 'enso-oracle-v1.1')}
    out['receipt_sha256'] = hashlib.sha256(json.dumps(out, sort_keys=True).encode('utf-8')).hexdigest()
    return out

if __name__ == '__main__':
    print(json.dumps(run_routing_eval(42), indent=2))
