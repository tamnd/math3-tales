"""Numbers of the workshop of G1 Chapter 12: the four rows of the play, the wrinkle, the telephone and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import floor
from random import Random

STRIP = F(1, 10)  # Half the height of the glass strip.
INPUT = F(1, 2)


def shrink(n, x):
    return x / n


def power(n, x):
    return x**n


def mountain(n, x):
    """The mountain of Tale 12.4: the top 1 at 1/n, and 0 from 2/n on."""
    return max(0, 1 - abs(n * x - 1))


SHOWN = [1, 2, 5, 10, 40]
AT_HALF = {f.__name__: [f(n, INPUT) for n in SHOWN] for f in (shrink, power, mountain)}
FROM = {'shrink': next(n for n in range(1, 99) if F(1, n) <= STRIP), 'cut': next(n for n in range(1, 99) if F(9, 10)**n <= STRIP)}

HIGH, HALF, SPOON = 2, 4, 45  # The wrinkle in centimetres: its height, half of its width, and the second spoon. The first spoon lies at 0.


def towel(k, x):
    """The height of the towel at x after k pushes of 10 cm."""
    return max(F(0), HIGH * (1 - F(abs(x - 10 * k), HALF)))


PUSHES = [1, 2, 3, 4, 5, 6]
AT_30 = [towel(k, 30) for k in PUSHES]
BETWEEN = [max(towel(k, x) for x in range(SPOON + 1)) for k in PUSHES]


def corners(heights):
    """The nearest corner at each line of the paper. The heights are in squares."""
    return [floor(h + .5) for h in heights]


SECRET = [0, .8, 1.7, 1.9, 1.1]  # The line of the example, at the five upright lines of the paper.
WORDS = [b - a for a, b in zip(corners(SECRET), corners(SECRET)[1:], strict=False)]


def bump(n):
    """The largest value of x^n (1 - x); it stands at n/(n + 1)."""
    x = F(n, n + 1)
    return x**n * (1 - x)


if __name__ == '__main__':
    assert AT_HALF['shrink'] == [F(1, 2), F(1, 4), F(1, 10), F(1, 20), F(1, 80)] and AT_HALF['mountain'] == [F(1, 2), 1, 0, 0, 0]
    assert [round(float(v), 4) for v in AT_HALF['power']] == [.5, .25, .0312, .001, 0]
    assert mountain(3, INPUT) > 0 and all(mountain(n, INPUT) == 0 for n in range(4, 99))
    assert FROM == {'shrink': 10, 'cut': 22} and round(.9**21, 3) == .109 and round(.9**22, 3) == .098
    for n in range(1, 41):
        assert mountain(n, F(1, n)) == 1 and max(mountain(n, F(i, 200)) for i in range(201)) <= 1
        assert F(9999, 10000)**n > F(99, 100)  # No largest miss: the powers come as near to 1 as one likes.
    assert AT_30 == [0, 0, 2, 0, 0, 0] and BETWEEN == [2, 2, 2, 2, 0, 0]
    assert WORDS == [1, 1, 0, -1] and all(abs(b - a) <= 1 for a, b in zip(SECRET, SECRET[1:], strict=False)) and len(list(product((1, 0, -1), repeat=4))) == 81
    rng = Random(3)
    for _ in range(2000):  # The telephone: on lines that keep the rule the drawing is never more than one square off.
        h = [0.0]
        for _ in range(40):
            h.append(h[-1] + rng.choice((-.1, .1, rng.uniform(-.1, .1))))
        z = corners([h[10 * k] + 1e-12 for k in range(5)])
        assert all(abs(b - a) <= 1 for a, b in zip(z, z[1:], strict=False))
        assert all(abs(h[i] - (z[i // 10] + (z[min(i // 10 + 1, 4)] - z[i // 10]) * (i % 10) / 10)) <= 1 + 1e-9 for i in range(41))
    # The puzzles.
    assert F(1, 50) == F(2, 100) and F(8, 400) == F(2, 100) and F(1, 49) > F(2, 100)
    assert all(bump(n) <= F(1, n + 1) and all(F(i, 100)**n * (1 - F(i, 100)) <= bump(n) for i in range(101)) for n in range(1, 30))
    assert bump(1) == F(1, 4) and round(float(bump(3)), 3) == .105 and round(float(bump(4)), 3) == .082
    assert all((x + F(1, n))**2 - x**2 == F(2 * x, n) + F(1, n * n) for n in (1, 10, 100) for x in range(11))
    assert F(20, 100) + F(1, 100**2) == F(2001, 10000)
    assert all(max(0, 1 - n * F(1, 2 * n)) == F(1, 2) for n in range(1, 50))
    print('ok')
