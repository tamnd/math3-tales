"""The numbers of A1 7.7: the well between the wall and the old hedge, three fields, and the race for ten unknowns."""
from fractions import Fraction as F
from itertools import product


def field(a, b):
    """The signed area of the field with the sides a and b."""
    return a[0]*b[1]-a[1]*b[0]


def go(x, a, y, b):
    return (x*a[0]+y*b[0], x*a[1]+y*b[1])


wall, hedge, well = (3, 1), (1, 2), (9, 8)
assert go(2, wall, 3, hedge) == well
assert (field(wall, hedge), field(well, hedge), field(wall, well)) == (5, 10, 15)
assert (10//5, 15//5) == (2, 3)
# the well slides along the hedge, and the field with the hedge does not change; after three hedges it lies on the wall
for t in range(-3, 6):
    assert field(go(1, well, -t, hedge), hedge) == 10
assert go(1, well, -3, hedge) == (6, 2) == go(2, wall, 0, hedge)
assert go(1, well, -2, wall) == (3, 6) == go(0, wall, 3, hedge)

# ---- Oliver: 3x + y = 9 and x + 2y = 8, twice the first minus the second
assert (2*3-1, 2*1-2, 2*9-8) == (5, 0, 10) and 9-3*2 == 3

# ---- the table of the way back
adj = ((2, -1), (-1, 3))
assert tuple(sum(p*q for p, q in zip(r, well, strict=True)) for r in adj) == (10, 15)
assert (2*9-8, -9+3*8) == (10, 15)
A = ((3, 1), (1, 2))
assert [[sum(A[i][t]*adj[t][j] for t in (0, 1)) for j in (0, 1)] for i in (0, 1)] == [[5, 0], [0, 5]]


# ---- ten unknowns: once with the rope for the system, or eleven determinants
def rope(n):
    """Multiplications and divisions to solve n equations by elimination and back substitution."""
    ops = sum((n-k)*(1+(n-k)+1) for k in range(1, n+1))
    return ops+sum(n-k+1 for k in range(1, n+1))


def one_number(n):
    return sum((n-k)*(1+(n-k)) for k in range(1, n+1))+n-1


assert one_number(10) == 339 and rope(10) == 430 == (10**3-10)//3+10**2
assert 11*one_number(10)+10 == 3739 and 3739/430 > 8.6
assert rope(2) == 6 and 3*one_number(2)+2 == 11

# ---- try it at home: two sticks, 2 east 1 north and 1 east 3 north, the button at (8, 9)
a, b, p = (2, 1), (1, 3), (8, 9)
assert (field(a, b), field(p, b), field(a, p)) == (5, 15, 10) and go(3, a, 2, b) == p

# ---- puzzles
assert (field((7, 4), hedge), field(wall, (7, 4))) == (10, 5) and go(2, wall, 1, hedge) == (7, 4)
assert (field((1, -3), hedge), field(wall, (1, -3))) == (5, -10) and go(1, wall, -2, hedge) == (1, -3)
low, high = (2, 1), (4, 2)
assert field(low, high) == 0 and field((6, 3), high) == 0 and field((5, 4), high) == -6
assert go(1, low, 1, high) == go(3, low, 0, high) == (6, 3)

# ---- the play: each well can be reached with whole numbers from -3 to 3
for w in ((9, 8), (7, 4), (1, -3), (5, 0), (-1, 3)):
    ways = [(x, y) for x, y in product(range(-3, 4), repeat=2) if go(x, wall, y, hedge) == w]
    assert ways == [(F(field(w, hedge), 5), F(field(wall, w), 5))], w
    print(w, ways)
print('ok')
