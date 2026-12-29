"""The numbers of A2 1.1: clocks with n hours, and gears that move the hand."""
from math import gcd


def walk(n, a, start=0):
    """The hours that the hand visits with gear a, until it is back."""
    w = [start]
    while (h := (w[-1]+a) % n) != start:
        w.append(h)
    return w


def notches(n, a):
    """How many notches until the hand stands at one; None if it never does."""
    w = walk(n, a)
    return w.index(1) if 1 in w else None


# The two taps with gear three. The dials: Oliver sees three, three and two.
assert walk(5, 3) == [0, 3, 1, 4, 2] and notches(5, 3) == 2 and walk(6, 3) == [0, 3] and notches(6, 3) is None
assert [3*k % 6 for k in range(6)] == [0, 3, 0, 3, 0, 3] and 3+3+2 == 8

# The box: a clock is good if each gear gets to one. These are the primes.
GOOD = [n for n in range(2, 10) if all(notches(n, a) is not None for a in range(1, n))]
assert GOOD == [2, 3, 5, 7]
for n in range(2, 30):
    for a in range(1, n):
        walks = {frozenset(walk(n, a, s)) for s in range(n)}
        assert len({len(w) for w in walks}) == 1 and sum(map(len, walks)) == n  # equally long, and they never touch
        assert (notches(n, a) is None) == (gcd(a, n) > 1) == (len(walks) > 1)
assert [walk(9, 3, s) for s in range(3)] == [[0, 3, 6], [1, 4, 7], [2, 5, 8]]
assert [walk(8, 2, s) for s in range(2)] == [[0, 2, 4, 6], [1, 3, 5, 7]] and walk(7, 3) == [0, 3, 6, 2, 5, 1, 4]

# The secret: sums on five hours, and the table of inverses.
assert (3+4) % 5 == 2 == 3*4 % 5 and [notches(5, a) for a in range(1, 5)] == [1, 3, 2, 4]

# The star with seven and with eight points.
assert all(len(walk(7, a)) == 7 for a in range(1, 7)) and len(walk(8, 2)) == 4

# The puzzles.
assert notches(7, 4) == 2 and 5*2 % 7 == 3 and 3*4 % 7 == 5
assert [a for a in range(1, 6) if notches(6, a)] == [1, 5] and notches(6, 5) == 5 and 5*5 % 6 == 1
assert 2*3 % 5 == 1 and not any(2*h % 6 == 1 for h in range(6))

# The field with four numbers is not a clock: one plus one is nought there. Numbers are pairs of bits, and x*x = x+1.
MUL = {(a, b): (a & 1)*b ^ (a >> 1)*((b << 1) ^ (7 if b & 2 else 0)) for a in range(4) for b in range(4)}
assert all(any(MUL[a, b] == 1 for b in range(4)) for a in range(1, 4)) and 1 ^ 1 == 0 and (1+1) % 4 == 2
assert notches(12, 3) is None

# The postcard: every third of ten buckets, three rounds.
assert len(walk(10, 3)) == 10 and 10*3 == 3*10

# The card: five groups, one of them rests each day.
assert 4/5 == .8

# The play: (hours, gear) and the notches.
assert [notches(*t) for t in ((5, 2), (7, 3), (6, 4), (8, 3), (9, 6))] == [3, 5, None, 3, None]
