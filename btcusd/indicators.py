from price_data import fetch_prices


def sma(values, period):
    if len(values) < period:
        return None
    return sum(values[-period:]) / period


def rsi(closes, period=14):
    if len(closes) <= period:
        return None

    gains = []
    losses = []
    for i in range(-period, 0):
        change = closes[i] - closes[i - 1]
        gains.append(max(change, 0))
        losses.append(max(-change, 0))

    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period

    if avg_loss == 0:
        return 100.0

    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def key_levels(prices, lookback=20):
    recent = prices[-lookback:]
    support = min(price["low"] for price in recent)
    resistance = max(price["high"] for price in recent)
    return support, resistance


def candle_read(price):
    body = abs(price["close"] - price["open"])
    upper_wick = price["high"] - max(price["open"], price["close"])
    lower_wick = min(price["open"], price["close"]) - price["low"]
    color = "green" if price["close"] >= price["open"] else "red"
    return color, body, upper_wick, lower_wick


if __name__ == "__main__":
    prices = fetch_prices()
    closes = [price["close"] for price in prices]
    last = prices[-1]

    fast = sma(closes, 20)
    slow = sma(closes, 50)
    trend = "up" if fast > slow else "down"
    support, resistance = key_levels(prices)
    color, body, upper_wick, lower_wick = candle_read(last)

    print(f"Date: {last['date']}")
    print(f"Close: {last['close']:,.2f}")
    print(f"SMA20: {fast:,.2f}")
    print(f"SMA50: {slow:,.2f}")
    print(f"Trend: {trend}")
    print(f"RSI14: {rsi(closes):.2f}")
    print(f"Support: {support:,.2f}")
    print(f"Resistance: {resistance:,.2f}")
    print(f"Candle: {color}, body {body:,.2f}")
    print(f"Upper wick: {upper_wick:,.2f}, lower wick: {lower_wick:,.2f}")
