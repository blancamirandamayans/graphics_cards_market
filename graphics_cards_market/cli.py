import argparse

from .simulation import run_simulation


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Graphics Cards Market Simulation")
    p.add_argument("--iters", type=int, default=1000, help="Number of iterations")
    p.add_argument("--seed", type=int, default=42, help="RNG seed")
    p.add_argument("--stock", type=int, default=100_000, help="Initial market cards stock")
    p.add_argument("--price", type=float, default=200.0, help="Initial cards price")
    p.add_argument("--random_agents", type=int, default=51, help="Number of random agents")
    p.add_argument("--trend_agents", type=int, default=24, help="Number of trend agents")
    p.add_argument("--anti_trend_agents", type=int, default=24, help="Number of anti-trend agents")
    p.add_argument("--cash", type=float, default=1000.0, help="Agents initial cash")
    p.add_argument("--inventory", type=int, default=0, help="Agents initial number of cards")
    p.add_argument("--price_variation_after_buy", type=float, default=0.5, help="Price percentage variation after buy")
    p.add_argument("--price_variation_after_sell", type=float, default=-0.5, help="Price percentage variation after sell")
    return p



def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    simulation_stats = run_simulation(
        iters=args.iters,
        seed=args.seed,
        initial_stock=args.stock,
        initial_price=args.price,
        random_agents=args.random_agents,
        trend_agents=args.trend_agents,
        anti_trend_agents=args.anti_trend_agents,
        cash=args.cash,
        inventory=args.inventory,
        price_variation_after_buy=args.price_variation_after_buy,
        price_variation_after_sell=args.price_variation_after_sell,
    )

    simulation_stats.print_stats()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
