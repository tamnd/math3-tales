"""Check the numbers of tale 3.2: two levers, two gauges that count the pulls, and a green lever that Oliver makes lighter."""
from fractions import Fraction as F

red, green = (2, 1), (1, 1)
R = lambda x, y: x-y
G = lambda x, y: -x+2*y
at = lambda r, g, a=red, b=green: (r*a[0]+g*b[0], r*a[1]+g*b[1])

# one for its own, nought for the rest
assert (R(*red), R(*green), G(*red), G(*green)) == (1, 0, 0, 1)
# the oil on the floor: the dials stand on 3 and 1, that is two red ones and a green one back
assert (R(3, 1), G(3, 1)) == (2, -1) and at(2, -1) == (3, 1)
# a walk without a plan, and it ends where it began
p = [(3, 1), (1, 0), (0, -1), (1, 0), (3, 1)]
steps = [tuple(b-a for a, b in zip(u, v, strict=True)) for u, v in zip(p, p[1:], strict=False)]
assert steps == [(-2, -1), (-1, -1), (1, 1), (2, 1)]
# the right way back: red back twice, green forward once
assert [at(2-k, -1) for k in range(3)] == [(3, 1), (1, 0), (-1, -1)] and at(0, 0) == (0, 0)
w = [(3, 1), (1, 0), (3, 1), (4, 2), (2, 1), (0, 0)]
assert [(R(*v), G(*v)) for v in w] == [(2, -1), (1, -1), (2, -1), (2, 0), (1, 0), (0, 0)] and [x+2*y for x, y in w[:2]] == [5, 1]
# each setting comes from one pair of numbers
assert all(at(R(x, y), G(x, y)) == (x, y) for x in range(-20, 21) for y in range(-20, 21))

# the order of the night: red two, green one
assert at(2, 1) == (5, 3) and at(2, 0) == (4, 2)

# the lighter lever turns only the right dial
new = (0, 1)
assert (R(*new), G(*new)) == (-1, 2)
q = [at(2, 0, red, new), at(2, 1, red, new), at(3, 1, red, new), at(3, 0, red, new), at(4, 0, red, new)]
assert q[:4] == [(4, 2), (4, 3), (6, 4), (6, 3)]
assert [R(*s) for s in q[:4]] == [2, 1, 2, 3] and [G(*s) for s in q[:4]] == [0, 2, 2, 0]
# the gauge of the green lever jumps by two and never shows the one
assert all(G(*at(r, g, red, new)) % 2 == 0 for r in range(-9, 10) for g in range(-9, 10))
# the new labels
R2, G2 = (lambda x, y: F(x, 2)), (lambda x, y: y-F(x, 2))
assert (R2(*red), R2(*new), G2(*red), G2(*new)) == (1, 0, 0, 1)
assert all((R2(*at(r, g, red, new)), G2(*at(r, g, red, new))) == (r, g) for r in range(-9, 10) for g in range(-9, 10))

# the rows of the labels times the columns of the levers
L, B = ((1, -1), (-1, 2)), ((2, 1), (1, 1))
assert [[sum(L[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)] == [[1, 0], [0, 1]]
# number 7 with the label 1, 2 in the new gauges: 4 on red, 3 on green
seven = lambda x, y: x+2*y
assert (seven(*red), seven(*green)) == (4, 3) and all(seven(x, y) == 4*R(x, y)+3*G(x, y) for x in range(9) for y in range(9))

# puzzles
assert (R(4, 1), G(4, 1)) == (3, -2) and at(3, -2) == (4, 1)
A, C = (1, 0), (1, 1)
f1, f2 = (lambda x, y: x-y), (lambda x, y: y)
assert (f1(*A), f1(*C), f2(*A), f2(*C)) == (1, 0, 0, 1) and (f1(5, 3), f2(5, 3)) == (2, 3)
assert R(4, 2) == 2 and G(4, 2) == 0   # a lever with 4 and 2 is the red one, pulled twice
print('sums of 3.2: ok')
