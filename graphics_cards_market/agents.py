import random
from abc import ABC, abstractmethod
from .types import Action


class Agent(ABC):
    def __init__(self, rng: random.Random, name: str, cash: float, inventory: int):
        self.rng = rng
        self.name = name
        self.cash = cash
        self.inventory = inventory

    @abstractmethod
    def decide(
        self,
        *,
        iteration: int,
        total_iterations: int,
        turn: int,
        total_agents: int,
        price: float,
        prev_initial_price: float,
    ) -> Action:
        pass


class RandomAgent(Agent):
    def decide(
        self,
        *,
        iteration: int,
        total_iterations: int,
        turn: int,
        total_agents: int,
        price: float,
        prev_initial_price: float,
    ) -> Action:
        r = self.rng.random()
        if r < 1 / 3:
            return Action.BUY
        if r < 2 / 3:
            return Action.SELL
        return Action.HOLD


class TrendAgent(Agent):
    def decide(
        self,
        *,
        iteration: int,
        total_iterations: int,
        turn: int,
        total_agents: int,
        price: float,
        prev_initial_price: float,
    ) -> Action:
        pct_change = ((price - prev_initial_price) / prev_initial_price) * 100
        if pct_change >= 1:
            return Action.BUY if self.rng.random() < 0.75 else Action.HOLD

        return Action.SELL if self.rng.random() < 0.20 else Action.HOLD


class AntiTrendAgent(Agent):
    def decide(
        self,
        *,
        iteration: int,
        total_iterations: int,
        turn: int,
        total_agents: int,
        price: float,
        prev_initial_price: float,
    ) -> Action:
        pct_change = ((price - prev_initial_price) / prev_initial_price) * 100
        if pct_change <= -1:
            return Action.BUY if self.rng.random() < 0.75 else Action.HOLD

        return Action.SELL if self.rng.random() < 0.20 else Action.HOLD


class SmartAgent(Agent):
    def decide(
        self,
        *,
        iteration: int,
        total_iterations: int,
        turn: int,
        total_agents: int,
        price: float,
        prev_initial_price: float,
    ) -> Action:
        remaining_iterations = (total_iterations - 1) - iteration
        if remaining_iterations <= self.inventory:
            return Action.SELL

        buy_threshold_pct_change = -1
        sell_threshold_pct_change = 1

        early_turn_end = total_agents / 3
        late_turn_start = (total_agents / 3) * 2

        first_phase_simulation_end = total_iterations / 3
        last_phase_simulation_start = (total_iterations / 3) * 2

        pct_change = ((price - prev_initial_price) / prev_initial_price) * 100

        if iteration <= first_phase_simulation_end:
            buy_threshold_pct_change = -0.5
            sell_threshold_pct_change = 2
            if turn <= early_turn_end:
                return (
                    Action.HOLD
                    if pct_change > sell_threshold_pct_change
                    else Action.BUY
                )
            if turn > late_turn_start:
                if pct_change > sell_threshold_pct_change:
                    return Action.SELL
                if pct_change <= buy_threshold_pct_change:
                    return Action.BUY
                return Action.HOLD

        if iteration > last_phase_simulation_start:
            buy_threshold_pct_change = -1.5
            sell_threshold_pct_change = 0.8
            if turn <= early_turn_end:
                return (
                    Action.HOLD
                    if pct_change <= buy_threshold_pct_change
                    else Action.SELL
                )
            if turn > late_turn_start:
                if pct_change <= buy_threshold_pct_change:
                    return Action.BUY
                if pct_change > sell_threshold_pct_change:
                    return Action.SELL
                return Action.HOLD

        if pct_change <= buy_threshold_pct_change:
            return Action.BUY
        if pct_change > sell_threshold_pct_change:
            return Action.SELL

        return Action.HOLD


def build_agents(
    *,
    rng: random.Random,
    random_agents: int,
    trend_agents: int,
    anti_trend_agents: int,
    cash: float,
    inventory: int,
) -> tuple[list[Agent], SmartAgent]:
    agents: list[Agent] = []

    for i in range(random_agents):
        agents.append(
            RandomAgent(rng, name=f"random_{i}", cash=cash, inventory=inventory)
        )
    for i in range(trend_agents):
        agents.append(
            TrendAgent(rng, name=f"trend_{i}", cash=cash, inventory=inventory)
        )
    for i in range(anti_trend_agents):
        agents.append(
            AntiTrendAgent(rng, name=f"anti_{i}", cash=cash, inventory=inventory)
        )
    smart = SmartAgent(rng, name="smart", cash=cash, inventory=inventory)
    agents.append(smart)
    return agents, smart
