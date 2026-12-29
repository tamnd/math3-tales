"""Check the numbers of tale 2.3: three levers, two flaps, thirty-seven bundles and thirty-seven results."""
from itertools import product

SET = list(product(range(4), repeat=3))


def flaps(s):
    a, b, c = s
    return a+b, b+c


bundle = {}
for s in SET:
    bundle.setdefault(flaps(s), []).append(s)

# sixty-four settings, thirty-seven bundles, thirty-seven results
assert len(SET) == 64 and len(bundle) == 37 and sum(map(len, bundle.values())) == 64
# a setting is not the last of its bundle if one can go one up, one down, one up inside the box: 3*3*3 = 27
assert sum((a+1, b-1, c+1) in SET for a, b, c in SET) == 27 == 64-37
# what is forgotten: the same flaps exactly if the difference is a multiple of (1, -1, 1)
assert all((flaps(s) == flaps(t)) == (s[0]-t[0] == t[1]-s[1] == s[2]-t[2]) for s in SET for t in SET)
# the results: a result is there exactly if the two flaps are at most three apart
assert all(((p, q) in bundle) == (abs(p-q) <= 3) for p in range(7) for q in range(7))

# the order of the night: flaps four and three
assert sorted(bundle[4, 3], reverse=True) == [(3, 1, 2), (2, 2, 1), (1, 3, 0)]
assert [s for s in bundle[4, 3] if s[0] == 1] == [(1, 3, 0)] and not [s for s in bundle[4, 3] if s[0] == 0]
# what Oliver tries first with the lever at one: (1, 1, 2) and (1, 3, 2)
assert flaps((1, 1, 2)) == (2, 3) and flaps((1, 3, 2)) == (4, 5)

# the largest bundles have four settings, and the bundle of three and three is the only one of them
assert max(map(len, bundle.values())) == 4 and [r for r in bundle if len(bundle[r]) == 4] == [(3, 3)]
assert sorted(bundle[3, 3]) == [(0, 3, 0), (1, 2, 1), (2, 1, 2), (3, 0, 3)]
# puzzle 2: six and six, nought and nought
assert bundle[6, 6] == [(3, 3, 3)] and bundle[0, 0] == [(0, 0, 0)]
# bundles add as results: the first of two bundles and any other of them
assert all(flaps([x+y for x, y in zip(s, t, strict=True)]) == (flaps(s)[0]+flaps(t)[0], flaps(s)[1]+flaps(t)[1]) for s in SET for t in SET)
# directions: 3 in, 1 forgotten, 2 out. Puzzle 1: 3 in, 1 out, 2 forgotten. Puzzle 3: 5 in, 2 out, 3 forgotten
assert 3-1 == 2 and 3-2 == 1 and 5-2 == 3
print('sums of 2.3: ok')
