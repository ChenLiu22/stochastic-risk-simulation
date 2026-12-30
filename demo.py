from random import Random
from math import sqrt


def path(rng, years=10):
    time = losses = 0.
    while True:
        time += rng.expovariate(4)
        if time > years:
            return
        losses += rng.expovariate(1)
        yield time, losses


def ruin(events, rate, capital=5):
    return any(loss > capital + rate*t for t, loss in events)


if __name__ == "__main__":
    rng = Random(241)
    n = 20000
    rates = [4, 4.5, 5, 6]
    counts = [0] * len(rates)
    for _ in range(n):
        events = list(path(rng))
        for i, rate in enumerate(rates):
            counts[i] += ruin(events, rate)
    assert counts == sorted(counts, reverse=True)
    for rate, count in zip(rates, counts):
        p = count/n
        margin = 1.96*sqrt(p*(1-p)/n)
        print(f"Premium {rate:.1f} | ruin {p:.2%} +/- {margin:.2%} (95%)")
