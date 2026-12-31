"""N1 17, workshop: the hook and the chain, the bottle that runs empty, spoons on a rubber band, and the puzzles."""
from math import cos, exp, log, pi, sin, sqrt

GOAL = 5             # the chain hangs in the grating, 5 m from the south wall
STEPS = (1, .5, .25)


def way(start, x):
    """The true way of a loose cork in the basin with the rule y' = y - x."""
    return x + 1 + (start - 1) * exp(x)


def steps(start, h):
    """Euler's broken line over the 3 m of the basin."""
    points, x, y = [(0, start)], 0, start
    for _ in range(round(3 / h)):
        x, y = x + h, y + h * (y - x)
        points.append((x, y))
    return points


def drop(h):
    """The start for which the broken line with the step h arrives at the chain."""
    return 1 + 1 / (1 + h) ** (3 / h)


def bottle(t):
    """h' = -2 sqrt(h) in centimetres and minutes, from 16 cm."""
    return max(4 - t, 0) ** 2


def basin(t):
    """The basin: 64 cm at first, 49 cm after five minutes."""
    return max(8 - t / 5, 0) ** 2


def spoon(n, t, size=1):
    """Ten swings of one spoon take 5 seconds; n spoons swing slower by the root of n."""
    return size * cos(2 * pi * t / (.5 * sqrt(n)))


if __name__ == '__main__':
    def slope(f, x, h=1e-6):
        return (f(x + h) - f(x - h)) / (2 * h)
    # 1. the hook and the chain
    assert [round(drop(h), 3) for h in STEPS] == [1.125, 1.088, 1.069]
    assert all(abs(steps(drop(h), h)[-1][1] - GOAL) < 1e-9 for h in STEPS)
    assert [round(way(drop(h), 3), 2) for h in STEPS] == [6.51, 5.76, 5.38]
    assert round(1 + exp(-3), 3) == 1.050 and round(way(1.05, 3), 2) == 5.00
    assert round(way(1.05, 3) - way(1.04, 3), 2) == .20 and round(1.51 / 20, 3) in (.075, .076)
    good = [k / 100 for k in range(80, 131) if abs(way(k / 100, 3) - GOAL) <= .1]
    assert good == [1.05]
    # 2. the bottle and the basin
    assert [bottle(k / 2) for k in range(9)] == [16, 12.25, 9, 6.25, 4, 2.25, 1, .25, 0]
    assert all(abs(slope(bottle, t) + 2 * sqrt(bottle(t))) < 1e-5 for t in (.5, 1, 3))
    assert round(16 / 7.5, 1) == 2.1 and round(4 - sqrt(8), 1) == 1.2
    assert [basin(t) for t in (0, 5, 10, 20, 40)] == [64, 49, 36, 16, 0] and round(64 / 3) == 21
    # 3. the spoons
    assert [round(10 * .5 * sqrt(n), 1) for n in (1, 2, 4)] == [5.0, 7.1, 10.0]
    # puzzle 2: tea from 80 degrees in a room of 20
    def tea(t):
        return 20 + 60 * 2 ** (-t / 10)
    assert [tea(t) for t in (0, 10, 20, 30)] == [80, 50, 35, 27.5] and round(10 * log(60, 2)) == 59
    # puzzle 3
    def ball(x):
        return 1 / (1 - x * x)
    assert all(abs(slope(ball, x) - 2 * x * ball(x) ** 2) < 1e-4 for x in (0, .3, .8))
    # puzzle 4
    def salt(t):
        return 20 - 20 * exp(-t / 10)
    assert salt(0) == 0 and all(abs(slope(salt, t) - 2 + salt(t) / 10) < 1e-6 for t in (1, 5, 20)) and round(10 * log(2), 1) == 6.9
    # puzzle 5
    def pole(t):
        return 3 * cos(2 * t) + 4 * sin(2 * t)
    assert pole(0) == 3 and abs(slope(pole, 0) - 8) < 1e-6 and 4 * 3 ** 2 + 8 ** 2 == 100 and round(max(pole(k / 1000) for k in range(3200)), 3) == 5
    # puzzle 7: factors of one step for y' = -10y
    assert [round(1 - 10 * h, 2) for h in (.05, .1, .3)] == [.5, 0, -2] and round(exp(-.5), 2) == .61 and round(exp(-1), 2) == .37
    # the next door: half of the rest each hour, from 200 metres at five in the morning
    assert round(200 * 100 / 2 ** 13, 1) == 2.4
    print('ok')
