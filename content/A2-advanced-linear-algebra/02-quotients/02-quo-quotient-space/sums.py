"""Check the numbers of tale 2.2: two orders with one pin, the rule of Gilmirk, and thirty turns that nobody sent."""
from fractions import Fraction
from itertools import product

HOLES = [(x, y) for x in range(10) for y in range(6)]


def mark(p):
    return p[0]-2*p[1]


def add(p, q):
    return p[0]+q[0], p[1]+q[1]


slat = {s: [p for p in HOLES if mark(p) == s] for s in range(-10, 10)}

# the two orders are three and two. Oliver, Alice, and the pair of Dunmirra with the chalk on the floor
assert add((5, 1), (2, 0)) == (7, 1) and mark((7, 1)) == 5
assert add((3, 0), (6, 2)) == (9, 2) and mark((9, 2)) == 5
assert add((9, 3), (8, 3)) == (17, 6) and mark((17, 6)) == 5 and (17, 6) not in HOLES
assert slat[5] == [(5, 0), (7, 1), (9, 2)]
# whoever is taken from the slats, the sum is on the slat five
assert all(mark(add(p, q)) == 5 for p in slat[3] for q in slat[2]) and len(slat[3])*len(slat[2]) == 16
# Oliver takes (5, 1) and Alice (3, 0): the difference is one step along the light. The other one is two steps back
assert (5-3, 1-0) == (2, 1) and (2-6, 0-2) == (-4, -2) and (7-9, 1-2) == (-2, -1)

# the question to the reader: four and minus one
assert all(mark(add(p, q)) == 3 for p in slat[4] for q in slat[-1])
assert add((6, 1), (1, 1)) == (7, 2)

# the rule of Gilmirk: 0 and 1 are the same, 2 and 3 are the same, and so on
tin = lambda n: n//2
assert tin(0) == tin(1) and tin(2) == tin(3) and tin(1) != tin(2)
assert {tin(a+b) for a in (0, 1) for b in (2, 3)} == {1, 2}
assert 0+2 == 2 and 1+3 == 4

# a quarter turn in each hour for five days
quarter = Fraction(1, 4)
assert 5*24 == 120 and 120*quarter == 30 and 24*quarter == 6 and 4*quarter == 1

# one hole in the front row for each mark from 0 to 9, and none for the marks below nought
assert all((s, 0) in slat[s] for s in range(10)) and all(p[1] > 0 for s in range(-10, 0) for p in slat[s])
# puzzle 1: 4 and 3 are 7. Puzzle 2: the slat of nought changes nothing. Puzzle 3: last digits may be added
assert mark(add((4, 0), (5, 1))) == 7 and mark(add((6, 3), (4, 0))) == 4
assert all((a+b) % 10 == (a % 10+b % 10) % 10 for a, b in product(range(60), repeat=2))
assert (34+58) % 10 == 2 and (4+8) % 10 == 2
print('sums of 2.2: ok')
