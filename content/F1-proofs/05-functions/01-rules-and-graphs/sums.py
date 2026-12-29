"""The sums of F1 5.1: the hooks, the list with 312 lines, the three little lists and the puzzles."""
from itertools import product

RAILS, HOOKS = 'ABCDEFGHIJKLM', 24
assert len(RAILS) == 13 and len(RAILS)*HOOKS == 312

# the list of Monday: 312 lines, but one coat stands on it twice and one is missing
coats = ['blue', 'grey']+[f'c{i}' for i in range(310)]
lines = [('blue', 'A7'), ('blue', 'J6')]+[(c, 'x') for c in coats[2:]]
assert len(coats) == 312 == len(lines)
assert len({c for c, _ in lines}) == 311 and {c for c in coats if c not in {d for d, _ in lines}} == {'grey'}


def function(pairs, A):
    """Exactly one pair for each element of A."""
    return all(sum(a == c for c, _ in pairs) == 1 for a in A)


# the three little lists of the figures 2 and 4: coats 1 to 4, hooks 1 to 4
TWO, NONE, SHARE = {(1, 2), (2, 1), (2, 3), (3, 4), (4, 3)}, {(1, 2), (2, 1), (4, 3)}, {(1, 2), (2, 2), (3, 4), (4, 1)}
A = range(1, 5)
assert [function(p, A) for p in (TWO, NONE, SHARE)] == [False, False, True]
assert {h for h in A if h not in {b for _, b in SHARE}} == {3}

# the buttons: 61 kinds, each has its own hook, 14 coats with black horn
assert 312-61 == 251 and 61+13 <= 312

# puzzle 2 and 3
P, B = {(1, 2), (2, 2), (3, 1), (4, 2)}, range(1, 4)
assert function(P, A) and {b for _, b in P} == {1, 2}
out = [P-{p} for p in P]
into = [P | {q} for q in product(A, B) if q not in P]
assert len(out) == 4 and len(into) == 8 == 12-4 and not any(function(p, A) for p in out+into)

# the play: five coats, four hooks
fs = list(product(range(4), repeat=5))
assert any(len(set(f)) == 1 for f in fs) and any(len(set(f)) == 4 for f in fs) and not any(len(set(f)) == 5 for f in fs)
print('F1 5.1: all sums are right')
