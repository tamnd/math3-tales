"""Check the iron plate of A1 4.7: four switches, the list of Oliver, the last three presses, and the coins at home."""
from itertools import product

LOG = [2, 4, 3, 2, 4, 1, 4, 3, 1, 2, 3, 2, 4, 1, 2, 3, 2, 3, 2, 3, 1, 4, 1, 2, 4, 3, 4, 1, 3]
FULL, DARK = (1, 1, 1, 1), (0, 0, 0, 0)
# sides: 1 the gate, 2 the baker, 3 the library, 4 the town hall. A switch turns its own side and the two next to it.
A = [[0 if (i - j) % 4 == 2 else 1 for j in range(4)] for i in range(4)]


def add(u, v): return tuple((a + b) % 2 for a, b in zip(u, v, strict=True))
def times(m, x): return tuple(sum(a * b for a, b in zip(r, x, strict=True)) % 2 for r in m)
def press(s, k): return add(s, [r[k - 1] for r in A])


# the country: one and one is nought; the arrows of the draft; the sizes of the worlds
assert (1 + 1) % 2 == 0 and add((1, 0, 1, 1), (0, 1, 1, 0)) == (1, 1, 0, 1)
assert [2 ** n for n in (1, 2, 3, 4, 8)] == [2, 4, 8, 16, 256]

# the evening: each press is on a side that is dark, and in 29 presses the square is never light
s, one = DARK, []
for n, k in enumerate(LOG, 1):
    assert s[k - 1] == 0
    s = press(s, k)
    assert s != FULL
    if n < 4: assert s == ((1, 1, 1, 0), (0, 1, 0, 1), (0, 0, 1, 0))[n - 1]
    if sum(s) == 1:
        one.append(n)
        assert press(s, (s.index(1) + 2) % 4 + 1) == FULL  # one press more would have been enough
assert len(LOG) == 29 and s == (1, 0, 1, 1) and one == [3, 7, 11, 15, 19, 23, 27]

# the list: six, eight, eight and seven presses, and that is one press of the fourth switch
assert [LOG.count(k) for k in (1, 2, 3, 4)] == [6, 8, 8, 7] and press(DARK, 4) == s
# the last three presses: it gets darker twice, and then it is light
assert [s := press(s, k) for k in (1, 2, 3)] == [(0, 1, 1, 0), (1, 0, 0, 0), FULL]
# four presses from the dark, each side turned three times; the plate undoes itself
assert times(A, FULL) == FULL and all(sum(r) == 3 for r in A) and all(times(A, times(A, x)) == x for x in product((0, 1), repeat=4))
assert len({times(A, x) for x in product((0, 1), repeat=4)}) == 16

# at home: nine coins, one check for each row and each column; each single error is found
for w in product((0, 1), repeat=9):
    g = [list(w[3 * i:3 * i + 3]) for i in range(3)]
    g = [[*r, sum(r) % 2] for r in g]
    g.append([sum(c) % 2 for c in zip(*g, strict=True)])
    assert sum(g[3]) % 2 == 0
    for i, j in product(range(4), repeat=2):
        g[i][j] ^= 1
        assert [k for k in range(4) if sum(g[k]) % 2] == [i] and [k for k in range(4) if sum(r[k] for r in g) % 2] == [j]
        g[i][j] ^= 1
assert sum((1, 0, 1, 1, 1)) % 2 == 0

# puzzles: from the light at the gate and the town hall; the other plate; the clock with four hours
assert times(A, (0, 1, 1, 0)) == (1, 0, 0, 1) and press(press((1, 0, 0, 1), 1), 4) == FULL
B = [[1 if (i - j) % 4 in (0, 1) else 0 for j in range(4)] for i in range(4)]
made = {times(B, x) for x in product((0, 1), repeat=4)}
assert FULL in made and times(B, FULL) == DARK and len(made) == 8 and all(sum(m) % 2 == 0 for m in made)
assert times(B, (1, 0, 1, 0)) == FULL and [2 * k % 4 for k in range(4)] == [0, 2, 0, 2]
