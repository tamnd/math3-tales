"""Every number of G1 5.2 that a reader can check: the king, the pawns, and the road through the two Noughts."""
from fractions import Fraction as F


def garden(y, d):
    """The garden of a pawn at y when the king stands at -d: halfway to the king, and as far on the other side."""
    r = F(y+d, 2)
    return y-r, y+r


def covered(rugs, a, b):
    """True if open intervals cover the closed interval from a to b."""
    c = a
    while True:
        right = [q for p, q in rugs if p < c < q]
        if not right: return False
        c = max(right)
        if c > b: return True


def reach(n):
    """n pawns come as near as you like to this many steps, measured from the knob, where the king is one step away."""
    r = F(0)
    for _ in range(n):
        y = 2*r+1            # the garden of a pawn at y starts at (y-1)/2, so y must be a little less than this
        r = garden(y, 1)[1]
    return r


assert [reach(n) for n in range(1, 8)] == [3**n-1 for n in range(1, 8)] == [2, 8, 26, 80, 242, 728, 2186]
least = lambda length: next(n for n in range(1, 20) if reach(n) > length)
assert least(10) == 3 and least(100) == 5 and least(1000) == 7

# the king one hundredth away: five pawns, and the last one covers more than half of the string
five = [F(9, 10), F(9, 2), F(15), F(45), F(100)]
rugs = [garden(y, 1) for y in five]
assert covered(rugs, 0, 100) and not covered(rugs[:4], 0, 100) and not covered(rugs[1:], 0, 100)
assert 100-rugs[4][0] > 50 and five[0] < 1
king = min((y+1)/2 for y in five)
assert king == (five[0]+1)/2 and 0 < king < 1
assert all(-1+king <= p for p, _ in rugs)                    # the smallest garden of the king meets none of the five
assert garden(F(0), 1) == (F(-1, 2), F(1, 2))                 # a pawn on the knob covers little

# the picture and the game: the king 1 cm away from a line of 10 cm
three = [F(9, 10), F(9, 2), F(10)]
assert covered([garden(y, 1) for y in three], 0, 10)
assert least(F(10, 2)) == 2                                   # the king 2 cm away: two dots are enough

# the king on Upper Nought: a pawn at y > 0 never reaches 0, so the piece near Nether Nought stays bare
for y in (F(1), F(1, 2), F(1, 100), F(1, 10**6)):
    assert garden(y, 0)[0] == y/2 > 0

# two gardens round the two Noughts share the road up to the smaller one
a, b = F(1, 2), F(1, 10**6)
shared = [x for x in (F(1, 10**7), F(-1, 10**7)) if abs(x) < a and abs(x) < b]
assert len(shared) == 2

# puzzle 3: five points, four gardens for each point
assert 5-1 == 4
