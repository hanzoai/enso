import unittest, sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from router import run_routing_eval

class TestEnsoRoutingPolicy(unittest.TestCase):
    def test_ips_replay_signed_artifact_canary_and_rollback(self):
        r1 = run_routing_eval(seed=42)
        r2 = run_routing_eval(seed=42)
        self.assertEqual(r1['receipt_sha256'], r2['receipt_sha256'])
        by_pol = {e['policy']: e for e in r1['evaluations']}
        self.assertTrue(by_pol['tiny_router_10m']['sla_passed'])
        self.assertFalse(by_pol['large_oracle_policy']['sla_passed'])
        self.assertEqual(r1['canary_promotion']['status'], 'PROMOTED')
        self.assertEqual(r1['oracle_rollback']['status'], 'ROLLED_BACK')

if __name__ == '__main__':
    unittest.main()
