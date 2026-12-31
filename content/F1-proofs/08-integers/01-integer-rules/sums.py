"""The numbers of F1 8.1. A test of many cases is not a proof. The proofs stand in the tale."""
from fractions import Fraction
from itertools import product

NEAR = range(-9, 10)
STEPS = [(n, -2 * n) for n in (3, 2, 1, 0, -1, -2, -3)]  # n and (-2) times n
HALVES = [Fraction(1, 2 ** k) for k in range(1, 6)]

if __name__ == '__main__':
    for a, b, c in product(NEAR, repeat=3):
        assert a + b == b + a and a * b == b * a
        assert (a + b) + c == a + (b + c) and (a * b) * c == a * (b * c)
        assert a * (b + c) == a * b + a * c
        if a < b:
            assert (a * c < b * c) == (c > 0) and (a * c > b * c) == (c < 0)
        if a and a * b == a * c:
            assert b == c
    for a, b in product(NEAR, repeat=2):
        assert a * 0 == 0 and (-a) * (-b) == a * b and abs(a * b) == abs(a) * abs(b)
        assert (a * b == 0) == (a == 0 or b == 0)
        assert [a > 0, a == 0, -a > 0].count(True) == 1
        assert not a or a * a > 0
    assert [v for _, v in STEPS] == [-6, -4, -2, 0, 2, 4, 6]
    assert (-2) * (3 + (-3)) == 0 == (-2) * 3 + (-2) * (-3)
    assert 0 * 2 == 0 * 5
    assert (-3) * (-3) == 9 > -3 and not -3 > 1
    assert [x for x in range(-50, 51) if x * x > x and not x > 1] == list(range(-50, 0))
    assert not [s for s in range(-50, 51) if 0 < s < 1]
    assert all(b == a * a or a * a < a for a, b in zip(HALVES[:-1], HALVES[1:], strict=True))
    assert all(0 < s * s < s for s in HALVES)
