"""Every number of G1 5.1 that a reader can check."""
from fractions import Fraction as F


def bare(rugs):
    """The bare parts of the open interval (0, 1) under open rugs, as pairs (left, right). A pair with equal ends is one bare point."""
    out, end = [], F(0)
    for a, b in sorted(rugs):
        if a >= end and not (a == end == 0):
            out.append((end, a))
        end = max(end, b)
    if end < 1:
        out.append((end, F(1)))
    return out


def rug(n):
    return F(1, n + 1), F(1)


assert [rug(n)[0] for n in (1, 2, 3)] == [F(1, 2), F(1, 3), F(1, 4)]
assert rug(1000)[0] == F(1, 1001) < F(1, 1000)                       # the thousandth rug covers the point 0.001
for kept, piece in ((5, F(1, 6)), (100, F(1, 101)), (10**6, F(1, 1000001))):
    assert rug(kept)[0] == piece
assert bare([rug(n) for n in range(1, 101)]) == [(0, F(1, 101))]     # a hundred rugs leave one piece, at 0
assert bare([rug(100)]) == bare([rug(n) for n in range(1, 101)])     # and the last rug alone does the same work

# the string with its ends: the rug at 0 reaches 1/100 past the knob, the rug at 1 does the same
zero, one = (F(-1, 100), F(1, 100)), (F(99, 100), F(101, 100))
assert bare([zero, rug(100), one]) == []
assert bare([zero, rug(99), one]) == [(F(1, 100), F(1, 100))]        # exactly one bare point
assert len([rug(n) for n in range(1, 101)] + [zero, one]) == 102
assert min(n for n in range(1, 2000) if rug(n)[0] < F(1, 1000)) == 1000   # the question under the play

# puzzle 3: a line of 10 cm, open rugs 2 cm wide with the middle on the line
def covers(middles):
    parts, end = sorted((m - 1, m + 1) for m in middles), None
    if not parts[0][0] < 0:
        return False
    end = parts[0][1]
    for a, b in parts[1:]:
        if a >= end:
            return False
        end = max(end, b)
    return end > 10


assert covers([F(i * 19, 10) + F(1, 4) for i in range(6)])
assert 5 * 2 <= 10                                                   # five rugs cannot reach past both ends
