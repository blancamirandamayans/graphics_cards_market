import random
import unittest

from graphics_cards_market.agents import SmartAgent
from graphics_cards_market.types import Action


class TestSmartAgent(unittest.TestCase):
    rng = random.Random(1)
    smart = SmartAgent(rng, name="smart", cash=1000.0, inventory=0)
    total_iterations = 1000
    total_agents = 100

    def test_early_turn_and_first_phase_decisions(self):
        turn = 3
        iteration = 3

        # Price increased more than 2%
        current_price = 300.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.HOLD

        # Price increased less than 2%
        current_price = 200.5
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.BUY

    def test_late_turn_and_first_phase_decisions(self):
        turn = 95
        iteration = 3

        # Price increased more than 2%
        current_price = 300.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.SELL

        # Price increased less than 2%
        current_price = 202.00
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.HOLD

        # Price decreased more than 0.5%
        current_price = 199.00
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.BUY

    def test_early_turn_and_last_phase_decisions(self):
        turn = 3
        iteration = 950

        # Price decreased more than 1.5%
        current_price = 150.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.HOLD

        # Price decreased less than 1.5%
        current_price = 201.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.SELL

    def test_late_turn_and_last_phase_decisions(self):
        turn = 95
        iteration = 950

        # Price decreased more than 1.5%
        current_price = 150.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.BUY

        # Price decreased less than 1.5%
        current_price = 199.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.HOLD

        # Price increase more than 0.8%
        current_price = 204.0
        prev_price = 200.0
        action = self.smart.decide(
            iteration=iteration,
            total_iterations=self.total_iterations,
            turn=turn,
            total_agents=self.total_agents,
            price=current_price,
            prev_initial_price=prev_price,
        )
        assert action == Action.SELL


if __name__ == "__main__":
    unittest.main()
