"""The numbers of tale 9.1: the horn, Oliver's secret curve, the wave, and the curve 1/(1-x). The drawings import them."""
from fractions import Fraction as F
from math import exp, factorial, sin


def horn(n, x):
    """The copy of the horn e^x with powers up to n, nail at 0."""
    return sum(x**k / factorial(k) for k in range(n + 1))


def wave(n, x):
    """The copy of the wave sin x with powers up to n."""
    return sum((-1) ** (k // 2) * x**k / factorial(k) for k in range(1, n + 1, 2))


def steep(n, x):
    """The copy of 1/(1-x)."""
    return sum(x**k for k in range(n + 1))


def cube(n, x):
    """The copy of x^3 with powers up to n, nail at 1."""
    return sum(c * (x - 1) ** k for k, c in enumerate((1, 3, 3, 1)[:n + 1]))


def reach(n, line=.01):
    """How far to the right the copy of the horn stays within a pencil line."""
    lo, hi = 0.0, 5.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if exp(mid) - horn(n, mid) < line else (lo, mid)
    return lo


def left(n, line=.01):
    """How far to the left it stays within a pencil line. No farther than the needle, two units."""
    k = 0
    while k < 2000 and abs(exp(-k / 1000) - horn(n, -k / 1000)) < line:
        k += 1
    return k / 1000


REACH = {n: round(10 * reach(n), 1) for n in (1, 2, 3, 4, 5, 7)}  # centimetres
LEFT = {n: round(10 * left(n), 1) for n in (1, 2, 3, 5, 7)}

if __name__ == '__main__':
    assert round(exp(1), 3) == 2.718 and round(exp(-1), 3) == .368 and round(exp(-2), 3) == .135
    assert [round(horn(n, 1), 3) for n in range(1, 6)] == [2, 2.5, 2.667, 2.708, 2.717]
    assert [round(horn(n, -1), 3) for n in range(1, 6)] == [0, .5, .333, .375, .367]
    assert REACH == {1: 1.4, 2: 3.8, 3: 6.8, 4: 10.0, 5: 13.4, 7: REACH[7]} and REACH[7] > 10
    # both ends within a pencil line, one millimetre: not yet with 6, but with 7
    assert abs(horn(6, -2) - exp(-2)) > .01 > abs(horn(7, -2) - exp(-2)) and abs(horn(7, 1) - exp(1)) < .01
    assert all(abs(horn(7, i / 100) - exp(i / 100)) < .01 for i in range(-200, 101))
    # Oliver takes the whole square: too high by almost as much as the straight copy is too low
    assert round(exp(.1), 3) == 1.105 and round(exp(.1) - 1.1, 4) == .0052 and round(1.11 - exp(.1), 4) == .0048
    assert round(exp(.1) - horn(2, .1), 4) == .0002
    # the numbers at the nail: (d/dx)^k of x^j at 0 is k! for j = k and else 0
    for j in range(7):
        for k in range(7):
            c, p = 1, j
            for _ in range(k):
                c, p = c * p, p - 1
            assert (c if p == 0 else 0) == (factorial(k) if j == k else 0)
    # Oliver's secret curve x^3, nail at 1
    x = F(-7, 3)
    for _ in range(12):
        x += F(5, 7)
        assert cube(3, x) == x**3
    assert [F(a, factorial(k)) for k, a in enumerate((1, 3, 6, 6))] == [1, 3, 3, 1]
    # the third order
    half = F(1, 2)
    assert [steep(n, half) for n in range(1, 5)] == [F(3, 2), F(7, 4), F(15, 8), F(31, 16)]
    assert [steep(n, 2) for n in range(1, 5)] == [3, 7, 15, 31] and F(1, 1 - 2) == -1
    for x in (half, F(2), F(-3, 5), F(9, 4)):
        for n in range(6):
            assert 1 / (1 - x) - steep(n, x) == x ** (n + 1) / (1 - x)
    assert 2 - steep(3, half) == F(1, 8) and -1 - steep(3, 2) == -16
    assert abs(wave(7, 2) - sin(2)) < .002 and wave(4, 1.3) == wave(3, 1.3)
    print('ok')
