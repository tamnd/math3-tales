"""The numbers of tale 7.4. The names are for figs.py; run this file to test all of them."""
from fractions import Fraction

SMALL, LARGE = 5, 7           # two floors of 5 by 5 and one of 7 by 7
FLOORS = [(1, 1), (2, 3), (5, 7), (12, 17), (29, 41)]


def smaller(b, a):
    """From two floors with side b and one with side a: the side of the two bare corners and the side of the square that is covered twice."""
    return a - b, 2 * b - a


if __name__ == '__main__':
    assert min({14, 9, 3, 10, 6, 5}) == 3 and min(n for n in range(100) if n * n > 50) == 8 and 7 * 7 == 49 and 8 * 8 == 64
    assert [2 * b * b - a * a for b, a in FLOORS] == [1, -1, 1, -1, 1]
    assert [(2 * b * b, a * a) for b, a in FLOORS] == [(2, 1), (8, 9), (50, 49), (288, 289), (1682, 1681)]
    assert smaller(5, 7) == (2, 3) and smaller(12, 17) == (5, 7) and 3 * 3 - 2 * 2 * 2 == 1
    for b in range(1, 300):
        for a in range(1, 600):
            assert 2 * b * b != a * a
            c, d = smaller(b, a)
            assert d * d - 2 * c * c == 2 * b * b - a * a      # covered twice minus bare = laid minus wanted
    first = lambda n: min(d for d in range(2, n + 1) if n % d == 0)
    assert first(91) == 7 and 91 == 7 * 13 and first(97) == 97
    for n in range(2, 2000):
        p = first(n)
        assert all(p % d for d in range(2, p))
    assert Fraction(1, 2) / 2 == Fraction(1, 4)
    # side 3 is far off, and the number on the calculator is only near
    assert 2 * 3 * 3 == 18 == 4 * 4 + 2 == 5 * 5 - 7 and Fraction(7, 5) ** 2 == Fraction(49, 25)
    assert Fraction(141421356, 10 ** 8) ** 2 != 2 and 141421356 ** 2 < 2 * 10 ** 16 < 141421357 ** 2
    print('ok')
