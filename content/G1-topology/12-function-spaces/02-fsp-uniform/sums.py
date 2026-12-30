"""The numbers of G1 12.2: the moving mountain of the tide machines, the largest gap, and the three planks."""
from fractions import Fraction as Q
from math import pi, sin


def mountain(n, t):
    """The error in metres of tide machine n at the hour t: up to 1 at the hour 12/n, down to 0 at 24/n, and 0 after that."""
    if t <= Q(12, n):
        return Q(n) * t / 12
    return max(2 - Q(n) * t / 12, Q(0))


def first_good(t):
    """The first machine from which on the error at the hour t is 0."""
    n = 1
    while mountain(n, t) > 0:
        n += 1
    return n


TESTS = [8, 12, 18]
MACHINES = [1, 2, 3, 12]
WAIT = {t: first_good(t) for t in (24, 12, 8, 6, 4, 3, 2, 1)}
ROOT = [Q(1), Q(14, 10), Q(141, 100), Q(1414, 1000), Q(14142, 10000)]


def short_sine(x):
    return x - x ** 3 / 6 + x ** 5 / 120


if __name__ == '__main__':
    # Oliver's three tests: 0 from machine 3 on, for ever
    assert [[round(float(mountain(n, t)), 2) for t in TESTS] for n in MACHINES] == [[.67, 1, .5], [.67, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert all(mountain(n, t) == 0 for n in range(3, 500) for t in TESTS)
    # the largest error is 1 metre, at the hour 12/n: machine 12 at one o'clock, machine 720 one minute after midnight
    assert all(mountain(n, Q(12, n)) == 1 for n in range(1, 800))
    assert all(mountain(n, Q(k, 40)) <= 1 for n in range(1, 40) for k in range(961))
    assert Q(12, 12) == 1 and Q(12, 720) * 60 == 1 and mountain(5, 0) == 0
    # each single hour is good in the end: from machine 24/t on
    assert WAIT == {24: 1, 12: 2, 8: 3, 6: 4, 4: 6, 3: 8, 2: 12, 1: 24}
    # the largest gaps: x/n from 0, and x^n from its limit. For x^n the gap below 1 comes near to 1 and is never 1
    assert [Q(1, n) for n in (1, 2, 10, 100)] == [1, Q(1, 2), Q(1, 10), Q(1, 100)]
    assert [round(x ** 2, 3) for x in (.9, .99, .999)] == [.81, .98, .998]
    assert all((1 - 1e-9 / n) ** n > .99999 for n in (1, 10, 100, 1000))
    # on the part from 0 to 0.9 the largest gap is 0.9^n
    assert .9 ** 44 < .01 < .9 ** 43
    # the first plank breaks for x^44 at an input beside 1: the machine says more than 0.95, and the limit says 0
    assert round(.999 ** 44, 2) == .96
    # three planks of 1 centimetre
    assert 3 * Q(1, 3) == 1
    # the row 1, 1.4, 1.41 crowds round the root of 2, and no fraction is there
    assert all(r * r < 2 for r in ROOT) and 2 - ROOT[-1] ** 2 < Q(1, 10000)
    # the short formula for the sine, one error for all angles from 0 to a right angle
    gap = max(abs(short_sine(k * pi / 2000) - sin(k * pi / 2000)) for k in range(1001))
    assert .0045 < gap < .005
    # theorems of the handbook: the uniform limit of continuous maps is continuous, and C(X, Y) is complete if Y is
    print('ok')
