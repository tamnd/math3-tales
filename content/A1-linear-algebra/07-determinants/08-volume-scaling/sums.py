"""The numbers of A1 7.8: the pond, its small squares, and the village on the table.

One square of the book is twenty paces a side, so it holds 400 square paces. The ring in the book holds 80 of them.
"""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def det(m):
    (a, b), (c, d) = m
    return a*d-b*c


GATE = ((3, 1), (1, 2))  # the columns are the wall (3, 1) and the old hedge (1, 2)
SIDE, R = 20, sqrt(80/pi)  # in paces
CX, CY = 14, 6  # the middle of the ring on the page
assert det(GATE) == 5 and isclose(pi*R*R, 80) and 10 < 2*R < 10.1
assert R < min(CX, CY, SIDE-CX, SIDE-CY)


def count(n):
    """Whole small squares inside the ring, and small squares that touch it, with n squares on a side of the page."""
    h, inside, touch = SIDE/n, 0, 0
    for a in range(n):
        for b in range(n):
            x, y = (a*h-CX, (a+1)*h-CX), (b*h-CY, (b+1)*h-CY)
            far = max(map(abs, x))**2+max(map(abs, y))**2
            near = sum(0 if s[0] < 0 < s[1] else min(map(abs, s))**2 for s in (x, y))
            inside += far <= R*R
            touch += near < R*R
    return inside, touch


assert (count(10), count(20), count(40)) == ((12, 32), (60, 104), (284, 368))
last = (0, 10**9)
for n in (10, 20, 40, 80, 160):
    low, high = (c*(SIDE/n)**2*5 for c in count(n))
    assert last[0] < low < 400 < high < last[1]
    last = low, high
    print(f'{n:3} squares a side: the pond has between {low:.0f} and {high:.0f} square paces')
assert [c*5 for c in count(20)] == [300, 520] and [c*5/4 for c in count(40)] == [355, 460]

# The egg on the hill: walk round the ring, go through the gate, and measure the longest and the shortest way across.
half = [sqrt((3*x+y)**2+(x+2*y)**2) for x, y in ((R*cos(t*pi/5000), R*sin(t*pi/5000)) for t in range(5000))]
assert isclose(pi*max(half)*min(half), 400, rel_tol=1e-6) and round(2*max(half), 1) == 36.5 and round(2*min(half)) == 14
assert round(pi*18.25*7) == 401

# The middle of the pond, in the field of today: wall (3, 1), hedge (4, 3). The ring stays between the four sides.
for t in range(360):
    x, y = (CX+R*cos(t*pi/180))/SIDE, (CY+R*sin(t*pi/180))/SIDE
    assert 0 < x-y < 1 and 0 < y < 1
    hill = (3*x+y, x+2*y)
    assert isclose(hill[0], 3*(x-y)+4*y) and isclose(hill[1], (x-y)+3*y)
assert 5-1 == 4 and F(4, 2) == 2

# The village on the table.
assert [2**n for n in (1, 2, 3, 10)] == [2, 4, 8, 1024]
s = F(9, 10)
assert [s**n for n in (1, 2, 3)] == [F(9, 10), F(81, 100), F(729, 1000)]
assert round(float(s**10), 3) == .349 and round(float(s**100), 7) == 2.66e-05
assert 9-10*s**3 == F(171, 100)  # mugs on the floor
assert .06 < 2500*float(s**100) < .07  # ten mugs of a quarter of a litre, in millilitres: about one drop

# Puzzles, home and cards.
assert det(((2, 0), (1, 3))) == 6 and det(((2, 0), (1, 1))) == 2
assert (3**2, 3**3) == (9, 27)
FISH = [(1, 2), (2, 3), (4, 3), (5, 2), (6, 3), (6, 1), (5, 2), (4, 1), (2, 1)]


def area(p):
    return abs(sum(a*d-b*c for (a, b), (c, d) in zip(p, p[1:]+p[:1], strict=True)))/2


assert area(FISH) == 7 and area([(2*x+y, y) for x, y in FISH]) == 14
assert 8**3 == 512 and 1000-512 == 488
assert 12**3 == 1728 and 1728-1724 == 4 and (9**2, 9**3) == (81, 729)
print('ok')
