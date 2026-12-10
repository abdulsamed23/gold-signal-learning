MAX_RISK_PERCENT = 1.0


def position_size(balance, entry, stop_loss, risk_percent=1.0):
    if risk_percent > MAX_RISK_PERCENT:
        raise ValueError("Risk is too high. Max risk is 1 percent.")

    risk_amount = balance * (risk_percent / 100)
    distance = abs(entry - stop_loss)

    if distance == 0:
        raise ValueError("Stop-loss cannot equal entry price.")

    units = risk_amount / distance
    return {
        "risk_amount": risk_amount,
        "distance": distance,
        "units": units,
        "lots": units / 100000,
    }


if __name__ == "__main__":
    result = position_size(10000, 47329.66, 48276.25)
    print(f"Balance: 10000, risk 1%: {result['risk_amount']:.2f}")
    print(f"Distance to stop: {result['distance']:,.2f}")
    print(f"Gold units: {result['units']:.6f}")
    print("Paper only. Max risk 1%.")
