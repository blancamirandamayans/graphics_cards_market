import unittest

from graphics_cards_market.simulation import run_simulation


class TestSimulation(unittest.TestCase):
    def test_smart_agent_constants(self):
        for seed in range(40):
            res = run_simulation(iters=200, seed=seed)
            assert res.smart_agent.inventory == 0
            assert res.smart_agent.cash >= 0


if __name__ == "__main__":
    unittest.main()
