"""Every number of F1 5.4, checked."""
from itertools import combinations, product

ROWS, SIDES = 'ABCDEFGHIJKLM', 'LR'


def hook(row, side, k): return row, 2*k if side == 'R' else 2*k-1


def shared(vals): return len(set(vals)) < len(vals)
def missed(vals, hooks): return set(hooks)-set(vals)


# the two small rooms: 20 musicians on 12 hooks, 3 singers and 8 hooks
assert all(12 < 20 for _ in 'x') and 8-3 == 5
for people, hooks in ((4, 3), (5, 3)): assert all(shared(v) for v in product(range(hooks), repeat=people))
assert not any(not missed(v, range(4)) for v in product(range(4), repeat=3))

# the large room: 312 seats, one of them not sold
seats = [(r, s, k) for r in ROWS for s in SIDES for k in range(1, 13)]
hooks = [(r, h) for r in ROWS for h in range(1, 25)]
sold = [s for s in seats if s != ('M', 'R', 12)]
assert (len(seats), len(hooks), len(sold)) == (312, 312, 311)
vals = [hook(*s) for s in sold]
assert not shared(vals) and missed(vals, hooks) == {('M', 24)}
assert not shared([hook(*s) for s in seats]) and not missed([hook(*s) for s in seats], hooks)

# Oliver moves coats: whoever moves one coat to the empty hook empties another one. K15, F2 and A9 are hooks with a coat.
free = ('M', 24); place = set(vals)
for h in (('K', 15), ('F', 2), ('A', 9)):
    assert h in place and free not in place
    place = (place-{h}) | {free}; free = h
    assert len(place) == 311 and set(hooks)-place == {free}

# as many places as people: one wish brings the other. With other numbers it does not
for n in range(1, 6): assert all(shared(v) == bool(missed(v, range(n))) for v in product(range(n), repeat=n))
assert any(not shared(v) and missed(v, range(4)) for v in product(range(4), repeat=3))
assert any(shared(v) and not missed(v, range(3)) for v in product(range(3), repeat=4))

# functions after one another, on all small cases
for a, b, c in product(range(1, 4), repeat=3):
    for f in product(range(b), repeat=a):
        for g in product(range(c), repeat=b):
            gf = [g[x] for x in f]
            if not shared(f) and not shared(g): assert not shared(gf)
            if not missed(f, range(b)) and not missed(g, range(c)): assert not missed(gf, range(c))

# puzzles
Z = range(-40, 41)
assert not shared([n+1 for n in Z]) and {n+1 for n in Z} >= set(range(-39, 41))
assert not shared([2*n for n in Z]) and 1 not in {2*n for n in Z}
assert shared([n//2 for n in Z]) and {n//2 for n in Z} >= set(range(-20, 21))
assert (-2)**2 == 2**2 and all(x*x != -1 for x in Z)

# the play: coats, hooks, the start, the wishes
assert any(not shared(v) for v in product(range(6), repeat=4))
assert any(not missed(v, range(3)) for v in product(range(3), repeat=5))
start = (0, 0, 1, 2)
one = {v for v in product(range(4), repeat=4) if sum(a != b for a, b in zip(v, start, strict=True)) == 1 and not shared(v) and not missed(v, range(4))}
assert len(one) == 2 and all(v[2:] == (1, 2) and set(v[:2]) == {0, 3} for v in one)
assert not any(not shared(v) and missed(v, range(4)) for v in product(range(4), repeat=4))
assert len(list(combinations(range(4), 2))) == 6
print('F1 5.4: all sums are right')
