"""Every number of A1 2.4 that a reader can check. A pair is (price of a bun, price of a tart) in coins."""
from fractions import Fraction as F


def fits(p, *receipts):
    """Does the pair p fit every receipt (buns, tarts, coins)?"""
    return all(a * p[0] + b * p[1] == c for a, b, c in receipts)


SMALL, LARGE, WRONG, THIRD = (1, 1, 10), (2, 2, 20), (2, 2, 21), (2, 1, 16)
half = F(1, 2)

# all the claims fit both receipts, and so does everything on the line
for p in ((6, 4), (5, 5), (7, 3), (8, 2), (0, 10), (10, 0), (12, -2), (F(13, 2), F(7, 2)), (F(27, 4), F(13, 4)), (F(101, 10), F(-1, 10))):
    assert fits(p, SMALL, LARGE) and p[1] == 10 - p[0]
assert not fits((6, 5), SMALL) and not fits((4, 4), SMALL)
# the second receipt less twice the first leaves nothing but noughts
assert tuple(q - 2 * p for p, q in zip(SMALL, LARGE, strict=True)) == (0, 0, 0)
# Alice's five calculations: also half the large one from the small one
assert tuple(p - half * q for p, q in zip(SMALL, LARGE, strict=True)) == (0, 0, 0)
# halfway between two answers there is a third one, and halfway again a fourth
assert ((6 + 7) * half, (4 + 3) * half) == (F(13, 2), F(7, 2)) and ((F(13, 2) + 7) * half, (F(7, 2) + 3) * half) == (F(27, 4), F(13, 4))
# the difference of two answers costs nothing on both receipts
for p in ((7, 3), (5, 5), (F(13, 2), F(7, 2))):
    d = (p[0] - 6, p[1] - 4)
    assert d[0] == -d[1] and fits(d, (1, 1, 0), (2, 2, 0))
# the receipt over 21 leaves nought equals one, and without the bag it fits again
assert tuple(q - 2 * p for p, q in zip(SMALL, WRONG, strict=True)) == (0, 0, 1) and 21 - 1 == 20
assert not any(fits((F(n, 4), 10 - F(n, 4)), SMALL, WRONG) for n in range(-40, 80))
# a receipt of another shape leaves one answer: the old price
assert [p for p in ((x, 10 - x) for x in range(-20, 30)) if fits(p, SMALL, THIRD)] == [(6, 4)]
# whole coins, no price below nought: eleven answers
assert len([x for x in range(-50, 60) if x >= 0 and 10 - x >= 0]) == 11

# puzzles
assert all(fits((5 - 2 * t, t), (1, 2, 5), (3, 6, 15)) for t in (-1, 0, half, 1, 2, 7))
assert [(x, y) for x in range(1, 20) for y in range(1, 20) if fits((x, y), (1, 2, 5))] == [(1, 2), (3, 1)]
assert (3 * 1, 3 * 1, 3 * 10) == (3, 3, 30)
for t in (0, 1, half, -3):
    x, y, z = 5 - 2 * t, 3 + t, t
    assert x + 2 * z == 5 and y - z == 3
assert (5 - 2, 3 + 1, 1) == (3, 4, 1)
# the strip of paper: 10 cm, one cut; twice the left piece and once the right one measure 16 cm only for the cut at 6
assert [c for c in range(11) if 2 * c + (10 - c) == 16] == [6]
# the hundred fowls: whole numbers, one hundred birds, one hundred qian
assert [(c, h, 100 - c - h) for c in range(1, 21) for h in range(1, 34) if 15 * c + 9 * h + (100 - c - h) == 300] == [(4, 18, 78), (8, 11, 81), (12, 4, 84)]
print('ok')
