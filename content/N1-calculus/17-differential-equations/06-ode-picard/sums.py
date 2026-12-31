"""N1 17.6: a bucket with a hole, the film of it run backwards, guesses for y' = y, and the box for y' = y^2."""
from math import exp, factorial, sqrt, tan

STARTS = {'alice': 0, 'oliver': 2, 'abel': 4}


def bucket(t):
    """h' = -2 sqrt(h) from 36 cm, in minutes: empty after 6."""
    return max(6 - t, 0) ** 2


def film(t, start):
    """y' = 2 sqrt(y), y(0) = 0: nothing until the start, and then a parabola."""
    return max(t - start, 0) ** 2


def guess(n, t):
    """The n-th guess for y' = y, y(0) = 1."""
    return sum(t ** k / factorial(k) for k in range(n + 1))


def ball(t):
    return 1 / (1 - t)


if __name__ == '__main__':
    def slope(f, x, h=1e-6):
        return (f(x + h) - f(x - h)) / (2 * h)
    assert [bucket(t) for t in (0, 1, 2, 3, 4, 5, 6)] == [36, 25, 16, 9, 4, 1, 0]
    assert all(abs(slope(bucket, t) + 2 * sqrt(bucket(t))) < 1e-5 for t in (.5, 2, 5, 7))
    assert [[film(t, s) for t in (0, 2, 4, 6)] for s in STARTS.values()] == [[0, 4, 16, 36], [0, 0, 4, 16], [0, 0, 0, 4]]
    for s in STARTS.values():
        assert all(abs(slope(lambda t, s=s: film(t, s), t) - 2 * sqrt(film(t, s))) < 1e-5 for t in (.5, 2, 3, 4, 5))
    # the rope that is missing: the difference of the rule by the difference of the heights
    assert [round(2 * sqrt(y) / y, 6) for y in (1, .01, .0001)] == [2, 20, 200]
    # guesses at t = 1
    assert [round(guess(n, 1), 4) for n in range(6)] == [1, 2, 2.5, 2.6667, 2.7083, 2.7167]
    assert round(exp(1), 4) == 2.7183
    assert [round(guess(n + 1, 1) - guess(n, 1), 4) for n in range(4)] == [1, .5, .1667, .0417]
    # two corks 20 cm apart after 3 m, with the rope 1
    assert round(.2 * exp(3), 1) == 4
    # the box around the start (0, 1), one wide and one high: the rule is at most 4 there
    assert max(y * y for y in (0, 1, 2)) == 4 and 1 / 4 == .25 and round(ball(.25), 2) == 1.33
    # the questions
    assert min(1, 1 / 2) == .5 and tan(.5) < 1
    print('ok')
