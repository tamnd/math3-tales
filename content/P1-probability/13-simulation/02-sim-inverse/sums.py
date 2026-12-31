"""The numbers of P1 13.2: waiting times for tea from fair numbers. The machine starts at 2100 and makes 1000 turns."""
from math import exp, lgamma, log, sqrt

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100
MEAN = 10  # minutes


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(x / BIG)
    return out


def served(t):
    """The part of the guests that has its tea after t minutes."""
    return 1 - exp(-t / MEAN)


def wait(u):
    """Go to the height u, over to the curve and down."""
    return -MEAN * log(1 - u)


def wait_ready(u):
    """The same with the pot that is ready with the chance 1/4."""
    return 0.0 if u <= .25 else -MEAN * log((1 - u) / .75)


EVENING = [wait(u) for u in fair(GONG, 1000)]
BORDERS = [5, 10, 20, 30]
COUNTS = [sum(t <= b for t in EVENING) for b in BORDERS]
TENTHS = [(wait(k / 10), wait((k + 1) / 10)) for k in range(9)]

if __name__ == '__main__':
    assert [round(100 * served(b)) for b in BORDERS] == [39, 63, 86, 95]
    assert abs(served(MEAN) - .632) < 5e-4
    # by the area of the density e^(-t/10)/10 with thin boards
    for b in BORDERS:
        n = 20000
        boards = sum(exp(-(k + .5) * b / n / MEAN) / MEAN * b / n for k in range(n))
        assert abs(boards - served(b)) < 1e-8
    first = [round(wait(u), 1) for u in fair(GONG, 6)]
    print([round(u, 4) for u in fair(GONG, 6)], first)
    print('counts', COUNTS, 'mean', sum(EVENING) / 1000, 'max', max(EVENING), 'over 20', 1000 - COUNTS[2])
    print('spread', [round(sqrt(1000 * served(b) * (1 - served(b))), 1) for b in BORDERS])
    print('tenths', [(round(a, 2), round(b, 2), round(b - a, 2)) for a, b in TENTHS])
    assert sum(m > 40 for m in EVENING) == 13 and COUNTS[1] == 665 and abs(log(.7706) + .2606) < 5e-5
    # a count that is 33 or more away from the mean 632.1: about 3.3 of 100 evenings
    chance = served(MEAN)
    tail = sum(exp(lgamma(1001) - lgamma(k + 1) - lgamma(1001 - k) + k * log(chance) + (1000 - k) * log(1 - chance))
               for k in range(1001) if abs(k - 1000 * chance) >= 32.87)
    assert .030 < tail < .036
    print('ready', [round(wait_ready(u), 2) for u in fair(GONG, 6)])
    print('longest', MEAN * log(BIG), wait(.9), wait(.5))
    # Oliver: 20u has the same mean
    print('oliver', [min(100, 100 * b / 20) for b in BORDERS], round(100 * (1 - served(20))))
    for u in fair(GONG, 1000):
        assert (wait(u) <= 10) == (u <= served(10)) and abs(served(wait(u)) - u) < 1e-12
