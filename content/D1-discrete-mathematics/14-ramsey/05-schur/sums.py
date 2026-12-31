"""D1 14.5: plates with coloured rims. Each number of the tale is tested here."""
from itertools import combinations, product

TWO = {1: 'r', 2: 'b', 3: 'b', 4: 'r'}
THREE = {'r': [1, 4, 10, 13], 'b': [2, 3, 11, 12], 'p': [5, 6, 7, 8, 9]}
HOOKS = (2, 6, 9)


def trap(rim):
    """The first sum trap (a, b, a + b) with one colour, or None. a = b is allowed."""
    return next(((a, b, a + b) for a in rim for b in rim if a <= b and a + b in rim and rim[a] == rim[b] == rim[a + b]), None)


def longest(colours):
    """The largest number of plates that can be painted without a sum trap. All paintings are tried, and a bad beginning is left at once."""
    best, rows = 0, [()]
    while rows:
        best = len(rows[0])
        rows = [r + (c,) for r in rows for c in range(colours) if trap(dict(enumerate(r + (c,), 1))) is None]
    return best


if __name__ == '__main__':
    assert trap(TWO) is None and trap(TWO | {5: 'r'}) == (1, 4, 5) and trap(TWO | {5: 'b'}) == (2, 3, 5)
    good = [p for p in product('rb', repeat=4) if trap(dict(enumerate(p, 1))) is None]
    assert good == [('r', 'b', 'b', 'r'), ('b', 'r', 'r', 'b')]
    three = {n: c for c, some in THREE.items() for n in some}
    assert sorted(three) == list(range(1, 14)) and trap(three) is None
    assert all(trap(three | {14: c}) for c in 'rbp') and trap(three | {14: 'r'})[2] == 14
    assert (longest(1), longest(2), longest(3)) == (1, 4, 13)
    assert [b - a for a, b in combinations(HOOKS, 2)] == [4, 7, 3]
    # the guests at the hooks: six hooks give five plates, seventeen give sixteen
    for rims in product('rb', repeat=5):
        rim = dict(enumerate(rims, 1))
        assert trap(rim) and any(rim[b - a] == rim[c - b] == rim[c - a] for a, b, c in combinations(range(1, 7), 3))
    # the exercises: odd plates, and the upper half
    assert trap({n: 0 for n in range(1, 40, 2)}) is None and trap({n: 0 for n in range(6, 11)}) is None and trap({n: 0 for n in range(5, 11)}) == (5, 5, 10)
    print('ok')
