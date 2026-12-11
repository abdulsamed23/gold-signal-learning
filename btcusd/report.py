import json
import os
import urllib.parse
import urllib.request

from news import is_news_blocked
from paper import run_paper
from price_data import fetch_prices
from signal import make_signal


def build_report():
    prices = fetch_prices()
    signal = make_signal(prices)
    blocked, news_reason = is_news_blocked()

    action = signal["action"]
    reason = signal["reason"]
    if blocked and action != "WAIT":
        action = "WAIT"
        reason = news_reason

    lines = [
        f"BTCUSD: {action}",
        f"Date: {signal['date']}",
        f"Price: {signal['entry']:,.2f}",
        f"Reason: {reason}",
        f"Trend: {signal['trend']}, RSI: {signal['rsi']:.2f}",
        f"Support: {signal['support']:,.2f}",
        f"Resistance: {signal['resistance']:,.2f}",
    ]

    if action in ("BUY", "SELL"):
        lines.append(f"Stop-loss: {signal['stop_loss']:,.2f}")
        lines.append(f"Take-profit: {signal['take_profit']:,.2f}")

    run_paper()  # keep test tracking in background, not in message
    lines.append("Signal only. No auto trade. Your decision.")

    return "\n".join(lines)


def send_telegram(message):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("Telegram not set yet. Report printed only.")
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode(
        {"chat_id": chat_id, "text": message}
    ).encode("utf-8")
    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))

    return bool(result.get("ok"))


if __name__ == "__main__":
    report = build_report()
    print(report)
    send_telegram(report)
