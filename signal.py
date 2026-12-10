# Learning code only. Not trading advice. Do not use with real money.

prices = [3780, 3785, 3790, 3788, 3795, 3800, 3798, 3805]


def average(values):
    return sum(values) / len(values)


short = average(prices[-3:])
long = average(prices[-6:])

print("Short average:", short)
print("Long average:", long)
print("Short above long" if short > long else "Short below long")
