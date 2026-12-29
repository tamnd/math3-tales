"""The numbers of D1 4.1: ten pigeons, nine holes, and the four rounds of the play."""
from itertools import combinations, product
from math import factorial

# The orders of Oliver, a quarter of an hour for each.
assert factorial(10) == 3628800 and 103 < factorial(10)/4/24/365.25 < 104

# The principle, tried in full for small numbers: n + 1 things in n boxes always give a box with two.
for n in range(1, 7):
    assert all(max(w.count(b) for b in range(n)) >= 2 for w in product(range(n), repeat=n+1))
    assert any(len(set(w)) == n for w in product(range(n), repeat=n))

# The notebook of the postmaster: other pigeons and other holes each evening.
NOTES = {'Saturday': ((4, 7), 2), 'Sunday': ((1, 9), 6), 'Monday': ((3, 10), 5)}
assert len({p for pair, _ in NOTES.values() for p in pair}) == 6 and all(1 <= h <= 9 for _, h in NOTES.values())


def good(n, k, bad):
    """The choices of k numbers from 1 to n in which no two are a bad pair."""
    return [c for c in combinations(range(1, n+1), k) if not any(bad(a, b) for a, b in combinations(c, 2))]


# The rounds: in the first and the last one it can be done.
assert (1, 3, 5, 7, 9) in good(10, 5, lambda a, b: b-a == 1)
assert not good(10, 6, lambda a, b: b-a == 1) and not good(10, 6, lambda a, b: a+b == 11)
assert (1, 2, 3, 4, 5, 6) in good(12, 6, lambda a, b: b-a == 6) and len(good(12, 6, lambda a, b: b-a == 6)) == 64

# Puzzles and cards at home: socks, four suits, hairs.
assert all(len(set(w)) < 3 for w in product('br', repeat=3)) and 10+2 == 12 and len('CDHS')+1 == 5 and 13+1 == 14
assert len(range(0, 200001)) == 200001
