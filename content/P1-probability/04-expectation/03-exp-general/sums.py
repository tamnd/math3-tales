"""The numbers of P1 4.3: the lamp that is of both kinds, and the clock that only rounds down."""
from fractions import Fraction as F
from random import Random

DARK, SOME, FULL = F(20, 100), F(50, 100), F(30, 100)    # no light, out at an even time in 0 to 10, all ten hours
HOURS = 10
MEAN = SOME * 5 + FULL * HOURS


def clock(h, top=None):
    """The mean on a clock that shows only multiples of h hours, rounded down, and never more than top."""
    n = int(HOURS / F(h))
    show = [min(k * F(h), F(top)) if top is not None else k * F(h) for k in range(n + 1)]
    return sum(SOME / n * v for v in show[:n]) + FULL * show[n]


def table(h):
    """What the clock shows, with the lamps of a hundred that end there."""
    n = int(HOURS / F(h))
    out = {k * F(h): SOME * 100 / n for k in range(n)}
    out[F(0)] += DARK * 100
    out[F(HOURS)] = FULL * 100
    return out


def longer(x):
    """The chance that a lamp is still burning after x hours (x < 10)."""
    return FULL + SOME * F(HOURS - x) / HOURS


if __name__ == '__main__':
    assert MEAN == F(55, 10) and DARK + SOME + FULL == 1
    assert table(1)[0] == 25 and table(1)[3] == 5 and table(1)[10] == 30 and sum(table(1).values()) == 100
    assert sum(v * w for v, w in table(1).items()) == 525 and 5 * sum(range(10)) == 225 and 30 * 10 == 300
    assert [clock(F(1, 2 ** n)) for n in range(4)] == [F(525, 100), F(5375, 1000), F(54375, 10000), F(546875, 100000)]
    assert all(MEAN - clock(F(1, 2 ** n)) == F(1, 4) / 2 ** n for n in range(12))
    assert all(sum(v * w for v, w in table(h).items()) == 100 * clock(h) for h in (1, F(1, 2), F(1, 4)))
    # the clock of the lamp maker: thirds, ninths
    assert [round(float(clock(F(1, 3 ** n))), 3) for n in range(4)] == [5.25, 5.417, 5.472, 5.491]
    assert all(MEAN - clock(F(1, 3 ** n)) == F(1, 4) / 3 ** n for n in range(8))
    # the clock with a top mark: at stage n it shows eighths, ... and at most n hours
    stages = [clock(F(1, 2 ** n), n) for n in range(1, 13)]
    assert all(a <= b for a, b in zip(stages, stages[1:], strict=False)) and stages[-1] == MEAN - F(1, 4) / 2 ** 12
    # one lamp of 1.7 hours through the stages
    assert [min(F(n), F(int(F(17, 10) * 2 ** n), 2 ** n)) for n in range(1, 5)] == [1, F(3, 2), F(13, 8), F(27, 16)]
    # the bet against five hours: gains and losses
    gain, loss = SOME * F(1, 2) * F(5, 2) + FULL * 5, SOME * F(1, 2) * F(5, 2) + DARK * 5
    assert (gain, loss) == (F(2125, 1000), F(1625, 1000)) and gain - loss == F(1, 2) == MEAN - 5
    # the curve: jumps of 20 and 30 hundredths
    assert 1 - longer(F(0)) == DARK and longer(F(10)) == FULL and longer(F(5)) == F(55, 100)
    # the second way: a simulation with 200,000 lamps, start number 4
    rng, s = Random(4), 0.
    for _ in range(200_000):
        u = rng.random()
        s += 0 if u < .2 else 10 * rng.random() if u < .7 else 10
    assert abs(s / 200_000 - 5.5) < .03
    # think about it: the bus, and a lamp shop where nothing fails at once
    assert F(1, 2) * 0 + F(1, 2) * 5 == F(5, 2) and F(1, 3) * 5 != MEAN
    assert F(0 + 5 + 10, 3) == 5
    print('ok')
