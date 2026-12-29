"""Every number of A1 8.5 that a reader can check."""
from fractions import Fraction as F


def winch(v, right=2):
    """One turn after the storm: the left drum doubles and takes what is on the right, the right drum winds `right` times."""
    return (2 * v[0] + v[1], right * v[1])


def turns(v, n):
    out = [v]
    for _ in range(n):
        out.append(winch(out[-1]))
    return out


# before the storm, and the table with one foot on each drum
assert [6 * 2**n for n in range(3)] == [6, 12, 24]
table = turns((1, 1), 4)
assert table == [(1, 1), (3, 2), (8, 4), (20, 8), (48, 16)]
assert [F(a, 2**n) for n, (a, _) in enumerate(table)] == [1, F(3, 2), 2, F(5, 2), 3]
assert all(b == 2**n for n, (_, b) in enumerate(table))

# the power of the winch
for n in range(1, 12):
    for v in ((1, 0), (0, 1), (3, 5)):
        assert turns(v, n)[-1] == (2**n * v[0] + n * 2 ** (n - 1) * v[1], 2**n * v[1])

# the strip of cloth: 2 + 1/k for k = 10, 100, 1000
for k in (10, 100, 1000):
    r = 2 + F(1, k)
    assert winch((k, 1), r) == (r * k, r) and (k - (k - 1), 1) == (1, 1)
assert winch((10, 1), F(21, 10)) == (21, F(21, 10))
assert 40 * F(1, 1000) < F(1, 4)  # two streets under one shoe at the end of a pier of forty paces

# the sail
assert turns((0, 6), 2) == [(0, 6), (6, 12), (24, 24)]
ways = [(a, b, n) for a in range(25) for b in range(25) for n in range(1, 5) if turns((a, b), n)[-1] == (24, 24)]
assert ways == [(0, 6, 2), (6, 12, 1)]
assert winch(winch((F(-3, 2), 3))) == (6, 12) and winch((6, 12)) == (24, 24)

# the puzzles
assert (3 + 1, 3 * 1 - 1 * -1) == (4, 4)
assert (3 * 1 + 1 * -1, -1 * 1 + 1 * -1) == (2, -2)
assert 6 + 12 == 18
