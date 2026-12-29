"""The sums of F1 4.5: the shelf, the beads, the time of Quonna, the secret, the puzzles and the play."""
from fractions import Fraction as F
from math import ceil


def inside(x, n): return 0 < x < F(1, n)   # a bead at the distance x lies in box n


def last(x): return ceil(1/x)-1   # the last box of the bead


# The three beads of Alice.
for x, n in ((F(3, 10), 3), (F(1, 100), 99), (F(1, 5000), 4999)):
    assert last(x) == n and inside(x, n) and not inside(x, n+1)
assert all(inside(F(3, 10), n) for n in (1, 2, 3)) and not any(inside(F(3, 10), n) for n in range(4, 200)) and ceil(F(10, 3)) == 4
assert last(F(1, 5000)) > 4031   # that bead lay deeper than the last box that they had lifted

# Friday at six in the morning to Saturday at six in the evening, ten boxes a minute.
assert (24+12)*60*10 == 21600 and 4017+14 == 4031

# Each box lies in the one before, no box of the first ones is empty, and each bead is missing somewhere.
beads = [F(k, 997) for k in range(1, 997)]
assert all(inside(x, n) for n in range(1, 60) for x in beads if inside(x, n+1))
assert all(inside(F(1, n+1), n) for n in range(1, 5000)) and all(not inside(x, last(x)+1) for x in beads)
assert all(any(inside(x, n) for n in range(1, 50)) == inside(x, 1) for x in beads)
# The other way round: x lies in the piece from 1/n to 1 as soon as n is larger than 1/x.
assert all(F(1, int(1/x)+1) < x for x in beads)

# At home and the puzzles.
assert ceil(1/F(7, 1000)) == 143 and str(1/0.007).startswith('142.8')
A = [{1, 2}, {2, 3, 4}, {3, 4, 5, 6}]
assert set.union(*A) == {1, 2, 3, 4, 5, 6} and not set.intersection(*A) and A[0] & A[1] == {2} and A[1] & A[2] == {3, 4}
assert last(F(7, 100)) == 14 and F(1, 15) < F(7, 100) < F(1, 14)

# The paper: A1, A2, A3 and so on fill A0 as nearly as one likes. The table of ISO 216 goes from 841 x 1189 to 26 x 37.
assert sum(F(1, 2**k) for k in range(1, 40)) == 1-F(1, 2**39)
assert abs(841*1189/10**6-1) < 0.001 and all(abs(b/a-2**.5) < 0.01 for a, b in ((841, 1189), (210, 297), (26, 37)))

# The play: the bead is at m hundredths of a pace, and z times ten times nearer. Its last box is the one that the page says.
for z in range(6):
    for m in range(1, 100):
        x = F(m, 10**(z+2)); assert -(-10**(z+2)//m)-1 == last(x) and (last(x) == 0 or inside(x, last(x))) and not inside(x, last(x)+1)
assert last(F(9, 100)) == 11 and last(F(9, 10000)) == 1111
