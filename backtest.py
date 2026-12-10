from price_data import fetch_prices
from signal import make_signal


def backtest(prices, max_hold_days=10):
    trades = []
    i = 50

    while i < len(prices) - 1:
        signal = make_signal(prices[: i + 1])

        if signal["action"] == "WAIT":
            i += 1
            continue

        outcome = "open"
        exit_day = min(i + max_hold_days, len(prices) - 1)

        for j in range(i + 1, exit_day + 1):
            candle = prices[j]
            if signal["action"] == "BUY":
                if candle["low"] <= signal["stop_loss"]:
                    outcome = "loss"
                    exit_day = j
                    break
                if candle["high"] >= signal["take_profit"]:
                    outcome = "win"
                    exit_day = j
                    break
            else:
                if candle["high"] >= signal["stop_loss"]:
                    outcome = "loss"
                    exit_day = j
                    break
                if candle["low"] <= signal["take_profit"]:
                    outcome = "win"
                    exit_day = j
                    break

        if outcome != "open":
            trades.append(
                {
                    "date": signal["date"],
                    "action": signal["action"],
                    "entry": signal["entry"],
                    "outcome": outcome,
                }
            )
            i = exit_day + 1
        else:
            i += 1

    wins = sum(1 for trade in trades if trade["outcome"] == "win")
    losses = sum(1 for trade in trades if trade["outcome"] == "loss")
    total = wins + losses
    win_rate = (wins / total * 100) if total else 0
    # Win pays 2R, loss costs 1R. R = risk amount.
    net_r = wins * 2 - losses

    return {
        "trades": trades,
        "wins": wins,
        "losses": losses,
        "total": total,
        "win_rate": win_rate,
        "net_r": net_r,
    }


if __name__ == "__main__":
    result = backtest(fetch_prices())
    print(f"Total trades: {result['total']}")
    print(f"Wins: {result['wins']}")
    print(f"Losses: {result['losses']}")
    print(f"Win rate: {result['win_rate']:.1f}%")
    print(f"Net R: {result['net_r']}")
    print("Past result is not a promise of future profit.")
