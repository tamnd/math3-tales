"""N1 17.2: the numbers of the snow that melts by its size, of the growing glass, of the tea and of the old trunk."""
from math import exp, log

HEAP, K = 1000, .1             # tonnes at the start, and the part of the heap that goes in a day
ROOM, HOT, EXCESS = 20, 90, 70
CARBON = 5730                  # years in which half of the carbon-14 goes
STEPS = (1, 2, 24)             # how often in the first day one looks again


def snow(t, start=HEAP):
    return start * exp(-K * t)


def glass(t):
    return exp(K * t)


def tea(t):
    """Degrees after t minutes: the excess over the room has the factor 6/7 in each five minutes."""
    return ROOM + EXCESS * (6 / 7)**(t / 5)


HALF = log(2) / K
COOL = log(7 / 6) / 5
AGE = CARBON * log(1 / .3) / log(2)
FIRST = [round(HEAP * (1 - K / n)**n, 1) for n in STEPS] + [round(snow(1), 1)]

if __name__ == '__main__':
    def slope(f, x, h=1e-5):
        return (f(x + h) - f(x - h)) / (2 * h)
    assert [round(snow(t), 1) for t in (0, 7, 14, 21, 28)] == [1000, 496.6, 246.6, 122.5, 60.8]
    assert [round(glass(t), 3) for t in (0, 7, 14, 21)] == [1, 2.014, 4.055, 8.166]
    assert all(abs(snow(t) * glass(t) - 1000) < 1e-9 for t in range(60))
    assert all(abs(slope(snow, t) + K * snow(t)) < 1e-5 and abs(slope(glass, t) - K * glass(t)) < 1e-5 for t in range(40))
    assert FIRST == [900, 902.5, 904.6, 904.8] and round(HEAP * (1 - K / 24)**24, 2) == 904.65
    assert round(HALF, 2) == 6.93 and all(abs(snow(t + HALF) / snow(t) - .5) < 1e-12 for t in (0, 3, 20))
    # under 10 tonnes after 46 days, 1 tonne after 69 days
    assert round(log(100) / K, 1) == 46.1 and round(log(1000) / K) == 69 and snow(46) > 10 > snow(47)
    assert [round(tea(t), 1) for t in (0, 5, 10, 15, 20)] == [90, 80, 71.4, 64.1, 57.8]
    assert round(COOL, 4) == .0308 and abs(tea(5) - 80) < 1e-12 and round(log(70 / 30) / COOL, 1) == 27.5 and round(tea(40)) == 40
    assert [round(v, 3) for v in (log(6 / 7), log(3 / 7))] == [-.154, -.847] and round(log(3 / 7) / log(6 / 7), 1) == 5.5
    assert round(log(.3) / log(.5), 2) == 1.74
    assert all(abs(slope(tea, t) + COOL * (tea(t) - ROOM)) < 1e-5 for t in range(1, 40))
    assert round(AGE) == 9953 and round(AGE / CARBON, 2) == 1.74 and .3 > .25 and .3 < .5
    # questions: 5 percent interest in 10 years, and y' = -3y with y(1) = 2
    assert [round(v, 5) for v in (1.05**10, (1 + .05 / 12)**120, exp(.5))] == [1.62889, 1.64701, 1.64872]
    assert round(log(2) / .05, 1) == 13.9
    assert abs(2 * exp(-3 * 0) - 2) == 0 and round(2 * exp(3), 1) == 40.2
    print('ok')
