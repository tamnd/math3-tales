"""The numbers of T1 6.1: which loads lie down as two squares, and what is left in the hand on the last trip."""
from itertools import product
from math import isqrt


def floors(n): return [(a, b) for a in range(isqrt(n), -1, -1) for b in range(a+1) if a*a+b*b == n]
def hand(n): return n % 4


# the nine loads of Monday, and what Oliver can do with them
LOADS = [5, 7, 10, 11, 13, 15, 17, 21, 28]
assert {n: floors(n) for n in LOADS if floors(n)} == {5: [(2, 1)], 10: [(3, 1)], 13: [(3, 2)], 17: [(4, 1)]}
assert [n for n in LOADS if not floors(n)] == [7, 11, 15, 21, 28]
# the row of eleven: take one floor away and look at the rest
assert [11-a*a for a in (1, 2, 3)] == [10, 7, 2] and [21-a*a for a in (4, 3, 2, 1)] == [5, 12, 17, 20]
assert [28-a*a for a in (5, 4, 3, 2, 1)] == [3, 12, 19, 24, 27]
# the last trip with the tray
assert [hand(n) for n in LOADS] == [1, 3, 2, 3, 1, 3, 1, 1, 0]
# a square floor never leaves more than one, so two of them never leave three
assert {hand(a*a) for a in range(400)} == {0, 1} and all(hand(a*a) == a % 2 for a in range(400))
assert {hand(a*a+b*b) for a in range(60) for b in range(60)} == {0, 1, 2}
assert (5*5-1)//4 == 6 == 2*3 and 4*4 == 4*4
# the primes that leave one always lie down, as Oliver sees it up to 101, and in one way only
primes = [p for p in range(3, 2000) if all(p % q for q in range(2, isqrt(p)+1))]
assert all(len(floors(p)) == (1 if hand(p) == 1 else 0) for p in primes)
ones = [p for p in primes if hand(p) == 1 and p < 102]
assert ones == [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101] and floors(29) == [(5, 2)] and floors(101) == [(10, 1)]
# the proof for 13: sixteen slips and thirteen chairs
chair = {(u, v): (5*u-v) % 13 for u, v in product(range(4), repeat=2)}
assert 5*5+1 == 26 and len(chair) == 16 and chair[3, 2] == chair[0, 0] == 0
assert [q for q in chair if chair[q] == 0] == [(0, 0), (3, 2)]
for p in ones:                      # the same for each prime that leaves one
    a, m = next(a for a in range(2, p) if (a*a+1) % p == 0), isqrt(p)
    seat = {}
    for u, v in product(range(m+1), repeat=2):
        k = (a*u-v) % p
        if k in seat:
            x, y = u-seat[k][0], v-seat[k][1]
            assert x*x+y*y == p
        else: seat[k] = u, v
    assert (m+1)**2 > p
# at home: squares of coins
assert floors(25) == [(5, 0), (4, 3)] and floors(50) == [(7, 1), (5, 5)]
# puzzles
assert hand(1999) == 3 and floors(53) == [(7, 2)] and floors(61) == [(6, 5)]
assert all(a % 2 and b % 2 for n in range(2, 900) if hand(n) == 2 for a, b in floors(n))
# the play: the smallest load that leaves one and cannot be laid
assert next(n for n in range(1, 61) if hand(n) == 1 and not floors(n)) == 21
assert [n for n in range(1, 61) if hand(n) == 1 and not floors(n)] == [21, 33, 57]
print('T1 6.1 ok')
