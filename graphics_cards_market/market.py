from dataclasses import dataclass

from graphics_cards_market.agents import Agent

from .types import Action


@dataclass
class TradeResult:
    executed: bool
    action: Action
    price_before: float
    price_after: float


class Market:
    def __init__(
        self,
        *,
        stock: int = 100_000,
        initial_price: float = 200.0,
        price_variation_after_buy: float = 0.5,
        price_variation_after_sell: float = -0.5,
    ):
        if stock < 0:
            raise ValueError("stock must be non-negative")
        if initial_price <= 0:
            raise ValueError("initial_price must be positive")

        self.stock = stock
        self.price = float(initial_price)
        self.price_variation_after_buy = float(1 + (price_variation_after_buy / 100))
        self.price_variation_after_sell = float(1 + (price_variation_after_sell / 100))

    def can_buy(self, cash: float) -> bool:
        return self.stock > 0 and cash >= self.price

    def can_sell(self, inventory: int) -> bool:
        return inventory > 0

    def execute_action(self, *, action: Action, agent: Agent) -> TradeResult:
        price_before = self.price

        if action == Action.BUY:
            if not self.can_buy(cash=agent.cash):
                return TradeResult(False, action, price_before, self.price)

            agent.cash -= self.price
            agent.inventory += 1
            self.stock -= 1
            self.price *= self.price_variation_after_buy

            return TradeResult(True, action, price_before, self.price)

        if action == Action.SELL:
            if not self.can_sell(inventory=agent.inventory):
                return TradeResult(False, action, price_before, self.price)

            agent.cash += self.price
            agent.inventory -= 1
            self.stock += 1
            self.price *= self.price_variation_after_sell

            return TradeResult(True, action, price_before, self.price)

        # action == Action.HOLD
        return TradeResult(True, action, price_before, self.price)
