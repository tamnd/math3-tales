"""Every number of A1 5.5 that a reader can check. A place is (steps to the east, steps to the north) from the post office."""
from fractions import Fraction as F

B1, B2 = (1, 1), (1, -1)                     # one step on the Upper Lane, one step on the Lower Lane


def place(c, b=(B1, B2)):
    return tuple(c[0]*x+c[1]*y for x, y in zip(*b, strict=True))


def lanes(p):
    c = (F(p[0]+p[1], 2), F(p[0]-p[1], 2))
    assert place(c) == p
    return c


assert place((3, 1), ((1, 0), (0, 1))) == (3, 1)          # the pond, if one reads the address on the market map
assert place((3, 1)) == (4, 2) and lanes((4, 2)) == (3, 1)  # the baker
assert place((1, 3)) == (4, -2)                           # the hen house, if one takes the lanes in the wrong order
# the second errand: from the baker to the newspaper
assert place((-1, 1)) == (0, -2) and place((3-1, 1+1)) == (4, 0) == (4+0, 2-2)
assert (3+0, 1-2) == (3, -1) and place((3, -1)) == (2, 4)  # half on one map and half on the other
# the houses of the game
assert [lanes(p) for p in ((4, 2), (2, 0), (1, 3), (5, -1), (-1, 1))] == [(3, 1), (1, 1), (2, -1), (2, 3), (0, -1)]


# polynomials: 3 + 2x + x^2 in the basis 1, x + 1, (x + 1)^2
def val(c, basis, x):
    return sum(a*b(x) for a, b in zip(c, basis, strict=True))


MON, SHIFT = (lambda x: 1, lambda x: x, lambda x: x*x), (lambda x: 1, lambda x: x+1, lambda x: (x+1)**2)
for x in range(-5, 6):
    assert val((3, 2, 1), MON, x) == val((2, 0, 1), SHIFT, x)
    assert x*x == val((1, -2, 1), SHIFT, x)               # puzzle 2
assert lanes((3, 3)) == (3, 0) and lanes((1, 0)) == (F(1, 2), F(1, 2))      # puzzle 1 and the half steps
assert place((1, 3), (B2, B1)) == (4, 2)                  # puzzle 3: the lanes in the other order

# the list in the lid: hollows W N E S star crossing field shed. It becomes readable in 5.7.
BOX = ((-1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 2, 1, 0, 0, 0, 0), (0, 0, 1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 0, 0, 0), (1, 3, 0, 2, 1, 0, 0, 0),
       (1, 3, 0, 2, 1, 1, 0, 0), (1, 3, 0, 2, 1, 0, 1, 0), (-1, -3, 0, -2, -1, 0, 0, 1))
LIST = ((0, 1, 1, 0, 0, 0, 0, 0), (0, 0, 1, -1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 2, 0, 0), (0, 0, 0, 0, -1, 1, 1, 1), (0, 0, 0, 0, 1, 0, 0, 0))


def door(c):
    return tuple(sum(n*k[i] for n, k in zip(c, BOX, strict=True)) for i in range(8))


assert door(LIST[0]) == (0, 0, 3, 2, 1, 0, 0, 0)          # the baker
assert door(LIST[1]) == (0, 0, 1, 0, 0, 0, 0, 0)          # a stall of the market
assert door(LIST[2]) == (2, 6, 0, 4, 2, 2, 0, 0)          # the second hut on the railway
assert door(LIST[3]) == (0, 0, 0, 0, 0, 1, 1, 1)          # Henry
assert door(LIST[4]) == BOX[4]                            # the star
print('ok')
