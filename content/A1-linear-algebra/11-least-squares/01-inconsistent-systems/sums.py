"""The numbers of A1 11.1: three rulers, one rod, and the answer that misses them by the least."""
from math import isclose

HEARD = [10, 12, 11]
WILD = 110  # millimetres
WEIGHTS = [1, 4, 1]  # the equation 2x = 24 has misses two times as large, so squares four times as large


def residual(x, b=None):
    return [v - x for v in (b or HEARD)]


def area(x, b=None):
    return sum(r * r for r in residual(x, b))


def mean(b):
    return sum(b) / len(b)


def median(b):
    c = sorted(b)
    return (c[(len(c) - 1) // 2] + c[len(c) // 2]) / 2


def middle(b):
    return (min(b) + max(b)) / 2


def shouted():
    return sum(w * v for w, v in zip(WEIGHTS, HEARD, strict=True)) / sum(WEIGHTS)


BEST = mean(HEARD)
FOUR = [*HEARD, WILD]
CAPS = [(10, 1), (7, 4), (5.5, 5.5)]  # the rod and the cap

if __name__ == '__main__':
    assert BEST == 11 and area(BEST) == 2
    assert [(residual(x), sum(residual(x)), area(x)) for x in (10, 11, 12)] == [([0, 2, 1], 3, 5), ([-1, 1, 0], 0, 2), ([-2, 0, -1], -3, 5)]
    # the three mad rulers have the sum 0 too
    assert residual(11, [1, 21, 11]) == [-10, 10, 0] and mean([1, 21, 11]) == 11
    # the completed square, and no better answer near 11
    for k in range(-200, 201):
        x = 11 + k / 50
        assert isclose(area(x), 3 * (x - 11) ** 2 + 2, abs_tol=1e-9) and (k == 0 or area(x) > 2)
    assert {a + b for a, b in CAPS} == {11}
    # the fourth ruler
    assert mean(FOUR) == 35.75 and median(FOUR) == 11.5 and middle(FOUR) == 60
    assert median(HEARD) == middle(HEARD) == 11

    def far(x):
        return sum(abs(r) for r in residual(x, FOUR))
    assert far(11) == far(11.5) == far(12) < min(far(10.9), far(12.1), far(35.75))
    assert max(map(abs, residual(60, FOUR))) == 50
    # the ruler that counts four times
    assert shouted() == 11.5

    def loud(x):
        return (10 - x) ** 2 + (24 - 2 * x) ** 2 + (11 - x) ** 2
    assert all(loud(11.5) < loud(11.5 + d) for d in (-.5, -.01, .01, .5))
    # the brackets of the area
    assert all(area(x) == 3 * x * x - 66 * x + 365 == 3 * (x - 11) ** 2 + 2 for x in range(30))
    # think about it
    assert mean([10, 12, 11, 11]) == 11 and area(11, [10, 12, 11, 11]) == 2 and mean([10, 12, 12.5]) == 11.5
    print('ok')
