from indicators import sma, rsi, key_levels, candle_read
from price_data import fetch_prices


def make_signal(prices):
    closes = [price["close"] for price in prices]
    last = prices[-1]
    close = last["close"]

    fast = sma(closes, 20)
    slow = sma(closes, 50)
    trend = "up" if fast > slow else "down"
    momentum = rsi(closes)
    support, resistance = key_levels(prices)
    color, body, upper_wick, lower_wick = candle_read(last)

    near_resistance = close >= resistance * 0.998
    near_support = close <= support * 1.002

    action = "WAIT"
    reason = "No clear setup. Trend, RSI, and key level do not agree."

    if trend == "up" and 50 <= momentum <= 70 and not near_resistance:
        action = "BUY"
        reason = "Trend up, RSI healthy, price not at resistance."
    elif trend == "down" and 30 <= momentum <= 50 and not near_support:
        action = "SELL"
        reason = "Trend down, RSI weak, price not at support."

    stop_loss = None
    take_profit = None
    if action == "BUY":
        stop_loss = close * 0.98
        take_profit = close * 1.04
    elif action == "SELL":
        stop_loss = close * 1.02
        take_profit = close * 0.96

    return {
        "date": last["date"],
        "action": action,
        "reason": reason,
        "entry": close,
        "stop_loss": stop_loss,
        "take_profit": take_profit,
        "trend": trend,
        "rsi": momentum,
        "support": support,
        "resistance": resistance,
        "candle": color,
    }


if __name__ == "__main__":
    signal = make_signal(fetch_prices())
    print(f"BTCUSD: {signal['action']}")
    print(f"Date: {signal['date']}")
    print(f"Price: {signal['entry']:,.2f}")
    print(f"Reason: {signal['reason']}")
    print(f"Trend: {signal['trend']}, RSI: {signal['rsi']:.2f}")
    print(f"Support: {signal['support']:,.2f}")
    print(f"Resistance: {signal['resistance']:,.2f}")
    if signal["stop_loss"]:
        print(f"Stop-loss: {signal['stop_loss']:,.2f}")
        print(f"Take-profit: {signal['take_profit']:,.2f}")
