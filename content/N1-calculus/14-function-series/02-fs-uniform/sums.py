"""Every number of N1 14.2 that a reader can check: latecomers on the scraped board, the gorge with a rounded bottom, and the mole."""
from fractions import Fraction as F
from math import sin, sqrt


def scraped(n, x):
    """The height of the cliff board on day n."""
    return x**n


def gorge(n, x):
    """The height of the gorge board on day n. The plan is abs(x)."""
    return sqrt(x * x + 1 / n**2)


def mole(n, x):
    """The height of the board with the molehill on day n. The plan is 0."""
    return n * x / (1 + n * n * x * x)


def late(n, height):
    """The place whose height on day n is still the given one."""
    return height**(1 / n)


def ready(x, near):
    """The first day on which x**n is less than near."""
    n = 1
    while x**n >= near:
        n += 1
    return n


if __name__ == '__main__':
    assert [ready(x, F(1, 10)) for x in (F(1, 2), F(9, 10), F(99, 100), F(999, 1000))] == [4, 22, 230, 2302]
    assert [round(late(n, .1), 3) for n in (5, 22, 230, 2302)] == [.631, .901, .99, .999]
    # the gorge: the largest gap is 1/n, at the bottom
    gaps = [[round(gorge(n, x) - x, 3) for x in (0, .1, .5, 1)] for n in (1, 10, 100)]
    assert gaps == [[1, .905, .618, .414], [.1, .041, .01, .005], [.01, 0, 0, 0]]
    for n in range(1, 60):
        assert all(0 < gorge(n, k / 100) - abs(k / 100) <= 1 / n + 1e-12 for k in range(-100, 101)) and abs(gorge(n, 0) - 1 / n) < 1e-15
    assert 1 / 101 < .01 == 1 / 100
    # the shorter board, 0 to 0.9
    assert round(.9**44, 4) == .0097 and .9**43 > .01
    # the mole: (1 - u)**2 >= 0 gives u / (1 + u**2) <= 1/2
    assert [[round(mole(n, x), 3) for x in (.05, .2, .5, 1)] for n in (1, 5, 20, 100)] == [
        [.05, .192, .4, .5], [.235, .5, .345, .192], [.5, .235, .099, .05], [.192, .05, .02, .01]]
    assert all(mole(n, F(1, n)) == F(1, 2) for n in range(1, 50))
    assert all(mole(n, F(k, 200)) <= F(1, 2) for k in range(201) for n in range(1, 50))
    # the copy of the sine
    assert max(abs(sin(k / 1000) - (k / 1000 - (k / 1000)**3 / 6)) for k in range(501)) < .5**5 / 120 < .0003
    # two late models of the gorge are furthest apart at the bottom, days 100 and 400: 3/4 of a centimetre
    assert max(range(101), key=lambda k: gorge(100, k / 100) - gorge(400, k / 100)) == 0 and abs(gorge(100, 0) - gorge(400, 0) - .0075) < 1e-12
    assert round(.5**5 / 120, 5) == .00026
    # any two: |f_m - f_n| <= 1/m + 1/n
    assert all(abs(gorge(m, k / 50) - gorge(n, k / 50)) <= 1 / m + 1 / n + 1e-12 for m in range(1, 20) for n in range(1, 20) for k in range(51))
    # the questions
    assert max(k / 100 / 7 for k in range(101)) == 1 / 7
    assert (1000 / 1000, 1 / 1000) == (1, .001)
    print('ok')
