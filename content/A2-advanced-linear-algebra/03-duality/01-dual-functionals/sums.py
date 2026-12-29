"""Check the numbers of tale 3.1: four hundred gauges, two tries for the pump, and the big gauge that has no label."""
from itertools import product

SET = list(product(range(10), repeat=2))


def gauge(a, b):
    return lambda x, y: a*x+b*y


# the wall: ten rows of forty, and the machines
assert 10*40 == 400 == 24+16+360 and 24+16 == 40 and 9*40 == 360
# Oliver's plan: a hundred settings of the pump, and a hundred million of Number Eight, one in a minute
assert len(SET) == 100 and 10**8/(60*24*365.25) > 190 and 10**8/(60*24*365.25) < 191

seven = gauge(1, 2)
assert [seven(0, y) for y in range(4)] == [0, 2, 4, 6] and [seven(1, y) for y in range(3)] == [1, 3, 5]
assert (seven(1, 0), seven(0, 1), seven(3, 2)) == (1, 2, 7)
# the settings where number 7 shows seven
assert [p for p in SET if seven(*p) == 7] == [(1, 3), (3, 2), (5, 1), (7, 0)]
# fair to sums, everywhere
assert all(seven(p[0]+q[0], p[1]+q[1]) == seven(*p)+seven(*q) for p in SET for q in SET)

# the big gauge shows the larger dial
assert (max(1, 0), max(0, 1), max(3, 2), max(3, 0), max(0, 2), max(4, 4)) == (1, 1, 3, 3, 2, 4)
assert max(3, 0)+max(0, 2) == 5 != max(3, 2)
# no label at all: the two single tries force 1, 1, and this is wrong at 3 and 2
assert [(a, b) for a in range(-9, 10) for b in range(-9, 10) if gauge(a, b)(1, 0) == 1 and gauge(a, b)(0, 1) == 1] == [(1, 1)]
assert gauge(1, 1)(3, 2) == 5 and gauge(1, 0)(3, 2) == 3 and gauge(1, 0)(2, 3) == 2 != max(2, 3)
# if it shows nought, then both dials stand on nought
assert [p for p in SET if max(*p) == 0] == [(0, 0)]
assert {p for p in SET if max(*p) == 3} == {(3, y) for y in range(4)} | {(x, 3) for x in range(4)}

# Number Eight: eight settings and one more
assert 8*360 == 2880 and 9*360 == 3240 and 23+16+360 == 399

# puzzles
assert gauge(3, 5)(2, 1) == 11 and gauge(3, 5)(5, 0) == gauge(3, 5)(0, 3) == 15
one = lambda x, y: x+y+1
assert one(0, 0) == 1 and one(1, 0)+one(0, 1) == 4 != one(1, 1) == 3
assert gauge(3, 2)(1, 1) == 5 and gauge(3, 2)(2, 1) == 8
# the play
assert [gauge(3, -1)(*p) for p in ((1, 0), (0, 1), (2, 3))] == [3, -1, 3]
print('sums of 3.1: ok')
