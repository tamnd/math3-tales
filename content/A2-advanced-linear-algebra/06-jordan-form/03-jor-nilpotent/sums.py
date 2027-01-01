"""The numbers of A2 6.3: the five sets of the catalogue, a plate without any zero, and a stair of recipes."""
import sys
from itertools import product
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, beside, block, columns, left, parts, power, rank, ranks

SETS = parts(4)
LISTS = {p: left(p, 4) for p in SETS}
HIDDEN = ((1, -1), (1, -1))


def rows(sizes):
    """How many stairs have at least 1, 2, ... steps."""
    return [sum(s >= k for s in sizes) for k in range(1, max(sizes) + 1)]


def derived(recipe):
    """The derivative of a recipe, a list of coefficients with the lowest power first."""
    return tuple(k * c for k, c in enumerate(recipe))[1:] + (0,)


if __name__ == '__main__':
    assert SETS == [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    assert [LISTS[p] for p in SETS] == [[4, 3, 2, 1, 0], [4, 2, 1, 0, 0], [4, 2, 0, 0, 0], [4, 1, 0, 0, 0], [4, 0, 0, 0, 0]]
    for p in SETS:
        n = beside(*(block(k) for k in p))
        assert ranks(n, 4) == LISTS[p]                       # the drawing and the plate say the same
        falls = [a - b for a, b in zip(LISTS[p], LISTS[p][1:], strict=False)]
        assert falls[:max(p)] == rows(p) and not any(falls[max(p):])
        assert 4 - rank(n) == len(p) and rank(power(n, max(p))) == 0 and (max(p) == 1 or rank(power(n, max(p) - 1)) > 0)
    assert len({tuple(v) for v in LISTS.values()}) == 5
    assert [len(parts(n)) for n in range(1, 6)] == [1, 2, 3, 5, 7]
    one = block(4)
    v = (2, 5, 1, 3)
    walk = [v]
    for _ in range(4):
        walk.append(at(one, walk[-1]))
    assert walk == [(2, 5, 1, 3), (5, 1, 3, 0), (1, 3, 0, 0), (3, 0, 0, 0), (0, 0, 0, 0)]
    for w in product(range(-2, 3), repeat=2):
        assert at(HIDDEN, w) == (w[0] - w[1],) * 2 and at(power(HIDDEN, 2), w) == (0, 0)
    assert at(HIDDEN, (1, 0)) == (1, 1) and at(HIDDEN, (1, 1)) == (0, 0) and rank(columns((1, 0), (1, 1))) == 2
    # the stair of recipes: t^3 -> 3t^2 -> 6t -> 6 -> 0
    r = (0, 0, 0, 1)
    seen = [r]
    for _ in range(4):
        seen.append(derived(seen[-1]))
    assert seen == [(0, 0, 0, 1), (0, 0, 3, 0), (0, 6, 0, 0), (6, 0, 0, 0), (0, 0, 0, 0)] and rank(tuple(seen[:4])) == 4
    # the questions
    assert left((3, 2), 3) == [5, 3, 1, 0] and left((3, 1, 1), 3) == [5, 2, 1, 0]
    z = ((0, 2, 1), (0, 0, 3), (0, 0, 0))
    assert ranks(z, 3) == [3, 2, 1, 0]
    print('ok')
