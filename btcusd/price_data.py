import json
import urllib.request
from datetime import datetime, timezone

URL = (
    "https://query1.finance.yahoo.com/v8/finance/chart/"
    "BTC-USD?interval=1d&range=5y"
)


def fetch_prices():
    request = urllib.request.Request(
        URL, headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    result = data["chart"]["result"][0]
    timestamps = result["timestamp"]
    quote = result["indicators"]["quote"][0]

    prices = []
    for i, stamp in enumerate(timestamps):
        if quote["close"][i] is None:
            continue
        date = datetime.fromtimestamp(stamp, timezone.utc).date()
        prices.append(
            {
                "date": str(date),
                "open": float(quote["open"][i]),
                "high": float(quote["high"][i]),
                "low": float(quote["low"][i]),
                "close": float(quote["close"][i]),
            }
        )

    return prices


if __name__ == "__main__":
    prices = fetch_prices()
    print(f"Total days: {len(prices)}")
    for price in prices[-5:]:
        print(price)
