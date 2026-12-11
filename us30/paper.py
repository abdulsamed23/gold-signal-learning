import json
import os

from price_data import fetch_prices
from risk import position_size
from signal import make_signal

STATE_FILE = "paper_state.json"
START_BALANCE = 10000


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {"balance": START_BALANCE, "open_trade": None, "history": []}


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(state, file, indent=2)


def run_paper():
    prices = fetch_prices()
    last = prices[-1]
    state = load_state()
    trade = state["open_trade"]
    message = ""

    if trade:
        closed = None
        if trade["action"] == "BUY":
            if last["low"] <= trade["stop_loss"]:
                closed = "loss"
            elif last["high"] >= trade["take_profit"]:
                closed = "win"
        else:
            if last["high"] >= trade["stop_loss"]:
                closed = "loss"
            elif last["low"] <= trade["take_profit"]:
                closed = "win"

        if closed == "win":
            state["balance"] += trade["risk_amount"] * 2
        elif closed == "loss":
            state["balance"] -= trade["risk_amount"]

        if closed:
            trade["outcome"] = closed
            state["history"].append(trade)
            state["open_trade"] = None
            message = f"Paper trade closed: {closed}. Balance: {state['balance']:.2f}"
        else:
            message = f"Paper trade still open: {trade['action']} at {trade['entry']:,.2f}"

    if not state["open_trade"]:
        signal = make_signal(prices)
        if signal["action"] in ("BUY", "SELL"):
            size = position_size(
                state["balance"], signal["entry"], signal["stop_loss"]
            )
            state["open_trade"] = {
                "date": signal["date"],
                "action": signal["action"],
                "entry": signal["entry"],
                "stop_loss": signal["stop_loss"],
                "take_profit": signal["take_profit"],
                "risk_amount": size["risk_amount"],
                "units": size["units"],
            }
            message = (
                f"Paper trade opened: {signal['action']} at "
                f"{signal['entry']:,.2f}, risk {size['risk_amount']:.2f}"
            )
        elif not message:
            message = "Paper: WAIT. No fake trade today."

    save_state(state)
    return message, state


if __name__ == "__main__":
    message, state = run_paper()
    print(message)
    print(f"Paper balance: {state['balance']:.2f}")
    print(f"Closed paper trades: {len(state['history'])}")
