"""The numbers of A2 6.2: the two doors in the attic, and the parcels that are cut between them."""
import sys
from itertools import product
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, columns, less, mul, one, power, rank, ranks

P = ((1, 1, 1), (-1, 3, 1), (0, 0, 3))
KNIFE = power(less(P, 2), 2)                      # the part for door 3
PARCELS = ((1, 1, 0), (2, 2, 2), (1, 2, 1), (4, 7, 3))
BASIS = columns((1, 1, 0), (0, 1, 0), (1, 1, 1))
NEW = ((2, 1, 0), (0, 2, 0), (0, 0, 3))


def cut(v):
    """The part of v behind door 2 and the part behind door 3."""
    three = at(KNIFE, v)
    return tuple(a - b for a, b in zip(v, three, strict=True)), three


def vanished(a, number, beats=3):
    return [len(a) - r for r in ranks(less(a, number), beats)]


if __name__ == '__main__':
    assert less(P, 2) == ((-1, 1, 1), (-1, 1, 1), (0, 0, 1)) and KNIFE == ((0, 0, 1),) * 3
    other = mul(less(P, 1), less(P, 3))
    assert other == ((-1, 0, 1), (0, -1, 1), (0, 0, 0))
    # the recipe (t - 2)^2 - (t - 1)(t - 3) is 1, first for numbers and then with the plate
    assert all((t - 2) ** 2 - (t - 1) * (t - 3) == 1 for t in range(-5, 6))
    assert tuple(tuple(a - b for a, b in zip(r, q, strict=True)) for r, q in zip(KNIFE, other, strict=True)) == one(3)
    assert mul(less(P, 3), KNIFE) == ((0, 0, 0),) * 3  # the recipe of the plate gives 0
    for v in product(range(-3, 4), repeat=3):
        two, three = cut(v)
        x, y, z = v
        assert two == (x - z, y - z, 0) and three == (z, z, z)
        assert tuple(-c for c in at(other, v)) == two
        assert at(less(P, 2), at(less(P, 2), two)) == (0, 0, 0) and at(less(P, 3), three) == (0, 0, 0)
        assert (at(power(less(P, 2), 2), v) == (0, 0, 0)) == (z == 0)
        assert (at(less(P, 2), v) == (0, 0, 0)) == (z == 0 and x == y)
        assert (at(less(P, 3), v) == (0, 0, 0)) == (x == y == z)
    assert [cut(v) for v in PARCELS] == [((1, 1, 0), (0, 0, 0)), ((0, 0, 0), (2, 2, 2)), ((0, 1, 0), (1, 1, 1)), ((1, 4, 0), (3, 3, 3))]
    assert at(P, (1, 2, 1)) == (4, 6, 3)
    # the characteristic polynomial (t - 2)^2 (t - 3), by determinants at more places than its degree
    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    assert all(-det(less(P, t)) == (t - 2) ** 2 * (t - 3) for t in range(-5, 6))
    assert vanished(P, 2) == [0, 1, 2, 2] and vanished(P, 3) == [0, 1, 1, 1]
    assert rank(BASIS) == 3 and mul(P, BASIS) == mul(BASIS, NEW)
    assert at(P, (0, 1, 0)) == (1, 3, 0) and at(P, (1, 1, 0)) == (2, 2, 0) and at(P, (1, 1, 1)) == (3, 3, 3)
    # ten beats of the parcel (1, 2, 1), part by part and with the plate
    a, b = at(power(P, 10), (0, 1, 0)), at(power(P, 10), (1, 1, 1))
    assert a == (5120, 6144, 0) and b == (59049,) * 3 and at(power(P, 10), (1, 2, 1)) == (64169, 65193, 59049)
    assert 10 * 2 ** 9 == 5120 and 2 ** 10 + 5120 == 6144 and 3 ** 10 == 59049
    # question 1: the plate with the rows 1 1 0, 0 1 0, 0 0 4, and question 3
    q = ((1, 1, 0), (0, 1, 0), (0, 0, 4))
    assert vanished(q, 1) == [0, 1, 2, 2] and vanished(q, 4) == [0, 1, 1, 1]
    d = ((2, 0, 1), (0, 2, 1), (0, 0, 3))
    assert vanished(d, 2) == [0, 2, 2, 2] and vanished(d, 3) == [0, 1, 1, 1] and at(d, (1, 1, 1)) == (3, 3, 3)
    print('ok')
