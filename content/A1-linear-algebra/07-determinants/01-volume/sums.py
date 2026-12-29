"""The numbers of A1 7.1: one field, two drawings, and what the brass number in the corner tells."""
from fractions import Fraction as F
from math import hypot


def brass(p, q):
    """The number of the drawing with the first side p and the second side q."""
    return p[0]*q[1]-q[0]*p[1]


def shoelace(points):
    """The area inside a polygon, with a plus if the walk keeps the inside on its left hand."""
    return F(sum(brass(a, b) for a, b in zip(points, points[1:]+points[:1], strict=True)), 2)


wall, hedge = (3, 1), (1, 2)
far = (wall[0]+hedge[0], wall[1]+hedge[1])
assert far == (4, 3)

# ---- the two drawings
assert brass(wall, hedge) == 3*2-1*1 == 5
assert brass(hedge, wall) == 1*1-3*2 == -5
assert shoelace([(0, 0), wall, far, hedge]) == 5       # Gregory's walk, the field on his left hand
assert shoelace([(0, 0), hedge, far, wall]) == -5      # Queenie's walk, the field on her right hand

# ---- the wrong way: one side times the other
assert round(hypot(*wall), 2) == 3.16 and round(hypot(*hedge), 2) == 2.24 and round(hypot(*wall)*hypot(*hedge), 2) == 7.07

# ---- Oliver's box: 4 by 3, and six pieces that are not field
pieces = [[(3, 0), (4, 0), (4, 1), (3, 1)], [(0, 2), (1, 2), (1, 3), (0, 3)], [(0, 0), (3, 0), (3, 1)], [(4, 3), (1, 3), (1, 2)],
          [(0, 0), (1, 2), (0, 2)], [(4, 3), (3, 1), (4, 1)]]
assert [shoelace(p) for p in pieces] == [1, 1, F(3, 2), F(3, 2), 1, 1]
assert sum(shoelace(p) for p in pieces) == 7 and 4*3-7 == 5


def inside(x, y):
    """Is the point in the field? The two shares of the sides must lie between 0 and 1."""
    a, b = F(2*x-y, 5), F(3*y-x, 5)
    return 0 <= a <= 1 and 0 <= b <= 1


whole = [(x, y) for x in range(4) for y in range(3) if all(inside(x+i, y+j) for i in (0, 1) for j in (0, 1))]
assert whole == [(1, 1), (2, 1)]                       # only two whole squares lie in the field

# ---- the box in general: (a+c)(b+d) without the six pieces is ad-bc
for a in range(5):
    for b in range(5):
        for c in range(5):
            for d in range(5):
                assert (a+c)*(b+d)-2*F(a*b, 2)-2*F(c*d, 2)-2*c*b == a*d-c*b

# ---- the crate in the secret: floor 6, height 2
u, v, w = (2, 0, 0), (1, 3, 0), (1, 1, 2)
assert brass(u[:2], v[:2])*w[2] == 12

# ---- the puzzles
assert brass((4, 1), (1, 3)) == 11 and brass((1, 3), (4, 1)) == -11
assert brass((1, 2), (2, 4)) == 0
assert brass((2, 0), (100, 3)) == 6

# ---- the triangle of Edfu, with a side of length nothing
assert F(0+5, 2)*F(17+17, 2) == F(85, 2) and round(2.5*(17**2-2.5**2)**.5, 2) == 42.04
