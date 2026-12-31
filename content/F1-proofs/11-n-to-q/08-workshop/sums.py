"""The numbers of the workshop of F1 11: walks of remainders, the cup of beans, the A4 sheet, the puzzles."""
from fractions import Fraction as F
from math import gcd, sqrt
from random import Random


def walk(q, r=1):
    """The remainders of r : q up to the first one that comes twice (or 0), and the digits."""
    path, digits = [r], ''
    while path[-1] != 0 and path[-1] not in path[:-1]:
        digits += str(10 * path[-1] // q)
        path.append(10 * path[-1] % q)
    return path, digits


def cup(black, white, seed):
    """Draw two beans at a time until one colour is left."""
    rnd = Random(seed)
    while black and white:
        one, two = rnd.sample('b' * black + 'w' * white, 2)
        if one != two:
            black, white = black - 1, white - 1
    return black, white


if __name__ == '__main__':
    assert walk(7) == ([1, 3, 2, 6, 4, 5, 1], '142857') and walk(8) == ([1, 2, 4, 0], '125')
    assert walk(12) == ([1, 10, 4, 4], '083') and walk(13) == ([1, 10, 9, 12, 3, 4, 1], '076923')
    assert all(len(walk(q)[1]) <= q for q in range(2, 300))
    for seed in range(200):
        assert cup(9, 5, seed) == (4, 0) and cup(2, 6, seed) == (0, 4) and cup(11, 11, seed) == (0, 0)
    assert F(297, 210) == F(99, 70) and 99**2 == 9801 and 2 * 70**2 == 9800 and (F(7, 5) + F(10, 7)) / 2 == F(99, 70)
    assert round(210 * sqrt(2), 2) == 296.98 and 0 < 297 - 210 * sqrt(2) < 1 / 50 and F(297, 2) == 148.5
    plate = lambda n: 5 + 3 * n  # noqa: E731
    assert [plate(n) for n in range(5)] == [5, 8, 11, 14, 17] and plate(2 + 2) == 17
    assert [a - b for a, b in ((3, 8), (7, 2), (0, 5), (6, 11), (5, 0))] == [-5, 5, -5, -5, 5]
    assert F(3, 5) < F(3 + 2, 5 + 3) == F(5, 8) < F(2, 3)
    some = [(a, b) for b in range(1, 8) for a in range(-9, 10)]
    assert all(F(a, b) < F(a + c, b + d) < F(c, d) for a, b in some for c, d in some if F(a, b) < F(c, d))
    assert F(27, 99) == F(3, 11) and walk(11, 3) == ([3, 8, 3], '27')
    assert [q for q in range(2, 13) if walk(q)[0][-1] == 0] == [2, 4, 5, 8, 10] and gcd(0, 5) == 5
    assert F(-6, -9) == F(2, 3)
    print('11 workshop ok')
