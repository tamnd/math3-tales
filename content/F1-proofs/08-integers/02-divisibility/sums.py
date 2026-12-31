"""The numbers of F1 8.2. A test of many cases is not a proof. The proofs stand in the tale."""
from itertools import product

SHORT, LONG = 24, 36
RODS = (2, 3, 4, 5, 6, 8, 9, 12)


def fits(a, b):
    """a divides b: b = a * k for an integer k."""
    return b == 0 if a == 0 else b % a == 0


TABLE = [[a] + [fits(a, stone) for stone in (SHORT, LONG, LONG + SHORT, LONG - SHORT)] for a in RODS]
DIVISORS = [a for a in range(1, 13) if fits(a, 12)]

if __name__ == '__main__':
    near = range(-24, 25)
    for a, b in product(near, repeat=2):
        assert fits(a, b) == any(b == a * k for k in range(-24, 25))
        assert fits(a, b) == fits(-a, b) == fits(a, -b)
        if b and fits(a, b):
            assert abs(a) <= abs(b)
        if fits(a, b) and fits(b, a):
            assert a in (b, -b)
    for a, b, c in product(range(-12, 13), repeat=3):
        if fits(a, b) and fits(a, c):
            assert fits(a, b + c) and fits(a, b - c) and fits(a, 3 * b - 7 * c)
        if fits(a, b) and not fits(a, c):
            assert not fits(a, b + c)
        if fits(a, b) and fits(b, c):
            assert fits(a, c)
    assert DIVISORS == [1, 2, 3, 4, 6, 12]
    assert TABLE == [[2, True, True, True, True], [3, True, True, True, True], [4, True, True, True, True], [5, False, False, True, False],
                     [6, True, True, True, True], [8, True, False, False, False], [9, False, True, False, False], [12, True, True, True, True]]
    assert 24 == 6 * 4 and 36 == 6 * 6 and 60 == 6 * 10 == 5 * 12 and 12 == 6 * 2
    assert all(fits(a, 0) for a in near) and [b for b in near if fits(0, b)] == [0]
    assert [a for a in range(1, 26) if fits(a, 24) and fits(a, 25)] == [1]
    assert fits(7, 749) and 749 == 700 + 49 and not fits(7, 752) and 752 == 749 + 3
    assert fits(6, 4 * 9) and not fits(6, 4) and not fits(6, 9)
    assert 215 + 10 == 2 * (102.5 + 10) == 3 * (65 + 10) == 225
