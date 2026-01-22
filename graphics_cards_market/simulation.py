import random
from dataclasses import dataclass

from .agents import Agent, SmartAgent, build_agents
from .market import Market
from .types import Action


@dataclass
class IterationStats:
    number: int
    initial_price: float
    final_price: float
    buys: int
    sells: int
    smart_agent: SmartAgent
    smart_agent_action: Action
    smart_agent_action_executed: bool

    def print_stats(self):
        print(f"=== Iteration {self.number} finished ===")
        print(f"  Executed buys: {self.buys}")
        print(f"  Executed sells: {self.sells}")
        print(f"  Initial Price: ${self.initial_price:,.2f}")
        print(f"  Final Price: ${self.final_price:,.2f}")
        print("  Smart Agent:")
        print(
            f"    Action: {self.smart_agent_action.capitalize()} {'Executed' if self.smart_agent_action_executed else 'Not Executed'}"
        )
        print(f"    Cash: ${self.smart_agent.cash:,.2f}")
        print(f"    Inventory: {self.smart_agent.inventory}")
        print()


@dataclass
class SimulationStats:
    final_price: float
    remaining_stock: int
    smart_agent: SmartAgent
    total_buys: int
    total_sells: int
    iteration_stats: list[IterationStats]

    def print_stats(self):
        print("=== Simulation finished ===")
        print(f"Final price: ${self.final_price:,.2f}")
        print(f"Remaining stock: {self.remaining_stock:,}")
        print("Smart Agent:")
        print(f"  Cash: ${self.smart_agent.cash:,.2f}")
        print(f"  Inventory: {self.smart_agent.inventory}")
        print("Aggregates:")
        print(f"  Total executed buys: {self.total_buys}")
        print(f"  Total executed sells: {self.total_sells}")


class Simulation:
    def __init__(
        self,
        *,
        rng: random.Random,
        market: Market,
        agents: list[Agent],
        smart_agent: SmartAgent,
    ):
        if len(agents) == 0:
            raise ValueError("agents cannot be empty")
        self.rng = rng
        self.market = market
        self.agents = agents
        self.smart_agent = smart_agent


    def run(self, *, iters: int) -> SimulationStats:
        prev_initial_price = self.market.price
        total_buys = 0
        total_sells = 0

        for iteration in range(iters):
            agents_ordered = list(self.agents)
            self.rng.shuffle(agents_ordered)

            iter_buys = 0
            iter_sells = 0
            iter_holds = 0
            iteration_stats: list[IterationStats] = []
            for turn, agent in enumerate(agents_ordered):
                action = agent.decide(
                    iteration=iteration,
                    total_iterations=iters,
                    turn=turn,
                    total_agents=len(agents_ordered),
                    price=self.market.price,
                    prev_initial_price=prev_initial_price,
                )

                res = self.market.execute_action(action=action, agent=agent)

                if isinstance(agent, SmartAgent):
                    smart_agent_action = action
                    smart_agent_action_executed = res.executed

                if res.executed:
                    if action == Action.BUY:
                        iter_buys += 1
                        total_buys += 1
                    elif action == Action.SELL:
                        iter_sells += 1
                        total_sells += 1
                    else:
                        iter_holds += 1

            iter_stats = IterationStats(
                number=iteration + 1,
                initial_price=prev_initial_price,
                final_price=self.market.price,
                buys=iter_buys,
                sells=iter_sells,
                smart_agent=self.smart_agent,
                smart_agent_action=smart_agent_action,
                smart_agent_action_executed=smart_agent_action_executed,
            )
            iteration_stats.append(iter_stats)
            prev_initial_price = self.market.price

        return SimulationStats(
            final_price=self.market.price,
            remaining_stock=self.market.stock,
            smart_agent=self.smart_agent,
            total_buys=total_buys,
            total_sells=total_sells,
            iteration_stats=iteration_stats,
        )


def run_simulation(
    iters: int = 1000,
    seed: int = 42,
    initial_stock: int = 100_000,
    initial_price: float = 200.0,
    random_agents: int = 51,
    trend_agents: int = 24,
    anti_trend_agents: int = 24,
    cash: float = 1000.0,
    inventory: int = 0,
    price_variation_after_buy: float = 0.5,
    price_variation_after_sell: float = -0.5,
) -> SimulationStats:
    rng = random.Random(seed)
    market = Market(
        stock=initial_stock,
        initial_price=initial_price,
        price_variation_after_buy=price_variation_after_buy,
        price_variation_after_sell=price_variation_after_sell,
    )
    agents, smart_agent = build_agents(
        rng=rng,
        random_agents=random_agents,
        trend_agents=trend_agents,
        anti_trend_agents=anti_trend_agents,
        cash=cash,
        inventory=inventory,
    )
    simulation = Simulation(
        rng=rng, market=market, agents=agents, smart_agent=smart_agent
    )
    return simulation.run(iters=iters)
